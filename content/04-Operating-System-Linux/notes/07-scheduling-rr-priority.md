# 07. CPU Scheduling 2: Round Robin, Priority, Multilevel Queues

## Understand first

### Round Robin (q = 2): everyone gets a small turn

Each process runs for at most one **time quantum** (q), then goes to the back of the ready queue.

Same example as note 06: A (arrival 0, burst 5), B (1, 2), C (2, 1).

Write the queue down step by step; don't try to keep it in your head.

| Time | Running | Queue after this |
|---|---|---|
| 0–2 | A (3 left) | B, C, A |
| 2–4 | B (done) | C, A |
| 4–5 | C (done) | A |
| 5–8 | A (done) | — |

WT: A 3, B 1, C 2 → avg **2**

> **Rule:** if a new process arrives at the same moment an old one's quantum ends, the **new one enters the queue first** (the usual convention). That is why at t = 2, C goes before A.

- q very large → RR becomes FCFS. q very small → the CPU spends most of its time on context switches.

### Priority scheduling: VIPs first

Each process gets a **priority number**, and the CPU always goes to the ready process with the **highest priority**.

- **Exam convention:** a **lower number means higher priority** (priority 1 beats priority 3), unless the question says otherwise. Read the question carefully: some books (and Windows) use the opposite.
- **Tie** (same priority): use FCFS order, so the one that arrived first runs first. Some systems run equal-priority processes in Round Robin instead.
- **SJF is a special case of priority scheduling**: the priority is the (predicted) burst time, so the shorter the burst, the higher the priority.

#### Preemptive vs non-preemptive priority

The only question is: *when a higher-priority process arrives, does it interrupt the one that's running?*

- **Non-preemptive:** no. The new process joins the ready queue and waits until the running one finishes or blocks; then the highest-priority ready process is picked.
- **Preemptive:** yes. The running process is pushed back to the ready queue and the new one takes the CPU immediately.

Example (lower number = higher priority):

| Process | Arrival | Burst | Priority |
|---|---|---|---|
| P1 | 0 | 4 | 3 |
| P2 | 1 | 3 | 1 |
| P3 | 2 | 2 | 4 |
| P4 | 3 | 1 | 2 |

**Non-preemptive.** At t = 0 only P1 is here, so it runs to the end (0–4). At t = 4, P2 (1), P3 (4) and P4 (2) are all waiting → P2, then P4, then P3.

```
| P1      | P2     | P4 | P3   |
0         4        7    8      10
```

| Process | CT | TAT = CT − AT | WT = TAT − BT |
|---|---|---|---|
| P1 | 4 | 4 | 0 |
| P2 | 7 | 6 | 3 |
| P3 | 10 | 8 | 6 |
| P4 | 8 | 5 | 4 |

Average WT = 13 / 4 = **3.25**

**Preemptive.** Re-check at every arrival and every completion:
- t = 0: only P1 → P1
- t = 1: P2 (1) beats P1 (3) → **P1 is preempted**, P2 runs
- t = 2: P3 (4) arrives, P2 (1) is still higher → P2 continues
- t = 3: P4 (2) arrives, P2 (1) is still higher → P2 continues
- t = 4: P2 done. Ready: P1 (3), P3 (4), P4 (2) → P4
- t = 5: P4 done. P1 (3) beats P3 (4) → P1 runs its remaining 3
- t = 8: P1 done → P3

```
| P1 | P2       | P4 | P1       | P3   |
0    1          4    5          8      10
```

| Process | CT | TAT | WT | Response |
|---|---|---|---|---|
| P1 | 8 | 8 | 4 | 0 |
| P2 | 4 | 3 | 0 | 0 |
| P3 | 10 | 8 | 6 | 6 |
| P4 | 5 | 2 | 1 | 1 |

Average WT = 11 / 4 = **2.75**. The high-priority processes (P2, P4) wait less; P3, the lowest priority, waits longest in both versions.

#### Starvation and aging

