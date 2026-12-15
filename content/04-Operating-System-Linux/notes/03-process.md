# 03. Process, State, PCB

## Understand first

A **program** is a file sitting on disk, doing nothing (for example `/usr/bin/firefox`). A **process** is that program **while it is running**: loaded into memory, with the CPU executing it. Open Firefox three times and you get **three processes** from **one program**.

**The idea in one line:** a process moves between 5 states; the OS remembers where each one stopped in its **PCB**, and switching between processes (**context switch**) costs time with no useful work.

### The 5 states

```
            admit             dispatch              exit
   New ──────────► Ready ──────────────► Running ──────────► Terminated
                   ▲   ▲                  │    │
                   │   └── quantum over ──┘    │
                   │       / preempted         │ I/O request
                   │                           ▼ / wait for event
                   └────── I/O done ─────── Waiting
                           / event occurs   (Blocked)
```

| State | Meaning | Example |
|---|---|---|
| **New** | Being created: OS is setting up its memory and PCB | You just double-clicked an app |
| **Ready** | Fully ready to run; waiting **only for the CPU** | 10 processes ready, but the CPU can run one at a time per core |
| **Running** | Its instructions are executing on the CPU right now | — |
| **Waiting** (Blocked) | Cannot continue until something happens, **even if the CPU is free** | Waiting for a disk read, keyboard input, a network reply |
| **Terminated** | Finished; OS is cleaning up | Program called `exit()` |

### Every transition and its cause

| Transition | Cause | Who decides |
|---|---|---|
| New → Ready | Process is admitted into memory | Long-term scheduler |
| Ready → Running | Picked to use the CPU | Short-term (CPU) scheduler + dispatcher |
| Running → Ready | Time quantum ran out, or a higher-priority process arrived (**preemption**) | OS, via timer interrupt |
| Running → Waiting | Process asked for **I/O** or waits for an event | The process itself |
| Waiting → Ready | The I/O finished or the event happened | OS, via I/O interrupt |
| Running → Terminated | Process finished or was killed | Process / OS |

### The 2 impossible transitions

The key difference: **Ready** means "I could run, give me the CPU". **Waiting** means "I can't run yet, even with the CPU".

- **Waiting → Running: impossible.** When the I/O finishes, the CPU is usually busy running some other process. The process cannot jump onto the CPU; it must join the ready queue, and only the scheduler picks from there. So it goes Waiting → Ready → Running.
- **Ready → Waiting: impossible.** To go to Waiting, a process has to **request I/O**, and requesting I/O means executing an instruction. Only a **Running** process executes instructions. A ready process isn't executing anything, so it can't ask for I/O.

### Exam traps

- **Program vs process:** program = passive file on disk. Process = active, in memory, executing. One program → many processes.
- **I/O request** moves a process **Running → Waiting**, not to Ready.
- **Quantum expiry** moves it **Running → Ready**, not to Waiting: it still wants the CPU.
- **Source code is not in the PCB.** The PCB stores state, not the program.
- **Context switch = pure overhead.** No process does useful work during it.
- **Long-term scheduler** controls the **degree of multiprogramming** (how many processes are in memory).

## Terms explained

Read these once properly. The Revision sheet below is for quick recall after you understand them.

### Process in memory

When a program becomes a process, the OS gives it its own memory area, split into 4 parts:

```
High address ┌──────────────┐
             │    Stack     │  function calls, local variables (grows down ↓)
             │      ↓       │
             │              │
             │      ↑       │
             │    Heap      │  memory asked for at run time: malloc / new (grows up ↑)
             ├──────────────┤
             │    Data      │  global and static variables
             ├──────────────┤
             │ Text (code)  │  the program's machine instructions
Low address  └──────────────┘
```

So: **process = code + data + heap + stack + PCB**. Two processes from the same program can share the same read-only code, but each has its own data, heap, stack and PCB.

### PCB (Process Control Block)

Imagine you are reading a book and someone interrupts you. You put a bookmark in so you can continue later. The **PCB is the OS's bookmark for a process**: everything needed to pause it and later continue exactly where it stopped. The OS keeps one PCB per process. Also called a **task control block**; in Linux it is a structure called `task_struct`.

| PCB field | What it stores | Why it is needed |
|---|---|---|
| **PID** | Process ID, a unique number | To identify the process |
| **Process state** | New / Ready / Running / Waiting / Terminated | Scheduler needs to know which processes can run |
| **Program counter (PC)** | Address of the **next instruction** to execute | To continue from exactly the right instruction |
| **CPU registers** | Values in the CPU's registers when it was paused | The process's half-finished calculations live here |
| **Scheduling info** | Priority, pointers to scheduling queues | To decide who runs next |
| **Memory-management info** | Base/limit registers, page table | To know where this process's memory is |
| **Accounting info** | CPU time used, time limits | For billing, limits, `top` / Task Manager |
| **I/O status** | Open files, devices allocated | To give the process its files back when it resumes |

**Not in the PCB:** the program's source code, or the code itself. The code lives in the process's memory (text section), not in the PCB.

### Context switch

The CPU can run only one process at a time (per core). To give another process a turn, the OS performs a **context switch**:

1. Save the current process's state (PC, registers…) into **its PCB**.
2. Choose the next process (short-term scheduler).
3. Load the next process's saved state **from its PCB** into the CPU.
4. Continue running the next process from its saved PC.

