# Operating System & Linux — MCQ Set 05: in-depth topics (scheduling, sync, memory, storage, I/O, protection)

> 40 questions · ~25 minutes · write your answers on the line at the bottom, then open the key.

**1.** Using **preemptive** priority scheduling (lower number = higher priority; ties broken by arrival), what is the average waiting time?

| Process | Arrival | Burst | Priority |
|---|---|---|---|
| P1 | 0 | 5 | 2 |
| P2 | 1 | 3 | 1 |
| P3 | 2 | 4 | 3 |
| P4 | 3 | 2 | 1 |

- a) 3.0 ms
- b) 4.25 ms
- c) 3.5 ms
- d) 2.75 ms

**2.** The CPU becomes free under HRRN. Waiting times and bursts are: A (waited 6, burst 3), B (waited 9, burst 9), C (waited 3, burst 1), D (waited 10, burst 4). Which process runs next?
- a) A
- b) B
- c) D
- d) C

**3.** An MLFQ has Q0 (RR, q = 8 ms), Q1 (RR, q = 16 ms) and Q2 (FCFS). A single CPU-bound process needing 40 ms enters an otherwise empty system. Where does it finish?
- a) In Q1, after 32 ms there
- b) In Q2, after 16 ms there
- c) In Q0, after 40 ms there
- d) In Q2, after 24 ms there

**4.** A high-priority task waits for a mutex held by a low-priority task, while a medium-priority task keeps running. The standard fix is:
- a) Aging
- b) Priority inheritance
- c) Increasing the time quantum
- d) Banker's algorithm

**5.** Which scheduling algorithm can **never** cause starvation?
- a) HRRN
- b) SJF
- c) Preemptive priority
- d) Multilevel queue with fixed priority

**6.** Two periodic real-time tasks: T1 needs 25 ms every 50 ms, T2 needs 30 ms every 75 ms. Which statement is correct?
- a) Neither RM nor EDF can schedule them, since utilization exceeds 100%
- b) RM's utilization bound guarantees them, so EDF is unnecessary
- c) Utilization is 0.9: above RM's bound for 2 tasks (≈ 0.83), so RM isn't guaranteed, but EDF can schedule them
- d) Utilization is 0.75, so both RM and EDF work

**7.** In a multilevel **queue** (not feedback) scheduler:
- a) Processes move down when they use a whole quantum
- b) Aging promotes long-waiting processes
- c) Every queue must use Round Robin
- d) Each process is permanently assigned to one queue

**8.** A program is 20% serial. By Amdahl's law, what speedup does it get on 4 cores?
- a) 2.5×
- b) 4×
- c) 3.2×
- d) 5×

**9.** Exponential averaging with α = 0.5 and initial prediction τ₀ = 12. The next two actual bursts are 8 and 6. What is the prediction τ₂?
- a) 7
- b) 10
- c) 8
- d) 9

**10.** Which thread-cancellation type lets the target thread stop only at safe points?
- a) Asynchronous cancellation
- b) Deferred cancellation
- c) Cascading termination
- d) Signal-and-continue

**11.** In the blocking semaphore implementation, a semaphore's value is −4. This means:
- a) The semaphore is corrupted
- b) 4 resources are free
- c) 4 processes are blocked on it
- d) 4 signal() calls are pending

**12.** In the **first** readers–writers problem, who can starve?
- a) Readers
- b) Writers
- c) Both equally
- d) Neither

**13.** A simple spinlock built with `test_and_set` guarantees mutual exclusion but **not**:
- a) Atomicity
- b) Progress
- c) Bounded waiting
- d) Mutual exclusion on multiprocessors

**14.** A monitor's condition variable `x.signal()` is called when no process is waiting on `x`. What happens?
- a) Nothing; the signal is lost
- b) A counter is incremented, as with a semaphore
- c) The calling process blocks
- d) A deadlock occurs

**15.** In Banker's algorithm, P2 has Need = (2, 1, 1) and Available = (1, 2, 2). P2 requests (2, 0, 0). The OS:
- a) Grants it, since Request ≤ Need
- b) Raises an error, since Request > Need
- c) Grants it if the resulting state is safe
- d) Makes P2 wait, since Request > Available

**16.** Available = (3, 2). Allocation / Need: P0 (1,1) / (4,2), P1 (2,0) / (1,2), P2 (1,1) / (3,1). Which is a safe sequence?
- a) P0, P1, P2
- b) P0, P2, P1
- c) P1, P0, P2
- d) No safe sequence exists

**17.** How does the deadlock **detection** algorithm differ from Banker's safety algorithm?
- a) It uses the Max matrix instead of Allocation
- b) It uses the current Request matrix instead of Need
- c) It works only for single-instance resources
- d) It never marks any process as finished at the start

**18.** During deadlock recovery by resource preemption, the same process keeps being chosen as the victim. The fix is:
- a) Include the number of rollbacks in the cost factor
- b) Abort all deadlocked processes
- c) Use a wait-for graph
- d) Increase the degree of multiprogramming

