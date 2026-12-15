# 10. Banker's Algorithm

## Understand first

### Banker's algorithm as a story

Banker's algorithm is a **deadlock avoidance** algorithm: before giving resources, the OS checks that the system will stay in a **safe state**.

A bank has limited cash. Each customer declares in advance the **maximum** loan they may need. The bank checks: with the cash it has now, can it give **at least one** customer everything they still need? If yes, that customer finishes and **returns everything**, the bank's cash grows, and it checks the next customer.

Small example, Available = (1, 1):

| | Allocation | Max | Need = Max − Alloc |
|---|---|---|---|
| P0 | 1 0 | 3 2 | 2 2 |
| P1 | 1 1 | 2 1 | 1 0 |
| P2 | 2 1 | 4 3 | 2 2 |

1. P0 needs (2,2) > (1,1), no. P1 needs (1,0) ≤ (1,1), **yes**. When P1 finishes it returns its **Allocation**: (1,1) + (1,1) = **(2,2)**
2. P0 (2,2) ≤ (2,2), yes → (2,2) + (1,0) = **(3,2)**
3. P2 (2,2) ≤ (3,2), yes → (3,2) + (2,1) = **(5,3)**

Safe sequence: **P1, P0, P2**. The state is safe.

> Common mistake: adding the **Need** when a process finishes. You add its **Allocation**.
> Check: at the end, Available must equal the total resources. If not, there is a mistake somewhere.

**When a request arrives, 3 steps:** Request ≤ Need? → Request ≤ Available? → pretend to grant it, then check again whether the state is safe.

**Unsafe does not mean deadlock.** It means the bank can no longer guarantee that everyone will finish.

## Revision sheet

**Banker's**: Need = Max − Allocation. Safe if some order exists where each process's Need ≤ Available (then Available += its Allocation).
**Safe state → no deadlock. Unsafe → deadlock *possible*, not certain.**

## Self-check (without looking)

- [ ] What is the formula for Need?
- [ ] When a process finishes, what is added to Available?
- [ ] Does unsafe mean deadlock?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 24, 27, 29
- [ ] Written: [written-01](../written-01.md) Q8

---

[← Deadlock](09-deadlock.md) · [Index](../README.md) · [Memory Allocation and Fragmentation →](11-memory-fragmentation.md)