While this happens, **no process is doing useful work**. The CPU is only doing bookkeeping. That is why a context switch is called **pure overhead**. Switching too often (a very small time quantum) wastes a lot of CPU time.

**CPU efficiency formula:** if each process runs for a quantum *q* and every switch takes time *s*:

```
CPU efficiency = q / (q + s)
```

Example: q = 20 ms, s = 5 ms → 20 / (20 + 5) = 20 / 25 = **80%** useful work, 20% wasted on switching.

### Preemption

The OS **forcibly takes the CPU away** from a running process **while the process still wants it**. This happens when:

- its time quantum expires (timer interrupt), or
- a higher-priority process becomes ready.

The preempted process goes **Running → Ready**, because it still wants the CPU and waits for its next turn.

**Asking for I/O is not preemption.** There the process **gives up the CPU itself**, because it cannot continue until the I/O finishes. So it goes **Running → Waiting**, not Ready.

| What happened | Transition | Preemption? |
|---|---|---|
| Time quantum expired / higher-priority process arrived | Running → Ready | **Yes** (OS took the CPU) |
| Process asked for I/O | Running → Waiting | No (process gave up the CPU itself) |
| I/O finished | Waiting → Ready | No (it does not go straight to Running) |
| Process finished | Running → Terminated | No |

### Degree of multiprogramming

The **number of processes in memory** at the same time. More processes in memory → more chances that one of them is ready when the CPU becomes free. Too many → memory runs out and the system slows down.

### Schedulers

A **scheduler** is the part of the OS that **decides which process gets a resource (mainly the CPU) and when**. Many processes want the CPU, but one core can run only one at a time, so the scheduler picks who goes next.

The OS has three kinds of scheduler, each deciding something different:

- **Long-term scheduler (job scheduler):** decides **which new jobs get admitted into memory** (New → Ready). Because it controls how many processes enter memory, it **controls the degree of multiprogramming**. Runs rarely (seconds or minutes apart). It tries to admit a good mix of **CPU-bound** processes (mostly computing) and **I/O-bound** processes (mostly waiting for I/O), so neither the CPU nor the devices sit idle.
- **Short-term scheduler (CPU scheduler):** decides **which ready process gets the CPU next** (Ready → Running). Runs very often (every few milliseconds), so it must be fast. Algorithms like FCFS, SJF, Round Robin belong here (next notes).
- **Medium-term scheduler:** when memory is overloaded, it **swaps a process out** to disk temporarily, and later swaps it back in. This **reduces** the degree of multiprogramming. A swapped-out process is in a **suspended** state (suspended-ready or suspended-blocked).

### Dispatcher

The short-term scheduler only **chooses** the next process. The **dispatcher** is the part that actually **hands over the CPU** to it:

1. Performs the context switch.
2. Switches the CPU to **user mode**.
3. Jumps to the right instruction (the saved PC) in the process.

The time this takes is called **dispatch latency**. It should be as small as possible.

## Revision sheet

Process = program in execution (code + data + stack + heap + PCB). Program = passive file.

### States

```
New     --admit-->                     Ready --dispatch--> Running --exit--> Terminated
Running --quantum expiry / preempted--> Ready
Running --I/O request / event wait-->   Waiting (Blocked)
Waiting --I/O done / event occurs-->    Ready
```

| Transition | Cause |
|---|---|
| Running → Waiting | **I/O request**, wait for event, sleep |
| Running → Ready | Time quantum expires / preempted by higher priority |
| Waiting → Ready | I/O completed / event occurred |
| Ready → Running | Scheduler dispatches |
| Waiting → Running | **Impossible** directly (must go via Ready) |
| Ready → Waiting | **Impossible** (only a running process can request I/O) |

Suspended (swapped-out) ready/blocked states exist when medium-term scheduler swaps processes to disk.

### PCB (Process Control Block / task control block)

PID · process state · **program counter** · CPU registers · scheduling info (priority, queue pointers) · memory-management info (base/limit, page table) · accounting info (CPU time used) · I/O status (open files, devices). Linux: `task_struct`. **Not** in PCB: the program's source code.

### Context switch

Save state of current process into its PCB → load saved state of next process. **Pure overhead** (no useful work). CPU efficiency = q / (q + s), where q = quantum, s = switch time.

### Schedulers

| Scheduler | Job | Frequency |
|---|---|---|
| Long-term (job) | Admits jobs to memory → **controls degree of multiprogramming** | Least frequent |
| Short-term (CPU) | Picks next ready process for CPU | Most frequent (ms) |
| Medium-term | Swaps processes out/in (reduces multiprogramming) | Medium |
| Dispatcher | Actually gives CPU: context switch, switch to user mode, jump to PC. Time taken = dispatch latency | — |

## Self-check (without looking)

- [ ] Draw the 5-state diagram with the cause of every arrow.
- [ ] Why are Waiting → Running and Ready → Waiting impossible?
- [ ] What is saved in a PCB, and why is a context switch pure overhead?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 13–17, 19, 27
- [ ] Written: [written-01](../written-01.md) Q1

---

[← Boot Process](02-boot-process.md) · [Index](../README.md) · [fork(), Zombie, Orphan →](04-fork-zombie-orphan.md)