**19.** Relocation register = 12000, limit register = 3000. A process generates logical address 2500. The physical address is:
- a) 9500
- b) 2500
- c) Trap: addressing error
- d) 14500

**20.** Using the buddy system on a free 1 MB block, a 100 KB request is made. What block size is allocated, and how much internal fragmentation results?
- a) 128 KB, 28 KB
- b) 100 KB, 0 KB
- c) 256 KB, 156 KB
- d) 64 KB, none

**21.** Which kernel memory allocator keeps per-object-type caches of pre-created objects and has no fragmentation?
- a) Buddy system
- b) Best fit
- c) Slab allocation
- d) Next fit

**22.** Two-level paging with 32-bit logical addresses and 4 KB pages, where the outer page table index uses 10 bits. How is the address split (outer | inner | offset)?
- a) 12 | 10 | 10
- b) 10 | 10 | 12
- c) 10 | 12 | 10
- d) 8 | 12 | 12

**23.** Segment 1 has base 2000 and limit 600. What is the physical address for logical address (1, 450)?
- a) 2600
- b) 1550
- c) Trap
- d) 2450

**24.** An inverted page table has:
- a) One entry per virtual page of each process
- b) One entry per physical frame, for the whole system
- c) One entry per segment
- d) One entry per TLB slot

**25.** A TLB has 128 entries and the page size is 4 KB. What is the TLB reach?
- a) 512 KB
- b) 128 KB
- c) 4 MB
- d) 32 KB

**26.** Memory access time = 100 ns, page-fault service time = 10 ms, page-fault rate p = 0.0001. The effective access time is about:
- a) 100 ns
- b) 1.1 µs
- c) 10 µs
- d) 200 ns

**27.** 60 frames are shared by proportional allocation between P1 (20 pages) and P2 (100 pages). How many frames does P1 get?
- a) 30
- b) 20
- c) 12
- d) 10

**28.** Reference string 1 2 3 4 3 4 5 5 3 6, working-set window Δ = 8. What is the working-set size at the end?
- a) 3
- b) 4
- c) 5
- d) 6

**29.** In the clock algorithm, the pointer is at page A (reference bit 1), followed by B (bit 0) and C (bit 1). A page fault occurs. Which page is replaced?
- a) A
- b) C
- c) B
- d) None; all bits are cleared and the fault waits

**30.** In the enhanced second-chance algorithm, which (reference, modify) class is the best victim?
- a) (1, 1)
- b) (0, 1)
- c) (1, 0)
- d) (0, 0)

**31.** Which pair of algorithms are stack algorithms and so never suffer Belady's anomaly?
- a) FIFO and LRU
- b) LRU and Optimal
- c) FIFO and clock
- d) Clock and MFU

**32.** A 6,000 RPM disk has an average seek time of 4 ms. Reading the data takes 5 ms of transfer time. What is the average access time?
- a) 14 ms
- b) 19 ms
- c) 9 ms
- d) 10 ms

**33.** A RAID 5 array uses 5 disks of 4 TB each. What is the usable capacity?
- a) 20 TB
- b) 12 TB
- c) 16 TB
- d) 10 TB

**34.** Which RAID level survives **two** simultaneous disk failures?
- a) RAID 6
- b) RAID 5
- c) RAID 0
- d) RAID 4

**35.** Which statement about SAN and NAS is correct?
- a) NAS gives block-level access over a dedicated Fibre Channel network
- b) SAN gives block-level access over a dedicated network; NAS shares files over a LAN using NFS/SMB
- c) Both give only file-level access
- d) SAN is a type of RAID controller

**36.** An inode has 10 direct pointers and 1 single-indirect pointer. Block size = 2 KB, pointer size = 4 bytes. What is the maximum file size?
- a) 532 KB
- b) 1024 KB
- c) 1044 KB
- d) 2068 KB

**37.** Blocks 0–7 of a disk; blocks 1, 2 and 5 are free. Using the convention 1 = free, the bit vector is:
- a) 10011011
- b) 01100100
- c) 01100010
- d) 00100110

**38.** Which directory structure allows shared subdirectories and files but no cycles?
- a) Two-level directory
- b) Single-level directory
- c) General graph directory
- d) Acyclic-graph directory

**39.** How does asynchronous I/O differ from non-blocking I/O?
- a) Asynchronous I/O suspends the process until the transfer finishes
- b) Non-blocking returns what's available now; asynchronous starts the full transfer and notifies the process when it's done
- c) They are the same thing
- d) Non-blocking I/O always uses DMA; asynchronous never does

