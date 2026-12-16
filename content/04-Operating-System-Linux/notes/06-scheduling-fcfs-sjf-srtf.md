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

## In depth

### Predicting the next CPU burst (exponential averaging)

SJF/SRTF need the length of the **next** CPU burst, which the OS can't know. It predicts it from past bursts:

**τₙ₊₁ = α·tₙ + (1 − α)·τₙ**

- tₙ = actual length of the n-th (most recent) burst
- τₙ = what was predicted for that burst
- τₙ₊₁ = prediction for the next burst
- α (0 ≤ α ≤ 1) = how much weight recent history gets. Usually α = 1/2.

Special cases:
- **α = 0:** τₙ₊₁ = τₙ, so recent history counts for nothing and the prediction never changes.
- **α = 1:** τₙ₊₁ = tₙ, so only the most recent burst counts.

Example: α = 0.5, initial guess τ₀ = 10, actual bursts 6, 4, 6, 4, 13, 13, 13

| n | Actual burst tₙ | Prediction τₙ | Next prediction τₙ₊₁ = 0.5·tₙ + 0.5·τₙ |
|---|---|---|---|
| 0 | 6 | 10 | 8 |
| 1 | 4 | 8 | 6 |
| 2 | 6 | 6 | 6 |
| 3 | 4 | 6 | 5 |
| 4 | 13 | 5 | 9 |
| 5 | 13 | 9 | 11 |
| 6 | 13 | 11 | 12 |

The predictions 10, 8, 6, 6, 5, 9, 11, 12 follow the real bursts with a delay. Older bursts count less and less: expanded, τₙ₊₁ = α·tₙ + (1−α)·α·tₙ₋₁ + (1−α)²·α·tₙ₋₂ + … , so each older term is multiplied by another (1 − α).

### Other points about these three algorithms

- **SJF is optimal** for average waiting time: moving a short job before a long one reduces the short job's wait by more than it increases the long one's.
- SJF is often used for **long-term (job) scheduling** in batch systems, where the user gives a time limit. For short-term scheduling the burst must be predicted.
- **Non-preemptive SJF** is also called **shortest-next-CPU-burst** scheduling; **SRTF** is also called **shortest-remaining-time-next (SRTN)** or preemptive SJF.
- **FCFS** is implemented with a **FIFO queue**; it's bad for **time-sharing** systems because one process can keep the CPU for a long time.
- If the CPU is idle at some point (it is free but no process has arrived yet), the Gantt chart shows an **idle** gap. Include it in completion times; it isn't waiting time for anyone.
- With a **context-switch time** given, add it between processes in the Gantt chart. CPU efficiency = useful time / (useful time + switch time).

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
- [ ] α = 0.5, τ = 10, actual burst 6. What is the next prediction? (8)
- [ ] What happens to the prediction when α = 0? When α = 1?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 1–3, 5, 6, 8, 12
- [ ] Written: [written-01](../written-01.md) Q4 (FCFS, SJF, SRTF)
- [ ] MCQ: [set 5](../mcq-05.md) question 9

---

[← Thread](05-thread.md) · [Index](../README.md) · [CPU Scheduling 2: Round Robin, Priority, Multilevel Queues →](07-scheduling-rr-priority.md)
