# 07. CPU Scheduling 2: Round Robin, Priority

## Age bujho

### Round Robin (q = 2): shobai ektu ektu

Note 06 er same example: A (arrival 0, burst 5), B (1, 2), C (2, 1).

Queue ta likhe likhe koro, mathay rakhte jeyo na.

| Time | Cholche | Er por queue |
|---|---|---|
| 0–2 | A (baki 3) | B, C, A |
| 2–4 | B (shesh) | C, A |
| 4–5 | C (shesh) | A |
| 5–8 | A (shesh) | — |

WT: A 3, B 1, C 2 → avg **2**

> **Rule:** ek-i shomoy e notun process ashle ar purono tar quantum shesh hole, **notun ta age** queue te dhoke (shadharon convention). t = 2 te tai C age, A pore.

- q khub boro → FCFS hoye jay. q khub chhoto → shudhu context switch.

### Priority ar starvation

VIP customer ashtei thakle shadharon customer konodin khabar pabe na = **starvation**. Solution **aging**: joto boshe thakbe, priority toto barbe.

### Kon ta kobe

| Question e thakle | Answer |
|---|---|
| Minimum average waiting time | SJF / SRTF |
| Convoy effect | FCFS |
| Time-sharing, fair | Round Robin |
| Starvation hoy na | FCFS, RR |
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

## Na dekhe bolo

- [ ] Quantum khub boro hole ki hoy?
- [ ] Starvation er solution ki?
- [ ] Kon duita algorithm e starvation hoy na?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 4, 7, 9–11
- [ ] Written: [written-01](../written-01.md) Q4 (RR), Q5

---

[← CPU Scheduling 1: FCFS, SJF, SRTF](06-scheduling-fcfs-sjf-srtf.md) · [Index](../README.md) · [Synchronization, Mutex, Semaphore →](08-synchronization.md)
