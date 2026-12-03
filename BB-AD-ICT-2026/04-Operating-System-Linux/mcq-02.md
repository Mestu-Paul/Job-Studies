# Operating System & Linux — MCQ Set 02: CPU scheduling, synchronization & deadlock

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** For a set of processes that are all available at time 0, which algorithm gives the minimum average waiting time?
- a) FCFS
- b) Round robin
- c) SJF
- d) Priority

**2.** Three processes arrive at time 0 in the order P1, P2, P3 with CPU bursts 10, 4 and 2 ms. What is the average waiting time under FCFS?
- a) 2.67 ms
- b) 8 ms
- c) 13.33 ms
- d) 10 ms

**3.** The same three processes (P1 = 10, P2 = 4, P3 = 2 ms, all arriving at time 0) are scheduled with non-preemptive SJF. What is the average waiting time?
- a) 2.67 ms
- b) 8 ms
- c) 4.67 ms
- d) 5.33 ms

**4.** In priority scheduling, a low-priority process may wait indefinitely because higher-priority processes keep arriving. This problem and its usual solution are:
- a) Deadlock; Banker's algorithm
- b) Starvation; aging
- c) Thrashing; working-set model
- d) Convoy effect; round robin

**5.** Which scheduling algorithm is always non-preemptive?
- a) Round robin
- b) SRTF
- c) FCFS
- d) Preemptive priority

**6.** Using SRTF (preemptive SJF), what is the average waiting time for these processes?

| Process | Arrival (ms) | Burst (ms) |
|---|---|---|
| P1 | 0 | 6 |
| P2 | 1 | 3 |
| P3 | 2 | 1 |
| P4 | 4 | 2 |

- a) 3.75 ms
- b) 4.5 ms
- c) 5 ms
- d) 2 ms

**7.** If the time quantum in round robin is made larger than every process's burst, RR behaves like:
- a) SJF
- b) FCFS
- c) Priority
- d) SRTF

**8.** The "convoy effect", where short processes wait behind one long CPU-bound process, is associated with:
- a) FCFS
- b) Round robin
- c) SRTF
- d) Multilevel feedback queue

**9.** Processes P1 (burst 6), P2 (burst 3) and P3 (burst 1) all arrive at time 0 in that order. Round robin with quantum 2 ms is used. What is the average waiting time?
- a) 5.00 ms
- b) 7.67 ms
- c) 4.33 ms
- d) 3.33 ms

**10.** Non-preemptive priority scheduling is used, and a lower number means higher priority. All processes arrive at time 0. What is the average waiting time?

| Process | Burst (ms) | Priority |
|---|---|---|
| P1 | 4 | 3 |
| P2 | 2 | 1 |
| P3 | 6 | 4 |
| P4 | 3 | 2 |

- a) 7.75 ms
- b) 7.25 ms
- c) 5.5 ms
- d) 4 ms

**11.** Which scheduling algorithm can never cause starvation?
- a) SJF
- b) SRTF
- c) Priority
- d) Round robin

**12.** In CPU scheduling, the "response time" of a process is:
- a) The total time from arrival to completion
- b) The total time spent waiting in the ready queue
- c) The time from arrival until the process first gets the CPU
- d) The number of processes completed per unit time

**13.** Several processes access and update shared data concurrently, and the final result depends on the order in which they run. This is called a:
- a) Deadlock
- b) Race condition
- c) Starvation
- d) Thrashing

**14.** Which is NOT a requirement for a correct solution to the critical-section problem?
- a) Mutual exclusion
- b) Progress
- c) Bounded waiting
- d) Processes must execute at known relative speeds

**15.** A counting semaphore is initialised to 10. Then 6 `wait()` (P) operations and 4 `signal()` (V) operations are performed. What is its final value?
- a) 8
- b) 12
- c) 0
- d) 4

**16.** In the bounded-buffer producer–consumer solution with a buffer of N slots, the semaphores are initialised as:
- a) mutex = 0, empty = 0, full = N
- b) mutex = 1, empty = N, full = 0
- c) mutex = 1, empty = 0, full = N
- d) mutex = N, empty = 1, full = 0

**17.** The key difference between a mutex and a binary semaphore is:
- a) A mutex has ownership: only the thread that locked it should unlock it
- b) A mutex can hold any non-negative integer value
- c) A binary semaphore can be used by only one process in its lifetime
- d) A mutex never makes a thread wait

**18.** A lock in which a waiting thread loops continuously, checking whether the lock has become free, is a:
- a) Monitor
- b) Spinlock
- c) Condition variable
- d) Barrier

**19.** Dijkstra's P and V operations on a semaphore correspond to:
- a) `signal()` and `wait()`
- b) `fork()` and `join()`
- c) `wait()` and `signal()`
- d) `read()` and `write()`

**20.** Peterson's solution is a software solution to the critical-section problem for:
- a) Any number of processes
- b) Exactly two processes
- c) Kernel threads only
- d) Single-CPU systems only

**21.** Which is NOT one of the four necessary conditions for deadlock?
- a) Mutual exclusion
- b) Hold and wait
- c) Preemption
- d) Circular wait

**22.** A system requires every process to request all the resources it will ever need before it starts executing. Which deadlock condition does this break?
- a) Mutual exclusion
- b) Circular wait
- c) No preemption
- d) Hold and wait

**23.** Resource types are numbered, and every process must request resources only in increasing order of number. This prevents:
- a) Circular wait
- b) Hold and wait
- c) Mutual exclusion
- d) No preemption

**24.** The Banker's algorithm is a technique for deadlock:
- a) Prevention
- b) Avoidance
- c) Detection
- d) Recovery

