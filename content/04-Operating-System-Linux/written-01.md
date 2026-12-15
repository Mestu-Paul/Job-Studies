# Operating System — Written Practice 01

17 questions, **10 marks** each. Answer in English, the way you will write in the exam.

**How to practise**
1. Write on paper, without a calculator. 10 minutes the first time, later **6 minutes**.
2. Then open the answer and mark yourself using the **marking points**.
3. If you score below 7, try again after 3 days.

If something is unclear, open that topic's note from the [README](README.md).

| Q | Topic | Score 1 | Score 2 |
|---|---|---|---|
| 1 | Process states | | |
| 2 | fork() | | |
| 3 | Process vs thread | | |
| 4 | Scheduling: FCFS, SJF, SRTF, RR | | |
| 5 | Preemptive priority, starvation | | |
| 6 | Critical section, producer–consumer | | |
| 7 | Deadlock | | |
| 8 | Banker's algorithm | | |
| 9 | Mutex vs semaphore, dining philosophers | | |
| 10 | First, best, worst fit | | |
| 11 | Paging, address translation | | |
| 12 | Paging vs segmentation, TLB | | |
| 13 | Virtual memory, page fault | | |
| 14 | Page replacement | | |
| 15 | Disk scheduling | | |
| 16 | File allocation, inode | | |
| 17 | I/O methods, Linux permission | | |

---

## Q1. Draw the process state diagram and explain each transition. Why is a direct transition from Waiting to Running not possible?

<details><summary>Answer</summary>

```
New --admit--> Ready --dispatch--> Running --exit--> Terminated
                 ^  ^                |  |
                 |  +--- preempt ----+  |
                 |                      | I/O or event wait
                 +--- I/O done --- Waiting <--+
```

| State | Meaning |
|---|---|
| New | Process is being created |
| Ready | In memory, waiting only for the CPU |
| Running | Instructions are being executed |
| Waiting | Waiting for I/O or an event |
| Terminated | Execution has finished |

| Transition | Cause |
|---|---|
| New → Ready | Long-term scheduler admits the process |
| Ready → Running | Short-term scheduler dispatches it |
| Running → Ready | Time quantum expires or a higher-priority process arrives |
| Running → Waiting | Process requests I/O or waits for an event |
| Waiting → Ready | I/O completes or the event occurs |
| Running → Terminated | Process exits |

**Waiting → Running:** when the I/O completes, the CPU may be running another process. The process must join the ready queue, and only the scheduler can select it from there.

**Marking:** diagram 4 · states 2 · transitions 2 · reason 2
</details>

## Q2. What does fork() return? How many times is "X" printed in each program? Explain.

```c
/* (a) */ fork(); fork(); printf("X\n");
/* (b) */ if (fork() == 0) fork(); printf("X\n");
```

<details><summary>Answer</summary>

`fork()` creates a copy of the calling process. Both continue from the next statement. It returns **0 to the child**, the **child's PID to the parent**, and **−1** on failure.

**(a) 4 times.** Each fork doubles the number of processes: 1 → 2 → 4. In general n consecutive forks give 2ⁿ processes.

**(b) 3 times.**

```
P  (fork returns PID, condition false) -------------> prints X
└─ C1 (fork returns 0, condition true, forks again) -> prints X
   └─ C2 --------------------------------------------> prints X
```

The parent skips the second fork, so only 3 processes reach printf.

**Marking:** return values 3 · (a) 3 · (b) with tree 4
</details>

## Q3. Differentiate between a process and a thread. Which resources are shared by threads of the same process?

<details><summary>Answer</summary>

| Basis | Process | Thread |
|---|---|---|
| Definition | Program in execution | Unit of execution inside a process |
| Address space | Separate | Shared with other threads |
| Creation and switching | Slow, more overhead | Fast, less overhead |
| Communication | Needs IPC (pipe, shared memory, message queue) | Direct through shared memory |
| Failure | Does not normally affect other processes | May terminate the whole process |
| Example | A browser and a word processor | Typing, spell check and autosave in a word processor |