**40.** Storing the access matrix **by rows**, so each domain keeps a list of <object, rights>, is called a:
- a) Capability list
- b) Access-control list
- c) Global table
- d) Lock–key scheme

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | c | P1 0–1, P2 1–4 (P4 arrives at 3 with equal priority; P2 arrived first, so it continues), P4 4–6, P1 6–10, P3 10–14. WT = CT − AT − BT: P1 10−0−5 = 5, P2 4−1−3 = 0, P3 14−2−4 = 8, P4 6−3−2 = 1 → 14/4 = 3.5. (4.25 = non-preemptive: P1 0–5, P2 5–8, P4 8–10, P3 10–14) |
| 2 | d | Ratio = (W + S)/S: A 9/3 = 3, B 18/9 = 2, C 4/1 = **4**, D 14/4 = 3.5 → C |
| 3 | b | 8 ms in Q0 (demoted), 16 ms in Q1 (demoted), remaining 40 − 24 = 16 ms in Q2 (FCFS) |
| 4 | b | Priority inversion is fixed by priority inheritance (or priority ceiling). Aging fixes starvation |
| 5 | a | HRRN's ratio grows with waiting time, so every process eventually wins. The others can starve |
| 6 | c | U = 25/50 + 30/75 = 0.5 + 0.4 = 0.9. RM bound for 2 tasks = 2(√2 − 1) ≈ 0.828, so RM isn't guaranteed; EDF works up to 1.0 |
| 7 | d | MLQ: fixed queue assignment. Moving between queues and aging are MLFQ features; each queue can use any algorithm |
| 8 | a | 1 / (0.2 + 0.8/4) = 1 / 0.4 = 2.5×. (5× = the maximum with infinite cores, 1/0.2) |
| 9 | c | τ₁ = 0.5·8 + 0.5·12 = 10; τ₂ = 0.5·6 + 0.5·10 = 8 |
| 10 | b | Deferred cancellation: the target checks at cancellation points. Asynchronous kills immediately |
| 11 | c | Negative value: \|value\| = number of processes waiting |
| 12 | b | Readers have priority: as long as readers keep coming, read_count never reaches 0, so writers wait forever |
| 13 | c | A process can lose the test_and_set race again and again, so there's no bound on its wait |
| 14 | a | A condition-variable signal with no waiter has no effect. A semaphore signal would increment the value |
| 15 | d | Step 1: (2,0,0) ≤ Need (2,1,1) ✓. Step 2: (2,0,0) ≤ Available (1,2,2)? No (2 > 1) → wait |
| 16 | c | Work (3,2): P1 (1,2) ✓ → (5,2); P0 (4,2) ✓ → (6,3); P2 (3,1) ✓ → (7,4). Options a and b fail at once: P0 needs 4 of A, only 3 available. (P2, P1, P0 would also be safe) |
| 17 | b | Detection uses Request (current demands), needs no Max, and starts processes holding nothing as finished |
| 18 | a | Counting rollbacks in the cost stops one process being the victim forever |
| 19 | d | 2500 < limit 3000 → physical = 12000 + 2500 = 14500 |
| 20 | a | Rounded up to the next power of 2: 128 KB (1 MB → 512 → 256 → 128). Waste = 128 − 100 = 28 KB |
| 21 | c | Slab allocation: caches of exactly sized objects, no fragmentation (Linux SLAB/SLUB) |
| 22 | b | Offset = log₂ 4096 = 12 bits; 32 − 12 = 20 page bits = 10 outer + 10 inner |
| 23 | d | 450 < 600 → 2000 + 450 = 2450 |
| 24 | b | One system-wide table with one entry <pid, page> per physical frame |
| 25 | a | 128 × 4 KB = 512 KB |
| 26 | b | 0.9999 × 100 + 0.0001 × 10,000,000 = 99.99 + 1,000 ≈ 1,100 ns ≈ 1.1 µs |
| 27 | d | 20 / 120 × 60 = 10 (P2 gets 50) |
| 28 | b | Last 8 references: 3 4 3 4 5 5 3 6 → {3, 4, 5, 6} → WSS = 4 |
| 29 | c | A has bit 1 → second chance (bit cleared to 0), move on; B has bit 0 → replaced |
| 30 | d | (0, 0): not recently used and clean, so no write-back is needed |
| 31 | b | LRU and Optimal are stack algorithms. FIFO (and clock, which can degrade to FIFO) can show Belady's anomaly |
| 32 | a | One rotation = 60/6000 s = 10 ms → average latency 5 ms. 4 + 5 + 5 = 14 ms |
| 33 | c | RAID 5: (n − 1) × C = 4 × 4 = 16 TB (one disk's worth of space holds parity) |
| 34 | a | RAID 6 has two independent parity blocks. RAID 4/5 survive one failure; RAID 0 none |
| 35 | b | SAN = block-level, dedicated network (Fibre Channel, iSCSI). NAS = file-level over a LAN (NFS, SMB) |
| 36 | c | Pointers per block = 2048 / 4 = 512. (10 + 512) × 2 KB = 1044 KB |
| 37 | b | Positions 0–7: 0 1 1 0 0 1 0 0 |
| 38 | d | Acyclic graph allows sharing (links) without cycles. General graph allows cycles |
| 39 | b | Non-blocking = return immediately with what's there; asynchronous = whole transfer in the background, then notify |
| 40 | a | Rows = per-domain capability lists. Columns = per-object ACLs |

</details>
