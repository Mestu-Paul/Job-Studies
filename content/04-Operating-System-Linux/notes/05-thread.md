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

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 23–26, 30
- [ ] Written: [written-01](../written-01.md) Q3

---

[← fork(), Zombie, Orphan](04-fork-zombie-orphan.md) · [Index](../README.md) · [CPU Scheduling 1: FCFS, SJF, SRTF →](06-scheduling-fcfs-sjf-srtf.md)
