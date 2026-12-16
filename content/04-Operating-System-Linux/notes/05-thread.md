# 05. Thread

## Understand first

A **thread** is a single path of execution inside a process. A process can have several threads that run at the same time and work on the same job.

Think of one kitchen cooking **one order** with 3 chefs: one cooks rice, one cooks meat, one makes the salad. They all share the same table and spices, but each chef has **their own hands and their own step in the recipe**. The order is the process; each chef is a thread.

- **Shared by all threads:** code, data (global variables), heap, open files
- **Private to each thread:** stack, registers, program counter

**Why does each thread need its own stack?** Each thread calls different functions at different times. The stack holds local variables and return addresses. If threads shared one stack, their local variables and return addresses would mix, and each thread would return to the wrong place.

**Why does each thread need its own program counter and registers?** Each thread is at a different instruction and in the middle of its own calculation. To pause a thread and resume it later, the OS must save exactly where that thread was.

| | Process | Thread |
|---|---|---|
| Memory | Each process has its own | Threads of one process share it |
| Creating / switching | Slow (heavy) | Fast (light) |
| If one crashes | The others keep running | The whole process dies |
| Communication | Needs IPC (pipes, sockets, message queues) | Directly through shared memory |

Example: in Microsoft Word, you type (thread 1), spell check runs (thread 2), and autosave runs (thread 3), all inside one process.

### Terms explained

- **Multithreading:** one process running several threads at the same time.
- **User-level thread:** created and managed by a thread library inside the program. The kernel does not know these threads exist; it sees only one process. Switching is fast because no kernel call is needed, but if one thread makes a blocking system call, the whole process blocks.
- **Kernel-level thread:** created and managed by the OS. The kernel can schedule each thread separately, so different threads can run on different cores, and one blocked thread does not stop the others.
- **Threading models** (how user threads map to kernel threads):
  - **Many-to-one:** many user threads on one kernel thread (e.g. Green threads). One block stops all, and they cannot use multiple cores.
  - **One-to-one:** each user thread gets its own kernel thread (Linux, Windows). True parallelism, but creating many threads is costly.
  - **Many-to-many:** many user threads on a smaller or equal number of kernel threads.
- **Hyper-threading:** Intel's name for **SMT (simultaneous multithreading)**. One physical core keeps two sets of registers, so the OS sees it as **2 logical processors**. Both share the core's execution units, so the speed gain is well below 2×.

## In depth

### Concurrency vs parallelism

- **Concurrency:** more than one task **makes progress** over the same period. On a single core this is done by interleaving (fast switching).
- **Parallelism:** more than one task runs **at the same instant**, which needs multiple cores/CPUs.
- So you can have concurrency without parallelism (one core, time slicing), but parallelism always implies concurrency.
- **Data parallelism:** the same operation on different parts of the data on each core (sum the first half of an array on core 0 and the second half on core 1).
- **Task parallelism:** different operations (threads) on each core, possibly on the same data.

### Amdahl's law

The speed-up from adding cores is limited by the part of the program that must run **serially**.

**Speedup ≤ 1 / (S + (1 − S) / N)**, where S = serial fraction, N = number of cores.

Example: 25% serial (S = 0.25):
- N = 2 → 1 / (0.25 + 0.75/2) = 1 / 0.625 = **1.6×**
- N = 4 → 1 / (0.25 + 0.75/4) = 1 / 0.4375 ≈ **2.29×**
- N → ∞ → 1 / 0.25 = **4×** maximum, however many cores you add.

General rule: maximum speedup = **1 / S**.

### Challenges of multicore programming

