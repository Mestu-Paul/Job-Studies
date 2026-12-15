# 01. OS Basics and Kernel

## Understand first

An **operating system (OS)** is the software that manages the computer's hardware and provides services to programs. One story runs through all the OS notes: **Rahim's restaurant**.

| Restaurant | Computer |
|---|---|
| Rahim (manager) | Operating system |
| Chef | CPU |
| Kitchen table | RAM |
| Store room | Disk |
| Recipe book | Program |
| An order being cooked right now | Process |
| Waiters, people who go to the market | I/O devices |

Without an OS, every program would have to control the disk, keyboard and RAM by itself. If two programs printed at the same time, their text would mix on the page. So a manager is needed in the middle: **the OS shares out the resources and hides the details of the hardware.**

**6 main functions:** process, memory, file, device (I/O), security, user interface.
- The first 4 share out resources: the chef (CPU), the table (RAM), the store room (files), the waiters (devices).
- Security: no outsider enters the kitchen.
- User interface: customers talk to Rahim through a menu or a counter (CLI / GUI).

> There is no fixed number. Some books list storage, networking, error detection and job accounting separately, so lists go up to 9–10. The exam does not ask for the number; it asks **"which of these is NOT a function of the OS?"**: application work such as compiling or word processing.

### From batch to multitasking, one line each

- **Batch:** the chef does not start the next order until the current one is finished. No interaction in between.
- **Multiprogramming:** while the biryani is on the stove, the chef does not sit idle but cuts the salad. Goal: **keep the CPU busy**.
- **Time-sharing / multitasking:** the chef gives every order 2 minutes in turn, so every customer feels their order is being worked on. Goal: **fast response**.
- **Multiprocessing:** there really is more than one chef.
- **Real-time:** a deadline must not be missed. Airbag = **hard**, video streaming = **soft**.

> Trap: one CPU is enough for multiprogramming. Multiprocessing needs more than one CPU.

### Kernel and dual mode

The **kernel** is the core of the OS. Only staff can enter the kitchen. A customer who wants something **asks a waiter**.
- Customer area = **user mode** (mode bit 1)
- Kitchen = **kernel mode** (mode bit 0)
- Giving the order to the waiter = **system call**

Why? If any program could write to the disk directly, a single bug could destroy the whole disk.

**5 types of kernel:**
- **Monolithic** (Linux): all staff work in one kitchen. Communication is fast, but if one person starts a fire, the whole kitchen shuts down.
- **Microkernel** (QNX, MINIX): only the chef is in the kitchen; everyone else works in separate rooms. One person's problem does not affect the others, but every request needs a message, so it is **slower**.
- **Hybrid** (Windows, macOS): in between.
- **Nanokernel:** not even the chef is in the kitchen, only the bell and the clock (interrupts, timer). Even smaller than a microkernel. Used in embedded/real-time systems and virtualization layers.
- **Exokernel:** Rahim arranges nothing; he only says which stove belongs to whom. Customers cook for themselves (applications manage the hardware). Research only.

## Revision sheet

| Item | Remember |
|---|---|
| OS functions | Process, memory, file, device (I/O), security/protection, user interface. Some books add secondary-storage, networking, error detection, job accounting. **Not** compiling code. |
| Kernel | Core of OS, always resident in memory, runs in kernel (privileged) mode |
| Shell | Command interpreter — interface between user and kernel (bash, cmd, PowerShell) |
| Dual mode | Mode bit: kernel = 0, user = 1. Privileged instructions (I/O, timer set, disable interrupts, MMU changes) only in kernel mode |
| Batch | Jobs grouped, no interaction |
| Multiprogramming | Several jobs in memory → **keep CPU busy** (maximise CPU utilisation) |
| Multitasking / time-sharing | Fast switching (time slices) → **short response time** for interactive users |
| Multiprocessing | More than one CPU |
| Real-time | **Hard RT**: missed deadline = failure (airbag, pacemaker). **Soft RT**: missed deadline = degraded quality (video streaming). Examples: VxWorks, FreeRTOS, QNX |
| Distributed / network OS | Many machines cooperating over a network |

### Kernel types

| Type | Idea | Examples | Pro / Con |
|---|---|---|---|
| Monolithic | All OS services (FS, drivers, networking) in kernel space | Linux (modular — loadable kernel modules), traditional UNIX, MS-DOS | Fast (function calls); a buggy driver can crash the whole kernel |
| Microkernel | Only minimum in kernel: **IPC, basic scheduling, low-level memory**; drivers/FS/network as user-space servers | Mach, QNX, MINIX 3, L4 | Reliable, secure, extensible; **slower due to message-passing (IPC) overhead** |
| Hybrid | Microkernel structure, many services kept in kernel for speed | Windows NT family, macOS (XNU) | Compromise |
| Nanokernel | Even smaller than a microkernel: only **hardware abstraction — interrupts, timers**, sometimes basic thread scheduling; everything else outside | Adeos, Symbian EKA2's nanokernel layer; embedded/RTOS, hypervisor-like layers | Tiny privileged code, predictable timing; most services pushed out |
| Exokernel | Minimal abstraction: kernel only **securely allocates hardware**, apps (via library OS) manage it | MIT Aegis/XOK (research) | Max flexibility for apps; complex to program |

> Micro vs nano: microkernel keeps IPC + basic scheduling + memory; nanokernel keeps less — mostly interrupt and timer handling. Some books treat **picokernel** as another name for nanokernel.

## Self-check (without looking)

- [ ] What are the 6 main functions of an OS?
- [ ] What is the difference between multiprogramming and multiprocessing?
- [ ] Why is a microkernel slower?
- [ ] Name the 5 kernel types. What stays inside a nanokernel?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 1–4, 18, 28, 29
- [ ] MCQ: [set 3](../mcq-03.md) question 27

---

[Index](../README.md) · [Boot Process →](02-boot-process.md)