**25.** Four processes share identical resource units. Each process may need up to 3 units. What is the minimum number of units that guarantees deadlock can never occur?
- a) 12
- b) 8
- c) 9
- d) 7

**26.** A system has 6 tape drives. Each process needs at most 3 drives. What is the maximum number of processes that can run concurrently with deadlock guaranteed impossible?
- a) 2
- b) 3
- c) 1
- d) 6

**27.** A system has 10 instances of one resource type. Using the Banker's algorithm, which statement is correct?

| Process | Max | Allocated |
|---|---|---|
| P0 | 7 | 3 |
| P1 | 4 | 2 |
| P2 | 6 | 3 |

- a) The state is unsafe
- b) The state is safe, and P0 must run first
- c) The state is safe, and P2 must run first
- d) The state is safe, and P1 must run first

**28.** In a resource-allocation graph where every resource type has exactly one instance, a cycle means:
- a) A deadlock exists
- b) A deadlock may or may not exist
- c) There is no deadlock
- d) The system is in a safe state

**29.** If a system is in an unsafe state (in the Banker's sense), then:
- a) It is already deadlocked
- b) Deadlock will certainly occur
- c) No deadlock can occur
- d) Deadlock may occur but is not certain

**30.** Ignoring deadlocks because they are rare — the approach taken by most general-purpose OSes such as Linux and Windows — is called the:
- a) Ostrich algorithm
- b) Banker's algorithm
- c) Wait-for graph method
- d) Wound–wait scheme

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | c | SJF is provably optimal for average waiting time (preemptive form: SRTF) |
| 2 | b | Gantt P1 0–10, P2 10–14, P3 14–16. WT = 0 + 10 + 14 = 24 → 24/3 = 8. (13.33 is the average turnaround) |
| 3 | a | Order P3 0–2, P2 2–6, P1 6–16. WT = 0 + 2 + 6 = 8 → 8/3 = 2.67. (8 is the average turnaround) |
| 4 | b | Indefinite blocking = starvation; aging gradually raises the priority of waiting processes |
| 5 | c | FCFS never takes the CPU away from a running process. RR, SRTF, preemptive priority all preempt |
| 6 | d | P1 0–1, P2 1–2, P3 2–3, P2 3–5, P4 5–7, P1 7–12. WT = CT − AT − BT: P1 12−0−6 = 6, P2 5−1−3 = 1, P3 3−2−1 = 0, P4 7−4−2 = 1 → 8/4 = 2. (3.75 = non-preemptive SJF, 4.5 = FCFS, 5 = SRTF average turnaround) |
| 7 | b | With a huge quantum each process runs to completion in arrival order = FCFS |
| 8 | a | Convoy effect is the classic FCFS weakness |
| 9 | c | P1 0–2, P2 2–4, P3 4–5 (done), P1 5–7, P2 7–8 (done), P1 8–10 (done). WT: P1 10−6 = 4, P2 8−3 = 5, P3 5−1 = 4 → 13/3 = 4.33. (5.00 = FCFS, 7.67 = RR average turnaround) |
| 10 | d | Order P2 0–2, P4 2–5, P1 5–9, P3 9–15. WT = 0 + 2 + 5 + 9 = 16 → 16/4 = 4. (7.75 = average turnaround; 7.25 = if higher number meant higher priority; 5.5 = FCFS) |
| 11 | d | RR gives every ready process a turn within (n − 1) quanta. SJF, SRTF and priority can starve |
| 12 | c | Response time = first run − arrival. a = turnaround, b = waiting, d = throughput |
| 13 | b | Definition of a race condition; fixed by making the shared access a critical section |
| 14 | d | Silberschatz: the three requirements are mutual exclusion, progress, bounded waiting, with **no** assumption about relative speeds |
| 15 | a | 10 − 6 + 4 = 8 |
| 16 | b | mutex = 1 (buffer free), empty = N (all slots empty), full = 0 (no items yet) |
| 17 | a | Mutex is owned by the locking thread; a semaphore can be signalled by any thread |
| 18 | b | Spinlock = busy waiting; useful only for very short waits on multiprocessors |
| 19 | c | P (proberen, test) = wait/down; V (verhogen, increment) = signal/up |
| 20 | b | Peterson's algorithm (flag[2] + turn) handles exactly two processes |
| 21 | c | The condition is **no** preemption. The four: mutual exclusion, hold and wait, no preemption, circular wait |
| 22 | d | A process never holds some resources while waiting for others → hold and wait is broken |
| 23 | a | Total ordering of resource types makes a circular chain impossible |
| 24 | b | Banker's grants a request only if the system stays in a safe state = avoidance |
| 25 | c | n(k − 1) + 1 = 4 × 2 + 1 = 9. With 8, each could hold 2 and all wait forever |
| 26 | a | Need 6 ≥ n(3 − 1) + 1 → 2n ≤ 5 → n = 2. With 3 processes each could hold 2 drives (all 6) and deadlock |
| 27 | d | Available = 10 − (3 + 2 + 3) = 2. Need: P0 = 4, P1 = 2, P2 = 3. Only P1 fits (2 ≤ 2) → then available 4 → P0 or P2 → all finish. Safe, and every safe sequence starts with P1 |
| 28 | a | Single instance per type: cycle ⇔ deadlock. With multiple instances a cycle only means deadlock is possible |
| 29 | d | Unsafe means the OS can no longer guarantee avoidance; deadlock is possible, not certain |
| 30 | a | Ostrich algorithm = pretend the problem does not exist; cost of prevention outweighs rare deadlocks |

</details>
