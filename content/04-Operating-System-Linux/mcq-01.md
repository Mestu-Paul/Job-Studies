# Operating System & Linux — MCQ Set 01: OS fundamentals, kernels, boot, processes & threads

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which part of the operating system stays resident in memory and directly manages the CPU, memory and devices?
- a) Shell
- b) Kernel
- c) Compiler
- d) Bootloader

**2.** The Linux kernel is classified as a:
- a) Microkernel
- b) Hybrid kernel
- c) Exokernel
- d) Monolithic kernel (with loadable modules)

**3.** In a pure microkernel design, which service normally stays inside the kernel?
- a) File system
- b) Device drivers
- c) Inter-process communication (IPC)
- d) TCP/IP protocol stack

**4.** The main disadvantage of a microkernel compared with a monolithic kernel is:
- a) Performance overhead from message passing between user-space services
- b) The kernel image is very large
- c) One faulty driver crashes the whole system
- d) It cannot be ported to other hardware

**5.** The BIOS/UEFI firmware of a PC is stored in:
- a) RAM
- b) The boot sector of the hard disk
- c) CPU cache
- d) A ROM/flash chip on the motherboard

**6.** The first check that firmware performs on the hardware after power-on is called:
- a) PXE
- b) POST
- c) GRUB
- d) CHKDSK

**7.** A technician wants a branch PC to boot from a USB installer even though Windows is already installed on its SSD. What should be changed?
- a) Increase the page-file size
- b) Edit `/etc/fstab`
- c) The boot order (boot priority) in BIOS/UEFI setup
- d) Replace the CMOS battery

**8.** PXE (Preboot eXecution Environment) lets a computer:
- a) Boot into safe mode
- b) Encrypt the boot disk
- c) Test RAM before the OS loads
- d) Boot from an image on a network server using its NIC

**9.** During a PXE boot, after the client gets an IP address from DHCP, it downloads its boot file using:
- a) TFTP
- b) SMTP
- c) SNMP
- d) Telnet

**10.** In an MBR-partitioned disk, the partition table is 64 bytes and each entry is 16 bytes. How many primary partitions can the disk have?
- a) 2
- b) 4
- c) 8
- d) 128

**11.** Compared with MBR, a GPT disk used with UEFI:
- a) Is limited to 4 primary partitions
- b) Has a maximum disk size of 2 TB
- c) Supports disks larger than 2 TB and many more partitions
- d) Can be booted only by legacy BIOS

**12.** On a modern Linux distribution, which program runs as PID 1, the first user-space process started by the kernel?
- a) kthreadd
- b) bash
- c) systemd (init)
- d) GRUB

**13.** A running process issues a request to read a file from disk. It moves to which state?
- a) Waiting (blocked)
- b) Ready
- c) Terminated
- d) New

**14.** Under round-robin scheduling, a running process's time quantum expires before it finishes. It moves to:
- a) Waiting
- b) Ready
- c) Terminated
- d) Suspended-blocked

**15.** Which state transition is NOT possible in the five-state process model?
- a) Waiting → Ready
- b) Ready → Running
- c) Running → Terminated
- d) Waiting → Running

**16.** Which of the following is NOT kept in a Process Control Block (PCB)?
- a) Program counter
- b) The program's source code
- c) List of open files
- d) CPU-scheduling priority

**17.** Context switching means:
- a) Saving the state of the current process in its PCB and loading the saved state of the next process
- b) Switching from user mode to kernel mode for a system call
- c) Moving a page from disk into memory
- d) Changing the priority of a process

**18.** Which of these is NOT a function of an operating system?
- a) Process management
- b) Memory management
- c) Translating high-level source code into machine code
- d) File-system management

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
- b) The PID of the child
- c) −1
- d) The PID of the parent

**22.** A child process has finished execution, but its parent has not yet called `wait()`. The child is a(n):
- a) Orphan process
- b) Daemon
- c) Zombie process
- d) Thread

**23.** Which of the following is private to each thread of a multithreaded process?
- a) Heap
- b) Global variables
- c) Open files
- d) Stack and register set

**24.** Which of the following is shared by all threads of the same process?
- a) Code section and heap
- b) Program counter
- c) Stack
- d) Register set

**25.** Intel's Hyper-Threading technology is an implementation of:
- a) Symmetric multiprocessing with separate CPU chips
- b) Simultaneous multithreading (SMT)
- c) Demand paging
- d) Branch prediction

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
- c) Batch OS
- d) Time-sharing OS

**29.** The main goal of multiprogramming is to:
- a) Give each interactive user a fast response
- b) Keep the CPU busy by keeping several jobs in memory
- c) Provide file-level security
- d) Reduce the size of each program

**30.** In the many-to-one threading model (user-level threads mapped to one kernel thread), one thread makes a blocking system call. What happens?
- a) The entire process blocks
- b) Only that thread blocks; the others keep running
- c) The kernel automatically creates a new kernel thread
- d) The process is terminated

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | The kernel is the always-resident core; the shell is only the command interpreter |
| 2 | d | Linux is monolithic (drivers, FS, networking in kernel space) but modular via loadable kernel modules. Windows NT/macOS are hybrid |
| 3 | c | A microkernel keeps only IPC, basic scheduling and low-level memory management; FS, drivers and networking run as user-space servers |
| 4 | a | Services talk via IPC messages, adding overhead. Option c describes a monolithic-kernel weakness |
| 5 | d | Firmware sits in non-volatile ROM/EEPROM/flash on the motherboard; settings are in battery-backed CMOS/NVRAM |
| 6 | b | POST = Power-On Self-Test, run before the boot device is searched |
| 7 | c | The firmware boots the first bootable device in its boot order, so USB must come before the SSD (or use the one-time boot menu) |
| 8 | d | PXE = network boot through the NIC |
| 9 | a | PXE: DHCP for address and boot-server info, then TFTP to fetch the network boot program |
| 10 | b | 64 / 16 = 4 primary partitions (extended partition is the workaround) |
| 11 | c | GPT removes MBR's 2 TB and 4-partition limits (Windows allows 128 GPT partitions) |
| 12 | c | systemd (or classic init) is PID 1; kthreadd is PID 2 and is a kernel thread |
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
| 23 | d | Each thread has its own stack, registers and program counter |
| 24 | a | Threads share code, data (globals), heap and open files |
| 25 | b | Hyper-Threading = Intel SMT: one physical core runs two hardware threads |
| 26 | c | 4 physical cores × 2 hardware threads = 8 logical processors |
| 27 | d | Long-term (job) scheduler admits jobs → controls degree of multiprogramming; medium-term swaps them out |
| 28 | a | Hard real-time: deadline miss is a failure. Soft real-time tolerates occasional misses |
| 29 | b | Multiprogramming maximises CPU utilisation; fast interactive response is the goal of time-sharing (a) |
| 30 | a | The kernel sees only one thread, so a blocking call blocks the whole process — the main drawback of many-to-one |

</details>