If VIP customers keep arriving, an ordinary customer may **never** get served. In the OS, a low-priority process can wait forever because higher-priority processes keep arriving. This is **starvation**, also called **indefinite blocking**.

(There's a well-known story that when MIT shut down its IBM 7094 in 1973, they found a low-priority job that had been waiting since 1967.)

**Solution: aging.** The longer a process waits, the more its priority is raised. Example: priorities run from 127 (lowest) to 0 (highest), and every second a waiting process's priority improves by 1. Even a priority-127 process becomes the highest priority in a little over 2 minutes, so it must eventually run.

Starvation is **not** deadlock: in starvation the system keeps working and only one process is left out; in deadlock a group of processes are all stuck waiting on each other (see [note 09](09-deadlock.md)).

#### How priorities are set

**Internal vs external priority**

| Internal | External |
|---|---|
| Set by the **OS** from measurable things | Set from **outside** the OS, by the user or admin |
| Time limits, memory needed, number of open files, ratio of I/O burst to CPU burst | Importance of the job, money paid for computer time, department, policy |

**Static vs dynamic priority**

| Static | Dynamic |
|---|---|
| Fixed when the process is created, never changes | Changes while the process runs |
| Simple, but low-priority processes can starve | Aging, MLFQ, Linux and Windows schedulers all adjust priority on the fly |

#### Priority inversion

The chef is cooking for a VIP but needs the only big pot, and an ordinary customer's dish is using it. Before the ordinary dish finishes and frees the pot, a medium customer arrives and the chef cooks for them instead. Now the VIP is effectively waiting behind a **medium** customer. That's priority inversion.

In OS terms, with three processes H (high), M (medium), L (low):
1. L locks a shared resource (a mutex or semaphore).
2. H becomes ready, preempts L, tries to lock the same resource, and **blocks** because L holds it.
3. M becomes ready. M has higher priority than L, so M runs, and L can't finish to release the lock.
4. H, the highest priority process, is now waiting on M, which doesn't even use the resource.

**Solutions**
- **Priority inheritance:** while L holds a resource that H needs, L temporarily **inherits H's priority**. M can no longer preempt L, so L finishes quickly, releases the lock and drops back to its own priority, and H runs.
- **Priority ceiling protocol:** each resource has a "ceiling" equal to the highest priority of any process that might use it. A process that locks the resource immediately runs at that ceiling priority.

**Real example:** the Mars Pathfinder lander (1997) kept resetting itself on Mars. A low-priority task held a shared lock, a high-priority task waited for it, and medium-priority tasks kept running. A watchdog timer noticed the high-priority task wasn't finishing and rebooted the system. Engineers fixed it from Earth by turning on priority inheritance in its real-time OS (VxWorks).

### Multilevel queue (MLQ): separate lines for different customers

The restaurant has separate lines: one for staff meals, one for dine-in, one for takeaway. Each line has its own rule, and there's also a rule for which line gets served first.

- The ready queue is split into **several queues**, by process type. A typical order (highest priority first): **system** processes → **interactive** processes → **interactive editing** → **batch** → **student** processes.
- Each process is **permanently assigned** to one queue (based on memory size, priority or type). It **never moves** to another queue.
- **Each queue has its own algorithm**, for example RR for foreground (interactive) and FCFS for background (batch).
- **Scheduling between the queues** is one of two kinds:
  - **Fixed priority (preemptive):** a lower queue runs only when every higher queue is empty. If a system process arrives while a batch process is running, the batch process is preempted. → **lower queues can starve**.
  - **Time slicing:** each queue gets a share of CPU time, for example 80% to the foreground queue (RR) and 20% to the background queue (FCFS).

**Pros:** low scheduling overhead, and different kinds of work get suitable treatment. **Cons:** inflexible (a process can't change queue) and starvation of lower queues.

### Multilevel feedback queue (MLFQ): lines where you can move

Same idea as MLQ, but a process **can move between queues** depending on how it behaves. It's the most general (and most complex) CPU scheduling algorithm.

Typical setup with three queues:

| Queue | Algorithm | Priority |
|---|---|---|
| Q0 | RR, q = 8 ms | Highest |
| Q1 | RR, q = 16 ms | Middle |
| Q2 | FCFS | Lowest |

Rules:
1. A new process enters **Q0**.
2. If it uses its **whole quantum** without finishing, it is **demoted** to the next lower queue (it looks CPU-bound).
3. If it gives up the CPU **before** its quantum ends (for example to do I/O), it **stays** in its queue (it looks interactive / I/O-bound).
4. A lower queue runs only when all higher queues are empty, and a process arriving in a higher queue **preempts** one running in a lower queue.
5. **Aging:** a process that has waited too long in a lower queue is **promoted** to a higher queue, so starvation is prevented.

Walk-through: process X needs 30 ms of CPU, process Y needs 5 ms.
- Y enters Q0, finishes within its 8 ms quantum → done quickly. **Short jobs finish fast.**
- X enters Q0, runs 8 ms, isn't finished → demoted to Q1 (22 ms left).
- In Q1 it runs 16 ms, still not finished → demoted to Q2 (6 ms left).
- In Q2 (FCFS) it runs its last 6 ms whenever Q0 and Q1 are empty.

So MLFQ **favors short and I/O-bound processes** (good response time) and lets long CPU-bound processes sink to the bottom, without knowing burst times in advance. That's its big advantage over SJF.

**An MLFQ scheduler is defined by 5 parameters:**
1. Number of queues
2. Scheduling algorithm for each queue
3. When to **upgrade** (promote) a process
4. When to **demote** a process
5. Which queue a new process enters

| | MLQ | MLFQ |
|---|---|---|
| Can processes move between queues? | **No**, fixed queue | **Yes**, by behavior |
| Starvation | Possible (lower queues) | Prevented by aging (promotion) |
| Flexibility | Low | High |
| Complexity / overhead | Low | High (most complex) |

### HRRN (Highest Response Ratio Next): SJF that remembers how long you've waited

**Non-preemptive.** When the CPU becomes free, compute for every waiting process:

**Response ratio = (W + S) / S**, where W = time spent waiting so far, S = burst (service) time.

Pick the **highest** ratio.
- Short jobs get a high ratio quickly (small S), so short jobs are favored, like SJF.
- A long job's ratio keeps growing as it waits (W grows), so eventually it wins. **Aging is built in, so there's no starvation.**

Example: A (AT 0, BT 3), B (2, 6), C (4, 4), D (6, 5), E (8, 2)
- t = 0: only A → A runs 0–3.
- t = 3: only B has arrived → B runs 3–9.
- t = 9: C = (5 + 4)/4 = **2.25**, D = (3 + 5)/5 = 1.6, E = (1 + 2)/2 = 1.5 → C runs 9–13.
- t = 13: D = (7 + 5)/5 = 2.4, E = (5 + 2)/2 = **3.5** → E runs 13–15, then D runs 15–20.

```
| A   | B       | C     | E  | D     |
0     3         9       13   15      20
```

WT: A 0, B 1, C 5, D 9, E 5 → average 20 / 5 = **4**

### Scheduling criteria: how algorithms are judged

| Criterion | Want it | Meaning |
|---|---|---|
| CPU utilization | **Max** | Keep the CPU as busy as possible (40% light load to 90% heavy load in real systems) |
| Throughput | **Max** | Processes completed per unit time |
| Turnaround time | **Min** | Arrival to completion |
| Waiting time | **Min** | Time spent in the ready queue. This is the only one the scheduling algorithm directly affects |
| Response time | **Min** | Arrival to first time on CPU. Most important for interactive systems |

**Preemptive vs non-preemptive scheduling.** Scheduling decisions happen when a process:
1. switches from running to waiting (for I/O) → non-preemptive
2. terminates → non-preemptive
3. switches from running to ready (timer interrupt) → **preemptive**
4. switches from waiting to ready (I/O done) → **preemptive**

If scheduling happens only in cases 1 and 2, the scheduler is **non-preemptive (cooperative)**: a process keeps the CPU until it finishes or blocks. Modern OSes (Windows, Linux, macOS) are **preemptive**. Preemption needs care with shared data (race conditions, see [note 08](08-synchronization.md)).

### Multiprocessor scheduling (several chefs)

- **Asymmetric multiprocessing:** one master processor makes all scheduling decisions; the others only run user code. Simple, but the master can become a bottleneck.
- **Symmetric multiprocessing (SMP):** each processor schedules itself, from either one shared ready queue or its own private queue. This is what all modern OSes use.
- **Processor affinity:** try to keep a process on the **same CPU**, because its data is already in that CPU's cache. **Soft affinity** = the OS tries but doesn't promise; **hard affinity** = the process says which CPUs it may run on.
- **Load balancing:** keep the work spread evenly. **Push migration:** a task checks the load and pushes processes from busy CPUs to idle ones. **Pull migration:** an idle CPU pulls a waiting process from a busy one. Load balancing works **against** processor affinity.
- **Multicore / hardware threads (hyper-threading):** when one thread stalls waiting for memory (a **memory stall**), the core switches to another hardware thread.

### Real-time scheduling (deadlines matter)

- **Hard real-time:** missing a deadline is a failure (airbag, pacemaker). **Soft real-time:** a critical process gets priority, but no guarantee (video streaming).
- Real-time schedulers must be **preemptive and priority-based**.
- **Rate monotonic (RM):** **static** priorities; the **shorter the period, the higher the priority**. It's guaranteed to meet all deadlines if CPU utilization ≤ n(2^(1/n) − 1): 100% for 1 process, about **83% for 2**, and it approaches **69%** for many processes.
  - Example: P1 needs 20 ms every 50 ms, P2 needs 35 ms every 100 ms. U = 20/50 + 35/100 = 0.75 ≤ 0.83, so RM can schedule both. P1 has the shorter period, so it gets the higher priority.
- **Earliest deadline first (EDF):** **dynamic** priorities; whichever process's deadline is **closest** runs first. In theory it can use up to **100%** of the CPU.
- **Proportional share / lottery scheduling:** each process gets a number of shares or tickets, and gets that fraction of CPU time. In lottery scheduling the scheduler draws a random ticket and runs the process holding it.

### What real OSes use

- **Linux:** the **Completely Fair Scheduler (CFS)** from kernel 2.6.23 (2007) tracked each task's **virtual runtime (vruntime)** in a **red-black tree** and always ran the task with the smallest vruntime. Kernel 6.6 (2023) replaced it with **EEVDF** (Earliest Eligible Virtual Deadline First). Normal processes have a **nice value from −20 (highest priority) to +19 (lowest)**, default 0; change it with `nice` / `renice` ([note 19](19-linux-commands.md)). Real-time classes `SCHED_FIFO` and `SCHED_RR` use priorities 1–99 and always beat normal processes.
- **Windows:** preemptive priority scheduling with **32 priority levels (0–31)**, where a **higher number means higher priority**. 16–31 are real-time, 1–15 are variable (dynamic), and 0 is reserved for the memory-management (zero page) thread. A foreground window's process gets a priority boost.
- **Solaris / classic UNIX:** multilevel feedback queues with dynamic priorities.

### Which one when

| If the question mentions | Answer |
|---|---|
| Minimum average waiting time | SJF / SRTF |
| Convoy effect | FCFS |
| Time-sharing, fair | Round Robin |
| No starvation | FCFS, RR, HRRN, MLFQ with aging |
| Preemptive | SRTF, RR, preemptive priority, MLFQ |
| Starvation fix | Aging |
| High-priority task blocked by a low-priority one holding a lock | Priority inversion → priority inheritance |
| Processes can move between queues | MLFQ |
| Processes fixed in one queue | Multilevel queue |
| (W + S) / S | HRRN |
| Shorter period = higher priority | Rate monotonic |
| Closest deadline runs first | EDF |
| Keep a process on the same CPU (cache) | Processor affinity |

## Revision sheet

| Algorithm | Preemptive? | Notes |
|---|---|---|
| FCFS | **Non-preemptive** | Simple; **convoy effect** (short jobs stuck behind long one); no starvation |
| SJF | Non-preemptive | **Minimum average waiting time** (optimal); burst must be predicted (exponential averaging); starvation of long jobs |
| SRTF | Preemptive SJF | Optimal for preemptive; starvation |
| Priority | Either | Exam convention: **lower number = higher priority** unless stated. **Starvation → fixed by aging** (raise priority of long-waiting processes). SJF = priority with priority = burst |
| Round Robin | Preemptive | Time quantum q; good response time; no starvation. Large q → behaves like FCFS; tiny q → too many context switches |
| HRRN | Non-preemptive | Ratio = (W + S) / S, highest first; favors short jobs; **no starvation** |
| Multilevel queue | Preemptive between queues (fixed priority) or time slicing | Separate queues (system / interactive / batch), each with its own algorithm; processes **never move**; lower queues can starve |
| MLFQ | Preemptive | Processes **move** between queues: use full quantum → demoted; aging → promoted. Favors short / I/O-bound jobs. Most general and most complex; defined by 5 parameters |
| Rate monotonic | Preemptive, static priority | Real-time; shorter period = higher priority; safe if utilization ≤ n(2^(1/n) − 1) (≈ 83% for 2, → 69%) |
| EDF | Preemptive, dynamic priority | Real-time; earliest deadline first; up to 100% utilization |

Starvation possible: SJF, SRTF, priority, multilevel queue. Never: FCFS, RR, HRRN (MLFQ only if it has no aging).

**Priority inversion:** H waits for a lock held by L while M keeps preempting L. Fix: **priority inheritance** (L temporarily gets H's priority) or **priority ceiling**. Example: Mars Pathfinder, 1997.

**Priority types:** internal (set by the OS: memory, time limits, open files, I/O-to-CPU ratio) vs external (importance, payment, department); static (fixed) vs dynamic (changes, e.g. aging).

**Criteria:** maximize CPU utilization and throughput; minimize turnaround, waiting and response time. Non-preemptive scheduling happens only when a process blocks or terminates.

**Multiprocessor:** asymmetric (one master) vs SMP (each CPU schedules itself, used today); processor affinity (soft/hard); load balancing by push/pull migration, which works against affinity.

**Real OSes:** Linux CFS (vruntime, red-black tree; replaced by EEVDF in 6.6), nice −20 (highest) … +19 (lowest); Windows 32 levels 0–31, higher = higher priority, 16–31 real-time.

**RR example** (q = 4, all AT 0): P1 24, P2 3, P3 3 → P1 0–4, P2 4–7, P3 7–10, P1 10–30. WT = 6, 4, 7 → avg 5.67.

Tips: draw the Gantt chart; at every arrival/completion re-check the ready queue (preemptive); on ties use FCFS order; WT for preemptive = CT − AT − BT (don't add pieces by hand).

## Self-check (without looking)

- [ ] What happens if the time quantum is very large?
- [ ] What is the solution to starvation?
- [ ] Which two algorithms never cause starvation?
- [ ] Solve the priority example above both ways (preemptive and non-preemptive) without looking.
- [ ] What is priority inversion, and how does priority inheritance fix it?
- [ ] Internal vs external priority, static vs dynamic priority: one example each.
- [ ] MLQ vs MLFQ: what are the two key differences?
- [ ] When is a process demoted in MLFQ, and when is it promoted?
- [ ] Write the HRRN formula. Why does HRRN never starve a process?
- [ ] Rate monotonic vs EDF: which uses static priority?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 4, 7, 9–11
- [ ] Written: [written-01](../written-01.md) Q4 (RR), Q5
- [ ] MCQ: [set 5](../mcq-05.md) question 1–7

---

[← CPU Scheduling 1: FCFS, SJF, SRTF](06-scheduling-fcfs-sjf-srtf.md) · [Index](../README.md) · [Synchronization, Mutex, Semaphore →](08-synchronization.md)