**Shared:** code, global data, heap, open files.
**Private:** thread ID, program counter, registers, stack. Each thread makes its own function calls, so it needs its own stack and program counter.

**Marking:** 5 differences 5 · shared 2 · private 2 · example 1
</details>

## Q4. For the processes below, draw Gantt charts and find the average turnaround time and waiting time for FCFS, SJF (non-preemptive), SRTF and Round Robin (q = 2).

| Process | Arrival | Burst |
|---|---|---|
| P1 | 0 | 6 |
| P2 | 1 | 4 |
| P3 | 2 | 2 |
| P4 | 3 | 3 |

*(The exam usually asks for 1–2 algorithms. Here there are 4 for practice.)*

<details><summary>Answer</summary>

TAT = CT − AT, WT = TAT − BT

**FCFS**
```
| P1 | P2 | P3 | P4 |
0    6    10   12   15
```
**SJF** (at t = 6, P2, P3 and P4 are ready; the shortest runs first)
```
| P1 | P3 | P4 | P2 |
0    6    8    11   15
```
**SRTF**
```
| P1 | P2 | P3 | P2 | P4 | P1 |
0    1    2    4    7    10   15
```
At t = 2: P1 has 5 left, P2 has 3, P3 has 2, so P3 runs. At t = 4: P2 (3) and P4 (3) tie, and P2 arrived first.

**Round Robin, q = 2** (a new arrival enters the queue before the preempted process)
```
| P1 | P2 | P3 | P1 | P4 | P2 | P1 | P4 |
0    2    4    6    8    10   12   14   15
```

| | CT: P1, P2, P3, P4 | TAT | WT | Avg TAT | Avg WT |
|---|---|---|---|---|---|
| FCFS | 6, 10, 12, 15 | 6, 9, 10, 12 | 0, 5, 8, 9 | 9.25 | **5.5** |
| SJF | 6, 15, 8, 11 | 6, 14, 6, 8 | 0, 10, 4, 5 | 8.5 | **4.75** |
| SRTF | 15, 7, 4, 10 | 15, 6, 2, 7 | 9, 2, 0, 4 | 7.5 | **3.75** |
| RR | 14, 12, 6, 15 | 14, 11, 4, 12 | 8, 7, 2, 9 | 10.25 | **6.5** |

SRTF gives the minimum average waiting time.

**Marking (per algorithm):** Gantt chart 5 · table 3 · averages 2
</details>

## Q5. Using preemptive priority scheduling (smaller number = higher priority), draw the Gantt chart and find the average waiting time. What is starvation and how is it solved?

| Process | Arrival | Burst | Priority |
|---|---|---|---|
| P1 | 0 | 5 | 3 |
| P2 | 1 | 3 | 1 |
| P3 | 2 | 2 | 4 |
| P4 | 4 | 1 | 2 |

<details><summary>Answer</summary>

```
| P1 | P2 | P4 | P1 | P3 |
0    1    4    5    9    11
```

| Process | CT | TAT | WT |
|---|---|---|---|
| P1 | 9 | 9 | 4 |
| P2 | 4 | 3 | 0 |
| P3 | 11 | 9 | 7 |
| P4 | 5 | 1 | 0 |

Average WT = (4 + 0 + 7 + 0) / 4 = **2.75**. Average TAT = 22 / 4 = **5.5**.

**Starvation:** a low-priority process waits indefinitely because higher-priority processes keep arriving.
**Solution, aging:** the priority of a waiting process is gradually increased, so every process eventually gets the CPU.

**Marking:** Gantt 4 · calculation 3 · starvation 1.5 · aging 1.5
</details>

## Q6. State the three requirements of a critical-section solution. Solve the producer–consumer problem using semaphores.

<details><summary>Answer</summary>

1. **Mutual exclusion:** only one process may be in its critical section at a time.
2. **Progress:** if no process is inside, one of those wishing to enter must be selected without indefinite delay.
3. **Bounded waiting:** there is a limit on how many times others may enter before a waiting process does.

