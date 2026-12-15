# 07. CPU Scheduling 2: Round Robin, Priority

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

### Priority and starvation

Each process has a priority; the highest-priority ready process runs. If VIP customers keep arriving, an ordinary customer may never get served = **starvation**. Solution: **aging**, the longer a process waits, the higher its priority becomes.

### Which one when

| If the question mentions | Answer |
|---|---|
| Minimum average waiting time | SJF / SRTF |
| Convoy effect | FCFS |
| Time-sharing, fair | Round Robin |
| No starvation | FCFS, RR |
| Preemptive | SRTF, RR |

## Revision sheet

| Algorithm | Preemptive? | Notes |
|---|---|---|
| FCFS | **Non-preemptive** | Simple; **convoy effect** (short jobs stuck behind long one); no starvation |
| SJF | Non-preemptive | **Minimum average waiting time** (optimal); burst must be predicted (exponential averaging); starvation of long jobs |
| SRTF | Preemptive SJF | Optimal for preemptive; starvation |
| Priority | Either | Exam convention: **lower number = higher priority** unless stated. **Starvation → fixed by aging** (raise priority of long-waiting processes) |
| Round Robin | Preemptive | Time quantum q; good response time; no starvation. Large q → behaves like FCFS; tiny q → too many context switches |
| Multilevel queue | — | Separate queues (system / interactive / batch); fixed priority between queues |
| MLFQ | Preemptive | Processes move between queues; aging built in |

Starvation possible: SJF, SRTF, priority, multilevel queue. Never: FCFS, RR.

**RR example** (q = 4, all AT 0): P1 24, P2 3, P3 3 → P1 0–4, P2 4–7, P3 7–10, P1 10–30. WT = 6, 4, 7 → avg 5.67.

Tips: draw the Gantt chart; at every arrival/completion re-check the ready queue (preemptive); on ties use FCFS order; WT for preemptive = CT − AT − BT (don't add pieces by hand).

## Self-check (without looking)

- [ ] What happens if the time quantum is very large?
- [ ] What is the solution to starvation?
- [ ] Which two algorithms never cause starvation?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 4, 7, 9–11
- [ ] Written: [written-01](../written-01.md) Q4 (RR), Q5

---

[← CPU Scheduling 1: FCFS, SJF, SRTF](06-scheduling-fcfs-sjf-srtf.md) · [Index](../README.md) · [Synchronization, Mutex, Semaphore →](08-synchronization.md)
