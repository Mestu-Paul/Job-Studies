# Operating System & Linux

Protita note chhoto, ar ekta matro topic. Ekta shesh koro, tick dao, tarpor porer ta.

**Ekta note shesh mane 4 ta kaj:** pora → "Na dekhe bolo" → MCQ → written.

## Progress (21 ta note)

### Din 1

- [ ] [01. OS Basics ar Kernel](notes/01-os-basics.md) — MCQ 8 ta
- [ ] [02. Boot Process](notes/02-boot-process.md) — MCQ 8 ta
- [ ] [03. Process, State, PCB](notes/03-process.md) — MCQ 7 ta, written Q1
- [ ] [04. fork(), Zombie, Orphan](notes/04-fork-zombie-orphan.md) — MCQ 3 ta, written Q2
- [ ] [05. Thread](notes/05-thread.md) — MCQ 5 ta, written Q3

### Din 2

- [ ] [06. CPU Scheduling 1: FCFS, SJF, SRTF](notes/06-scheduling-fcfs-sjf-srtf.md) — MCQ 7 ta, written Q4 (FCFS, SJF, SRTF)
- [ ] [07. CPU Scheduling 2: Round Robin, Priority](notes/07-scheduling-rr-priority.md) — MCQ 5 ta, written Q4 (RR), Q5

### Din 3

- [ ] [08. Synchronization, Mutex, Semaphore](notes/08-synchronization.md) — MCQ 8 ta, written Q6, Q9
- [ ] [09. Deadlock](notes/09-deadlock.md) — MCQ 7 ta, written Q7
- [ ] [10. Banker's Algorithm](notes/10-bankers-algorithm.md) — MCQ 3 ta, written Q8

### Din 4

- [ ] [11. Memory Allocation ar Fragmentation](notes/11-memory-fragmentation.md) — MCQ 1 ta, written Q10
- [ ] [12. Paging, Address Translation, TLB](notes/12-paging-tlb.md) — MCQ 9 ta, written Q11, Q12

### Din 5

- [ ] [13. Virtual Memory, Page Fault, Thrashing](notes/13-virtual-memory.md) — MCQ 6 ta, written Q13
- [ ] [14. Page Replacement: FIFO, LRU, Optimal](notes/14-page-replacement.md) — MCQ 4 ta, written Q14

### Din 6 (7 h)

- [ ] [15. Disk Scheduling](notes/15-disk-scheduling.md), written Q15
- [ ] [16. File System](notes/16-file-system.md), written Q16
- [ ] [17. I/O, Interrupt, System Call](notes/17-io-interrupt-system-call.md) — MCQ 9 ta, written Q17 (a)
- [ ] [18. Linux Permission ar Important File](notes/18-linux-permission-files.md) — MCQ 11 ta, written Q17 (b)
- [ ] [19. Linux Commands](notes/19-linux-commands.md) — MCQ 12 ta
- [ ] [20. Windows Commands ar Shortcut](notes/20-windows-commands.md) — MCQ 7 ta

### Din 7 (7 h)

- [ ] [21. Final Revision](notes/21-final-revision.md)

## Practice file

- [mcq-01](mcq-01.md): OS basics, boot, process, thread
- [mcq-02](mcq-02.md): scheduling, synchronization, deadlock
- [mcq-03](mcq-03.md): memory, I/O, system call
- [mcq-04](mcq-04.md): Linux ar Windows command
- [written-01](written-01.md): 17 ta written question, model answer shoho

## Exam e ki ashe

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
