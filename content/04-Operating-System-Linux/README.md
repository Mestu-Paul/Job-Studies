# Operating System & Linux

Each note is short and covers one topic. Finish one, tick it, then move to the next.

**Finishing a note means 4 steps:** read → "Self-check" → MCQ → written.

## Progress (22 notes)

### Day 1

- [ ] [01. OS Basics and Kernel](notes/01-os-basics.md) — 8 MCQs
- [ ] [02. Boot Process](notes/02-boot-process.md) — 8 MCQs
- [ ] [03. Process, State, PCB](notes/03-process.md) — 7 MCQs, written Q1
- [ ] [04. fork(), Zombie, Orphan](notes/04-fork-zombie-orphan.md) — 3 MCQs, written Q2
- [ ] [05. Thread](notes/05-thread.md) — 5 MCQs, written Q3

### Day 2

- [ ] [06. CPU Scheduling 1: FCFS, SJF, SRTF](notes/06-scheduling-fcfs-sjf-srtf.md) — 7 MCQs, written Q4 (FCFS, SJF, SRTF)
- [ ] [07. CPU Scheduling 2: Round Robin, Priority, Multilevel Queues](notes/07-scheduling-rr-priority.md) — 5 MCQs, written Q4 (RR), Q5

### Day 3

- [ ] [08. Synchronization, Mutex, Semaphore](notes/08-synchronization.md) — 8 MCQs, written Q6, Q9
- [ ] [09. Deadlock](notes/09-deadlock.md) — 7 MCQs, written Q7
- [ ] [10. Banker's Algorithm](notes/10-bankers-algorithm.md) — 3 MCQs, written Q8

### Day 4

- [ ] [11. Memory Allocation and Fragmentation](notes/11-memory-fragmentation.md) — 1 MCQ, written Q10
- [ ] [12. Paging, Address Translation, TLB](notes/12-paging-tlb.md) — 9 MCQs, written Q11, Q12

### Day 5

- [ ] [13. Virtual Memory, Page Fault, Thrashing](notes/13-virtual-memory.md) — 6 MCQs, written Q13
- [ ] [14. Page Replacement: FIFO, LRU, Optimal](notes/14-page-replacement.md) — 4 MCQs, written Q14

### Day 6 (7 h)

- [ ] [15. Disk Scheduling](notes/15-disk-scheduling.md), written Q15
- [ ] [16. File System](notes/16-file-system.md), written Q16
- [ ] [17. I/O, Interrupt, System Call](notes/17-io-interrupt-system-call.md) — 9 MCQs, written Q17 (a)
- [ ] [18. Linux Permissions and Important Files](notes/18-linux-permission-files.md) — 11 MCQs, written Q17 (b)
- [ ] [19. Linux Commands](notes/19-linux-commands.md) — 12 MCQs
- [ ] [20. Windows Commands and Shortcuts](notes/20-windows-commands.md) — 7 MCQs

### Day 7 (7 h)

- [ ] [21. Protection and Security](notes/21-protection-security.md)
- [ ] [22. Final Revision](notes/22-final-revision.md)

## Practice file

- [mcq-01](mcq-01.md): OS basics, boot, process, thread
- [mcq-02](mcq-02.md): scheduling, synchronization, deadlock
- [mcq-03](mcq-03.md): memory, I/O, system call
- [mcq-04](mcq-04.md): Linux and Windows commands
- [mcq-05](mcq-05.md): in-depth topics: scheduling extras, synchronization, Banker's, memory, page tables, VM, replacement, disk/RAID, file system, I/O, protection (40 questions)
- [written-01](written-01.md): 17 written questions with model answers

## What the exam asks

- Role/functions of an OS, OS types (batch, multiprogramming, time-sharing, real-time), kernel types (monolithic vs microkernel vs hybrid, plus nanokernel and exokernel) with examples.
- Boot process: where BIOS/UEFI lives (ROM/flash), POST, boot order, MBR vs GPT, bootloader, PXE network boot.
- Process states and transitions (an I/O request moves a process to waiting/blocked), PCB contents, context switching, fork() counting, zombie/orphan.
- Threads: what each thread owns (stack, registers, PC) vs what threads share (code, data, heap, open files); user vs kernel threads; hyper-threading.
- CPU scheduling numericals: average waiting / turnaround time for FCFS, SJF, SRTF, priority (lower number = higher priority), round robin, with arrival at 0 and non-zero; which algorithms are non-preemptive; starvation and aging; SJF is optimal for average waiting time.
- Synchronization: critical-section requirements (mutual exclusion, progress, bounded waiting; no speed assumptions), semaphores (P/V arithmetic), mutex, spinlock, producer–consumer.
- Deadlock: four Coffman conditions, which prevention rule breaks which condition, Banker's algorithm (avoidance, safe state), minimum resources n(k−1)+1.
- Memory: paging address split (offset/page bits), page-table size, frame count, address translation, TLB and effective access time, page faults, page replacement (FIFO/LRU/Optimal fault counting, Belady's anomaly), thrashing, virtual memory/swap, segmentation, internal vs external fragmentation.
- I/O: interrupts vs polling, DMA, system calls (open/read/write/close), dual mode, log files.
- Tightly vs loosely coupled multiprocessors.
- Practical admin: Linux commands (chmod octal, chown, `ls -l` reading, grep, find, ps, top, kill, df, du, tar, ssh, scp, netstat/ss, sudo, pipes and redirection), key files (/etc/hosts, /etc/passwd, /etc/shadow), Windows commands (ipconfig, tracert, netstat, nbtstat, tasklist, chkdsk) and keyboard shortcuts.