**Bounded buffer of size N:** `mutex = 1, empty = N, full = 0`

```c
// Producer                     // Consumer
while (true) {                  while (true) {
    produce item;                   wait(full);
    wait(empty);                    wait(mutex);
    wait(mutex);                    remove item;
    add item to buffer;             signal(mutex);
    signal(mutex);                  signal(empty);
    signal(full);                   consume item;
}                               }
```

- `empty` makes the producer wait when the buffer is full.
- `full` makes the consumer wait when the buffer is empty.
- `mutex` protects the buffer.

If the producer calls `wait(mutex)` before `wait(empty)` while the buffer is full, it sleeps holding the mutex. The consumer cannot enter, so a **deadlock** occurs.

**Marking:** requirements 3 · initial values 1 · code 4 · explanation 2
</details>

## Q7. Define deadlock. Explain the four necessary conditions and how each can be prevented. What are the other ways of handling deadlock?

<details><summary>Answer</summary>

**Deadlock** is a state in which each process in a set waits for a resource held by another process in the same set, so none can proceed.

| Condition | Meaning | Prevention |
|---|---|---|
| Mutual exclusion | A resource is used by one process at a time | Make resources sharable where possible, e.g. read-only files |
| Hold and wait | A process holds resources while waiting for more | Request all resources at once before starting |
| No preemption | Resources cannot be taken forcibly | Release held resources if a request cannot be granted |
| Circular wait | A circular chain of waiting processes exists | Number the resources and request them in increasing order |

All four must hold at the same time.

