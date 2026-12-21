# Operating System & Linux — MCQ Set 01: OS fundamentals, kernels, boot, processes & threads

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which part of the operating system stays resident in memory and directly manages the CPU, memory and devices?
- a) Shell
- b) Kernel
- c) Init process
- d) BIOS firmware

**2.** The Linux kernel is classified as a:
- a) Microkernel
- b) Hybrid
- c) Modular microkernel
- d) Monolithic

**3.** In a pure microkernel design, which service normally stays inside the kernel?
- a) File system
- b) Device drivers
- c) IPC
- d) TCP/IP stack

**4.** The main disadvantage of a microkernel compared with a monolithic kernel is:
- a) Message-passing overhead
- b) Larger kernel image
- c) One driver bug crashes all
- d) Poor portability

**5.** The BIOS/UEFI firmware of a PC is stored in:
- a) CMOS RAM
- b) The MBR
- c) EFI system partition
- d) Flash ROM on the board

**6.** The first check that firmware performs on the hardware after power-on is called:
- a) BIOS setup
- b) POST
- c) MBR scan
- d) Bootstrap loader

**7.** A technician wants a branch PC to boot from a USB installer even though Windows is already installed on its SSD. What should be changed?
- a) Active partition flag
- b) An `/etc/fstab` entry
- c) Boot order
- d) CMOS battery

**8.** PXE (Preboot eXecution Environment) lets a computer:
- a) Boot from a recovery partition
- b) Boot into safe mode
- c) Run a memory test at boot
- d) Boot from a network server

**9.** During a PXE boot, after the client gets an IP address from DHCP, it downloads its boot file using:
- a) TFTP
- b) FTP
- c) BOOTP
- d) SNMP

**10.** In an MBR-partitioned disk, the partition table is 64 bytes and each entry is 16 bytes. How many primary partitions can the disk have?
- a) 3
- b) 4
- c) 16
- d) 128

**11.** Compared with MBR, a GPT disk used with UEFI:
- a) 2 TB limit, 128 partitions
- b) No 2 TB limit, 4 partitions
- c) No 2 TB limit, 128 partitions
- d) 2 TB limit, 4 partitions

**12.** On a modern Linux distribution, which program runs as PID 1, the first user-space process started by the kernel?
- a) kthreadd
- b) swapper
- c) systemd
- d) login

**13.** A running process issues a request to read a file from disk. It moves to which state?
- a) Waiting
- b) Ready
- c) Suspended-ready
- d) New

**14.** Under round-robin scheduling, a running process's time quantum expires before it finishes. It moves to:
- a) Waiting
- b) Ready
- c) Suspended-ready
- d) New

**15.** Which state transition is NOT possible in the five-state process model?
- a) Waiting → Ready
- b) Ready → Running
- c) Running → Ready
- d) Waiting → Running

**16.** Which of the following is NOT kept in a Process Control Block (PCB)?
- a) Program counter
- b) Source code
- c) Page-table base
- d) Open-file list

**17.** Context switching means:
- a) Save one PCB, load another
- b) User-to-kernel mode change
- c) Page moved from disk to RAM
- d) Process swapped out to disk

**18.** Which of these is NOT a function of an operating system?
- a) Process management
- b) Memory management
- c) Compiling source code
- d) Device management

**19.** A round-robin system uses a 10 ms time quantum and each context switch costs 2 ms. If every process uses its full quantum, what percentage of CPU time does useful work?
- a) 80%
- b) 90%
- c) 83.3%
- d) 16.7%

**20.** How many processes exist in total (including the original) after this program runs?

```c
int main() {
    fork();
    fork();
    fork();
    return 0;
}
```

- a) 3
- b) 6
- c) 7
- d) 8

**21.** What does `fork()` return in the child process?
- a) 0
- b) Child's PID
- c) −1
- d) Parent's PID

**22.** A child process has finished execution, but its parent has not yet called `wait()`. The child is a(n):
- a) Orphan
- b) Daemon
- c) Zombie
- d) Sleeping process

**23.** Which of the following is private to each thread of a multithreaded process?
- a) Heap
- b) Code section
- c) Open files
- d) Stack

**24.** Which of the following is shared by all threads of the same process?
- a) Heap
- b) Program counter
- c) Stack
- d) Register set

**25.** Intel's Hyper-Threading technology is an implementation of:
- a) Symmetric multiprocessing
- b) Simultaneous multithreading
- c) Chip multiprocessing
- d) Superscalar execution

