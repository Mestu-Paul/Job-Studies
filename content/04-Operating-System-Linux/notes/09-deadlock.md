# 09. Deadlock

## Understand first

A **deadlock** is when a set of processes are all waiting for each other, so none of them can ever continue.

Picture a narrow road with two cars facing each other from opposite ends. Neither will back up, so neither can move.

All **4 conditions** must hold **at the same time** (Coffman conditions):
1. **Mutual exclusion:** the road can be used by only one car at a time.
2. **Hold and wait:** each car holds its part of the road while asking for more.
3. **No preemption:** no one can force a car off the road.
4. **Circular wait:** A waits for B, and B waits for A.

Break **any one** of them and deadlock cannot happen. That is **prevention**.

> Trap: the condition is called "**No** preemption". If an option says just "Preemption", that is **not** a deadlock condition.

| Strategy | In car terms |
|---|---|
| Prevention | Make the road one-way (remove a condition) |
| Avoidance | A traffic police officer calculates in advance before letting a car in (Banker's algorithm) |
| Detection + recovery | When a jam happens, use a crane to remove one car |
| Ignore (ostrich algorithm) | Deadlocks are rare, so do nothing. Linux, Windows |

## Revision sheet

**Coffman conditions — all four must hold at once**: Mutual exclusion · Hold and wait · **No preemption** · Circular wait.

| Strategy | How |
|---|---|
| Prevention | Break one condition (table below) |
| Avoidance | **Banker's algorithm** — grant only if state stays **safe** (needs max claims in advance). Single-instance: resource-allocation graph with claim edges |
| Detection & recovery | Wait-for graph (single instance) / detection algorithm; recover by killing processes or preempting resources (rollback) |
| Ignore | **Ostrich algorithm** — used by most general-purpose OSes (Linux, Windows) |

| Condition broken | Prevention rule |
|---|---|
| Mutual exclusion | Make resources sharable (usually impossible, e.g. printer) |
| **Hold and wait** | **Request all resources at once before starting**, or release everything before requesting more |
| No preemption | Take resources away from a waiting process |
| Circular wait | **Total ordering**: number resource types, request only in increasing order |

**Resource-allocation graph**: cycle + single instance per type → deadlock **certain**; cycle + multiple instances → deadlock **possible**. No cycle → no deadlock.

**Minimum resources formula**: n processes each need at most k units → deadlock-free if total R ≥ **n(k − 1) + 1**.
Max processes for R units: n ≤ (R − 1)/(k − 1). Example: 3 processes × 4 units → 3·3 + 1 = 10.

Deadlock vs starvation: deadlock = circular wait, nobody proceeds; starvation = one process waits indefinitely while others proceed. Livelock = processes keep changing state but make no progress.

## Self-check (without looking)

- [ ] Name the 4 deadlock conditions.
- [ ] Requesting all resources at the start breaks which condition?
- [ ] What is the difference between deadlock and starvation?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 21–23, 25, 26, 28, 30
- [ ] Written: [written-01](../written-01.md) Q7

---

[← Synchronization, Mutex, Semaphore](08-synchronization.md) · [Index](../README.md) · [Banker's Algorithm →](10-bankers-algorithm.md)