Identifying tasks that can run separately, **balance** (each task does similar work), **data splitting**, **data dependency** (tasks that use each other's results need synchronization), and **testing and debugging** (many possible execution orders).

### Thread libraries

| Library | Where | Remember |
|---|---|---|
| **Pthreads** (POSIX threads) | Linux, UNIX, macOS | A **specification** (API), not an implementation. `pthread_create()`, `pthread_join()` (wait for a thread), `pthread_exit()`, `pthread_mutex_lock()` |
| **Windows threads** | Windows | `CreateThread()`, `WaitForSingleObject()` |
| **Java threads** | JVM, any OS | Extend `Thread` or implement `Runnable`; `start()` creates the thread and calls `run()`. Mapped onto the host OS's threads |

In Linux, both processes and threads are created with the **`clone()`** system call; flags decide what's shared (memory, files, signal handlers). Linux calls both "**tasks**".

### Implicit threading

Letting libraries and compilers create and manage threads instead of the programmer:
- **Thread pool:** create a number of threads at startup and keep them waiting for work. A request is given to an idle thread, which returns to the pool when done. Faster (no create/destroy for each request) and **limits the number of threads**, so the system isn't overloaded. Used by web servers.
- **Fork–join:** the main thread forks child tasks, then joins (waits for) them and combines the results.
- **OpenMP:** compiler directives for C/C++/Fortran: `#pragma omp parallel` runs a block in parallel.
- **Grand Central Dispatch (GCD):** Apple's dispatch queues.
- **Intel TBB (Threading Building Blocks):** C++ template library.

### Threading issues

- **fork() in a multithreaded process:** does the child copy all threads or only the calling thread? Some UNIX systems have two versions of fork. If `exec()` is called right after fork, copying only the calling thread is enough.
- **Signal handling:** in a multithreaded process, a signal may go to the thread it applies to, to every thread, to certain threads, or to one designated thread.
- **Thread cancellation:** terminating a thread before it finishes (the **target thread**). **Asynchronous cancellation:** killed immediately (risky: it may hold resources or be updating shared data). **Deferred cancellation:** the target thread checks periodically whether it should stop, at safe **cancellation points**. Pthreads default = deferred.
- **Thread-local storage (TLS):** data each thread has its own copy of (like a static variable, but per thread). Different from local variables, which exist only during one function call.
- **Scheduler activations / LWP:** in the many-to-many model, a **lightweight process (LWP)** sits between user threads and kernel threads; the kernel notifies the thread library with **upcalls**.

### Thread states and control block

- A thread has the same basic states as a process: new, ready, running, blocked, terminated.
- Each thread has a **TCB (thread control block)**: thread ID, program counter, registers, stack pointer, state, priority, and a pointer to its process's PCB.
- Switching between threads of the **same** process is cheaper than a process switch: the address space (page tables) stays the same, so there's no TLB flush.

## Revision sheet

| Per thread (private) | Shared by all threads of a process |
|---|---|
| Thread ID | Code (text) section |
| **Program counter** | Data section (global/static variables) |
| **Register set** | **Heap** |
| **Stack** (local variables, return addresses) | Open files, signals, address space |

| Item | Remember |
|---|---|
| Benefits | Responsiveness, resource sharing, economy (creating thread cheaper than process), multicore scalability |
| User-level threads | Managed by library, kernel unaware; fast switching; **one blocking call blocks the whole process** (many-to-one) |
| Kernel-level threads | Managed by OS; can run on multiple cores |
| Models | Many-to-one (Green threads), **one-to-one (Linux, Windows)**, many-to-many |
| Hyper-threading | Intel's **SMT (simultaneous multithreading)**: one physical core exposes **2 logical processors** (duplicated registers/architectural state, shared execution units). 4 cores + HT → OS sees 8 logical CPUs. Gain is well below 2× |

## Self-check (without looking)

- [ ] What do threads of one process share?
- [ ] Why does each thread need its own stack?
- [ ] Give 4 differences between a process and a thread.
- [ ] Concurrency vs parallelism: can you have one without the other?
- [ ] A program is 40% serial. What is the maximum speedup on 4 cores, and on infinitely many? (1.82×, 2.5×)
- [ ] Why does a web server use a thread pool?
- [ ] Asynchronous vs deferred cancellation.

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 23–26, 30
- [ ] Written: [written-01](../written-01.md) Q3
- [ ] MCQ: [set 5](../mcq-05.md) question 8, 10

---

[← fork(), Zombie, Orphan](04-fork-zombie-orphan.md) · [Index](../README.md) · [CPU Scheduling 1: FCFS, SJF, SRTF →](06-scheduling-fcfs-sjf-srtf.md)