**Other methods**
- **Avoidance:** grant a request only if the system stays in a safe state (Banker's algorithm).
- **Detection and recovery:** find a cycle, then terminate a process or preempt a resource.
- **Ignorance (ostrich):** assume deadlocks are rare. Used by most general-purpose systems.

**Marking:** definition 1 · conditions 4 · prevention 3 · other methods 2
</details>

## Q8. A system has A = 9, B = 6, C = 8 instances. (a) Find the Need matrix and Available. (b) Is the system safe? (c) From the original state, can P2's request (1, 0, 1) be granted? (d) From the original state, can P1's request (1, 1, 1) be granted?

| Process | Allocation (A B C) | Max (A B C) |
|---|---|---|
| P1 | 1 1 0 | 6 4 3 |
| P2 | 2 0 1 | 3 1 2 |
| P3 | 2 1 2 | 5 3 3 |
| P4 | 1 1 1 | 2 2 4 |
| P5 | 0 1 2 | 4 3 5 |

<details><summary>Answer</summary>

**(a)** Total allocated = (6, 4, 6). **Available = (9, 6, 8) − (6, 4, 6) = (3, 2, 2)**. Need = Max − Allocation:

| Process | Need |
|---|---|
| P1 | 5 3 3 |
| P2 | 1 1 1 |
| P3 | 3 2 1 |
| P4 | 1 1 3 |
| P5 | 4 2 3 |

**(b)**

| Step | Process | Need ≤ Work? | New Work = Work + Allocation |
|---|---|---|---|
| 1 | P2 | (1,1,1) ≤ (3,2,2) | (5, 2, 3) |
| 2 | P3 | (3,2,1) ≤ (5,2,3) | (7, 3, 5) |
| 3 | P1 | (5,3,3) ≤ (7,3,5) | (8, 4, 5) |
| 4 | P4 | (1,1,3) ≤ (8,4,5) | (9, 5, 6) |
| 5 | P5 | (4,2,3) ≤ (9,5,6) | (9, 6, 8) = total ✓ |

The system is **safe**. One safe sequence is **P2, P3, P1, P4, P5**. Other valid sequences exist.

**(c)** (1,0,1) ≤ Need (1,1,1) and ≤ Available (3,2,2). Pretend to grant it: Available = (2,2,1), P2's Allocation = (3,0,2), Need = (0,1,0).
P2 can finish → (5,2,3), then P3, P1, P4, P5 as before. Safe, so the request is **granted**.

**(d)** (1,1,1) ≤ Need (5,3,3) and ≤ Available. Pretend to grant it: Available = (2,1,1), P1's Need = (4,2,2).
Only P2 can finish → (4,1,2). Now P1 needs B = 2, P3 needs B = 2, P5 needs B = 2, and P4 needs C = 3. None can proceed, so the state is **unsafe** and the request is **not granted**; P1 must wait.

**Marking:** (a) 3 · (b) 3 · (c) 2 · (d) 2
</details>

## Q9. Compare a mutex and a counting semaphore. Explain the dining philosophers problem and give a deadlock-free solution.

<details><summary>Answer</summary>

| Mutex | Counting semaphore |
|---|---|
| Locking mechanism | Signalling mechanism |
| Locked or unlocked | Any non-negative number of available resources |
| Only the owner can unlock it | Any process may signal it |
| Protects one critical section | Controls access to N identical resources |

**Problem:** five philosophers sit around a table with one fork between each pair, and each needs two forks to eat. If all pick up the left fork at once, each waits for the right fork forever. All four deadlock conditions hold.

**Solution:** break the circular wait by making the last philosopher pick up the forks in reverse order.

```c
semaphore fork[5] = {1, 1, 1, 1, 1};

void philosopher(int i) {
    int first  = (i == 4) ? 0 : i;
    int second = (i == 4) ? 4 : i + 1;
    while (true) {
        think();
        wait(fork[first]);
        wait(fork[second]);
        eat();
        signal(fork[second]);
        signal(fork[first]);
    }
}
```

Every philosopher takes the lower-numbered fork first, so no circular chain can form. Alternatively, allow at most four philosophers at the table.

**Marking:** comparison 4 · problem 3 · solution 3
</details>

## Q10. Free memory holes are 150, 400, 250 and 350 KB, in order. Processes of 220, 340, 130 and 240 KB arrive in that order. Show the allocation using first fit, best fit and worst fit. Distinguish internal and external fragmentation.

<details><summary>Answer</summary>

The unused part of a hole stays available (variable partitioning).

| Process | First fit | Best fit | Worst fit |
|---|---|---|---|
| 220 | 400 → 180 left | 250 → 30 left | 400 → 180 left |
| 340 | 350 → 10 left | 350 → 10 left | 350 → 10 left |
| 130 | 150 → 20 left | 150 → 20 left | 250 → 120 left |
| 240 | 250 → 10 left | 400 → 160 left | **Must wait** |
| Holes left | 20, 180, 10, 10 | 20, 160, 30, 10 | 150, 180, 120, 10 |

In worst fit the total free space is 460 KB, but the largest hole is 180 KB. So 240 KB cannot be allocated. This is external fragmentation.

| Internal | External |
|---|---|
| Waste inside an allocated block | Free space split into scattered holes |
| Fixed partitions, paging | Variable partitions, segmentation |
| Reduced by smaller pages | Solved by compaction or paging |

**Marking:** allocations 6 · observation 1 · fragmentation 3
</details>

## Q11. (a) Page size is 1024 bytes and page 4 is stored in frame 7. Find the physical address of logical address 5000. (b) A system has 32-bit virtual addresses, 4 KB pages and 4-byte page-table entries. Find the offset bits, number of entries and page-table size.

<details><summary>Answer</summary>

**(a)**
Page number = ⌊5000 / 1024⌋ = **4**
Offset = 5000 − 4 × 1024 = **904**
Physical address = 7 × 1024 + 904 = **8072**

```
Logical address → [ page 4 | offset 904 ]
                      |           |
                 page table       |  (unchanged)
                      ↓           ↓
Physical address → [ frame 7 | offset 904 ] = 8072
```

**(b)**
4 KB = 2¹² bytes → offset = **12 bits**
Page-number bits = 32 − 12 = 20 → entries = 2²⁰ = **1,048,576**
Page-table size = 2²⁰ × 4 bytes = **4 MB** per process

**Marking:** (a) 5 with diagram · (b) 5
</details>

## Q12. Compare paging and segmentation. A TLB access takes 10 ns, a memory access takes 100 ns and the TLB hit ratio is 90%. Find the effective access time and the improvement over a system without a TLB.

<details><summary>Answer</summary>

| Basis | Paging | Segmentation |
|---|---|---|
| Unit size | Fixed | Variable |
| Division | Physical, invisible to the programmer | Logical: code, data, stack |
| Fragmentation | Internal | External |
| Table entry | Frame number | Base and limit |
| Address | Page number + offset | Segment number + offset |

**EAT**
Hit: 10 + 100 = 110 ns
Miss: 10 + 100 (page table) + 100 (data) = 210 ns
EAT = 0.9 × 110 + 0.1 × 210 = 99 + 21 = **120 ns**

Without a TLB each reference needs two memory accesses = 200 ns. Improvement = (200 − 120) / 200 = **40%**.

**Marking:** comparison 5 · EAT 3 · improvement 2
</details>

## Q13. What is virtual memory? Describe the steps in handling a page fault. Memory access time is 200 ns, page-fault service time is 8 ms and the page-fault rate is 1 in 1000. Find the effective access time.

<details><summary>Answer</summary>

**Virtual memory** lets a process execute even when it is not completely in main memory. Programs can be larger than physical memory, and more processes can be kept in memory. It is usually implemented by **demand paging**, where a page is loaded only when it is referenced.

**Page-fault handling**
1. The process refers to a page whose valid bit is 0, causing a trap to the OS.
2. The OS checks whether the reference is legal. If not, the process is terminated.
3. The OS finds a free frame. If none is free, it selects a victim page and writes it to disk if it is dirty.
4. The required page is read from disk into the frame.
5. The page table is updated and the valid bit is set to 1.
6. The interrupted instruction is restarted.

**Calculation:** p = 0.001, service time = 8 ms = 8,000,000 ns
EAT = (1 − 0.001) × 200 + 0.001 × 8,000,000 = 199.8 + 8000 = **8199.8 ns ≈ 8.2 µs**

This is about 41 times slower than a normal access, so the page-fault rate must be kept very low.

**Marking:** definition 2 · steps 5 · calculation 3
</details>

## Q14. For the reference string 2, 3, 2, 1, 5, 2, 4, 5, 3, 2, 5, 2 with 3 frames, find the page faults using FIFO, LRU and Optimal. What is Belady's anomaly?

<details><summary>Answer</summary>

F = fault, H = hit. Each column shows the frames after the reference.

**FIFO: 9 faults**

| Ref | 2 | 3 | 2 | 1 | 5 | 2 | 4 | 5 | 3 | 2 | 5 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| f1 | 2 | 2 | 2 | 2 | 5 | 5 | 5 | 5 | 3 | 3 | 3 | 3 |
| f2 | | 3 | 3 | 3 | 3 | 2 | 2 | 2 | 2 | 2 | 5 | 5 |
| f3 | | | | 1 | 1 | 1 | 4 | 4 | 4 | 4 | 4 | 2 |
| | F | F | H | F | F | F | F | H | F | H | F | F |

**LRU: 7 faults**

| Ref | 2 | 3 | 2 | 1 | 5 | 2 | 4 | 5 | 3 | 2 | 5 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| f1 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 3 | 3 | 3 |
| f2 | | 3 | 3 | 3 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| f3 | | | | 1 | 1 | 1 | 4 | 4 | 4 | 2 | 2 | 2 |
| | F | F | H | F | F | H | F | H | F | F | H | H |

**Optimal: 6 faults**

| Ref | 2 | 3 | 2 | 1 | 5 | 2 | 4 | 5 | 3 | 2 | 5 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| f1 | 2 | 2 | 2 | 2 | 2 | 2 | 4 | 4 | 4 | 4 | 4 | 4 |
| f2 | | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 2 | 2 | 2 |
| f3 | | | | 1 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| | F | F | H | F | F | H | F | H | H | F | H | H |

When 2 returns in Optimal, pages 3 and 4 are never used again, so either may be replaced. The fault count stays the same.

**Belady's anomaly:** with some algorithms, such as FIFO, increasing the number of frames can increase page faults. For 1,2,3,4,1,2,5,1,2,3,4,5 FIFO gives 9 faults with 3 frames and 10 with 4. LRU and Optimal do not suffer from it.

**Marking:** each trace 2.5 · Belady 2.5
</details>

## Q15. A disk has cylinders 0–199. The head is at 50 and moving toward 199. Requests arrive in the order 82, 170, 43, 140, 24, 16, 190. Find the total head movement for FCFS, SSTF, SCAN, C-SCAN and LOOK.

<details><summary>Answer</summary>

| Algorithm | Order | Calculation | Total |
|---|---|---|---|
| FCFS | 50→82→170→43→140→24→16→190 | 32+88+127+97+116+8+174 | **642** |
| SSTF | 50→43→24→16→82→140→170→190 | 7+19+8+66+58+30+20 | **208** |
| SCAN | 50→82→140→170→190→199→43→24→16 | (199−50) + (199−16) | **332** |
| C-SCAN | 50→82→140→170→190→199→0→16→24→43 | 149 + 199 + 43 | **391** |
| LOOK | 50→82→140→170→190→43→24→16 | (190−50) + (190−16) | **314** |

For C-SCAN the return jump (199 → 0) is counted. If it is not counted, the total is 192. State the assumption in the answer.

SSTF is the shortest here but may starve distant requests. SCAN and C-SCAN avoid this, and C-SCAN gives a more uniform waiting time.

**Marking:** each algorithm 1.5 · assumption 1 · comparison 1.5
</details>

## Q16. Explain the contiguous, linked and indexed file-allocation methods. What information does a UNIX inode store?

<details><summary>Answer</summary>

| | Contiguous | Linked | Indexed |
|---|---|---|---|
| Idea | File occupies consecutive blocks | Each block points to the next | An index block holds all block addresses |
| Sequential access | Very fast | Good | Good |
| Direct access | Yes | Slow, must follow pointers | Yes |
| External fragmentation | Yes | No | No |
| File growth | Difficult | Easy | Easy, up to the index size |
| Weakness | Size must be known in advance | A broken pointer loses the rest | Overhead of the index block |
| Example | CD-ROM (ISO 9660) | FAT (links kept in a table) | UNIX inode |

**Inode stores:** file type and permissions, owner and group ID, file size, timestamps, link count, and addresses of data blocks (direct and indirect).
**It does not store the file name.** The name is kept in the directory entry, which maps it to the inode number.

**Marking:** three methods 6 · inode contents 3 · file name point 1
</details>

## Q17. (a) Compare polling, interrupt-driven I/O and DMA. (b) Explain the permission string `-rwxr-x--x` and give the chmod command that sets it.

<details><summary>Answer</summary>

**(a)**

| Basis | Polling | Interrupt-driven | DMA |
|---|---|---|---|
| Method | CPU repeatedly checks the device | Device interrupts the CPU when ready | DMA controller transfers a whole block |
| CPU use | Wasted in busy waiting | Free between interrupts | Only at the start and end |
| Interrupts | None | One per small unit of data | One per block |
| Best for | Very fast or simple devices | Keyboard, mouse | Disk, network card |

**(b)** The first character `-` means a regular file. r = 4, w = 2, x = 1.

| Class | Permission | Value |
|---|---|---|
| Owner | rwx | 4 + 2 + 1 = 7 |
| Group | r-x | 4 + 0 + 1 = 5 |
| Others | --x | 0 + 0 + 1 = 1 |

Command: `chmod 751 filename`, or `chmod u=rwx,g=rx,o=x filename`.

**Marking:** (a) 5 · (b) meaning 3, command 2
</details>