**26.** A server has one quad-core processor with Hyper-Threading enabled. How many logical processors does the OS see?
- a) 4
- b) 2
- c) 8
- d) 16

**27.** Which scheduler controls the degree of multiprogramming by deciding which jobs are admitted into memory?
- a) Short-term scheduler
- b) Medium-term scheduler
- c) Dispatcher
- d) Long-term scheduler

**28.** An OS for an aircraft flight-control computer, where missing a deadline counts as a system failure, is a:
- a) Hard real-time OS
- b) Soft real-time OS
- c) Firm real-time OS
- d) Time-sharing OS

**29.** The main goal of multiprogramming is to:
- a) Fast interactive response
- b) Keep the CPU busy
- c) Protect user files
- d) Run one job faster

**30.** In the many-to-one threading model (user-level threads mapped to one kernel thread), one thread makes a blocking system call. What happens?
- a) Whole process blocks
- b) Only that thread blocks
- c) Kernel adds a thread
- d) Process is killed

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | The kernel is the always-resident core. The shell is only the command interpreter, init is the first user process, and firmware runs only until the OS loads |
| 2 | d | Linux is monolithic (drivers, FS, networking in kernel space). Loadable modules make it modular, but it is still monolithic, not a microkernel. Windows NT/macOS are hybrid |
| 3 | c | A microkernel keeps only IPC, basic scheduling and low-level memory management; FS, drivers and networking run as user-space servers |
| 4 | a | Services talk via IPC messages, adding overhead. Option c describes a monolithic-kernel weakness |
| 5 | d | Firmware sits in non-volatile flash/ROM on the motherboard. CMOS RAM only holds the settings (battery-backed); the EFI system partition holds bootloaders, not the firmware |
| 6 | b | POST = Power-On Self-Test, run before the boot device is searched |
| 7 | c | The firmware boots the first bootable device in its boot order, so USB must come before the SSD (or use the one-time boot menu). The active flag and fstab matter only after a disk is chosen |
| 8 | d | PXE = network boot through the NIC |
| 9 | a | PXE: DHCP for address and boot-server info, then TFTP to fetch the boot file. BOOTP is an address protocol (DHCP's ancestor), not a file transfer |
| 10 | b | 64 / 16 = 4 primary partitions (extended partition is the workaround) |
| 11 | c | GPT removes both MBR limits: no 2 TB cap and 128 partitions (Windows). MBR has the 2 TB cap and 4 primary partitions |
| 12 | c | systemd (or classic init) is PID 1. kthreadd is PID 2 (kernel threads); swapper/idle is PID 0 |
| 13 | a | Any I/O request or event wait moves Running → Waiting/Blocked |
| 14 | b | Timer interrupt/preemption moves Running → Ready (it still wants the CPU) |
| 15 | d | A blocked process must first go to Ready; only the dispatcher moves Ready → Running |
| 16 | b | PCB holds PID, state, PC, registers, scheduling, memory and I/O info — not source code |
| 17 | a | Context switch = save old PCB, load new PCB. A mode switch (b) does not change the running process |
| 18 | c | Translation is done by compilers/interpreters, which are application programs |
| 19 | c | Useful = 10 / (10 + 2) = 0.833 = 83.3% |
| 20 | d | Each fork doubles the processes: 2³ = 8 total (7 newly created children — trap option c) |
| 21 | a | Child gets 0; parent gets the child's PID; −1 means fork failed |
| 22 | c | Zombie = terminated but still in the process table until the parent collects the exit status. Orphan = parent died first |
| 23 | d | Each thread has its own stack, registers and program counter. Heap, code and open files are shared |
| 24 | a | Threads share code, data (globals), heap and open files. PC, stack and registers are per-thread |
| 25 | b | Hyper-Threading = Intel SMT: one physical core runs two hardware threads. Chip multiprocessing = several cores on one chip |
| 26 | c | 4 physical cores × 2 hardware threads = 8 logical processors |
| 27 | d | Long-term (job) scheduler admits jobs → controls degree of multiprogramming; medium-term swaps them out |
| 28 | a | Hard real-time: a missed deadline is a failure. Firm: a late result is useless but not a failure. Soft: occasional misses are tolerated |
| 29 | b | Multiprogramming maximises CPU utilisation; fast interactive response is the goal of time-sharing (a) |
| 30 | a | The kernel sees only one thread, so a blocking call blocks the whole process — the main drawback of many-to-one |

</details>
