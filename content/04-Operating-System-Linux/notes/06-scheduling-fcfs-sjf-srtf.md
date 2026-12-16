# 06. CPU Scheduling 1: FCFS, SJF, SRTF

## Understand first

One chef, many orders. Who gets served first? Each scheduling algorithm is just a different answer to this question.

**3 formulas, nothing else needed:**
- TAT (turnaround time) = Completion − Arrival *(from the moment the customer walks in until the food arrives)*
- WT (waiting time) = TAT − Burst *(how much of that time was spent just sitting)*
- Response time = first time on CPU − Arrival

Burst time = how much CPU time the process needs.

One example for every algorithm:

| Process | Arrival | Burst |
|---|---|---|
| A | 0 | 5 |
| B | 1 | 2 |
| C | 2 | 1 |

### FCFS (First Come, First Served): whoever comes first runs first

```
| A     | B   | C |
0       5     7   8
```
WT: A = 0, B = 7−1−2 = 4, C = 8−2−1 = 5 → avg **3**

C needs only 1 unit of work but waits 5. Like small cars stuck behind a slow truck, hence the name **convoy effect**.

### SJF (Shortest Job First): shortest job first, but no interrupting

At t = 0 only A has arrived, so A runs. At t = 5, both B (2) and C (1) are waiting, so the shorter one, C, goes first.
```
| A     | C | B   |
0       5   6     8
```
WT: A 0, B 5, C 3 → avg **2.67**

> Common mistake: running C first at t = 0. C **has not arrived yet** then. Each time, ask: *who has arrived by now?*

### SRTF (Shortest Remaining Time First): SJF with interrupting (preemptive)

Whenever a new process arrives, compare: **who has the least work remaining?**
- t = 0: only A → A
- t = 1: A has 4 left, B has 2 → B
- t = 2: B has 1 left, C has 1 → tie, B arrived first → B
- t = 3: A has 4 left, C has 1 → C
- t = 4: only A
```
| A | B   | C | A       |
0   1     3   4         8
```
WT: A = 8−0−5 = 3, B = 0, C = 4−2−1 = 1 → avg **1.33**. The lowest of all.

## Revision sheet

**Formulas** (CT = completion, AT = arrival, BT = burst)

- Turnaround time **TAT = CT − AT**
- Waiting time **WT = TAT − BT**
- Response time = first time on CPU − AT
- Throughput = processes completed / time

**Worked example** — P1 (AT 0, BT 8), P2 (1, 4), P3 (2, 9), P4 (3, 5):

| Algorithm | Schedule | WT of P1..P4 | Avg WT |
|---|---|---|---|
| FCFS | P1 0–8, P2 8–12, P3 12–21, P4 21–26 | 0, 7, 10, 18 | 8.75 |
| SJF (non-preemptive) | P1 0–8, P2 8–12, P4 12–17, P3 17–26 | 0, 7, 15, 9 | 7.75 |
| SRTF | P1 0–1, P2 1–5, P4 5–10, P1 10–17, P3 17–26 | 9, 0, 15, 2 | 6.5 |

## Self-check (without looking)

- [ ] What are the formulas for TAT and WT?
- [ ] What is the convoy effect?
- [ ] Draw the SRTF Gantt chart for A, B, C above without looking.

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 1–3, 5, 6, 8, 12
- [ ] Written: [written-01](../written-01.md) Q4 (FCFS, SJF, SRTF)

---

[← Thread](05-thread.md) · [Index](../README.md) · [CPU Scheduling 2: Round Robin, Priority, Multilevel Queues →](07-scheduling-rr-priority.md)
