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

## In depth

### Data structures (n processes, m resource types)

| Structure | Size | Meaning |
|---|---|---|
| **Available** | vector of m | Free instances of each resource type |
| **Max** | n × m | Maximum demand of each process |
| **Allocation** | n × m | Currently allocated to each process |
| **Need** | n × m | **Need = Max − Allocation**: what each process may still request |

**Total resources = Available + sum of all Allocation rows.** Questions often give the total instead of Available; subtract the column sums of Allocation to get Available.

### Safety algorithm

1. Let **Work = Available**, and **Finish[i] = false** for every process.
2. Find a process i with **Finish[i] == false** and **Need[i] ≤ Work**. If none exists, go to step 4.
3. **Work = Work + Allocation[i]**, Finish[i] = true. Go back to step 2.
4. If Finish[i] is true for every process, the state is **safe**.

Takes about **m × n²** operations.

**How to "find i" in step 2 (exam convention):** scan P0, P1, … in order. When a process fits, finish it, add its Allocation to Work, and **keep scanning from the next process**, not from P0. At the end of the list, start a new pass from P0. Stop when a whole pass finishes nobody. A different scan order can give a different (also correct) safe sequence.

Runnable C++ version that prints every check: [code/bankers.cpp](../code/bankers.cpp).

### Resource-request algorithm (when process Pi requests Request[i])

1. If Request[i] ≤ Need[i], go on; otherwise **error** (it asked for more than its declared maximum).
2. If Request[i] ≤ Available, go on; otherwise Pi must **wait** (the resources aren't free).
3. **Pretend** to allocate:
   - Available = Available − Request[i]
   - Allocation[i] = Allocation[i] + Request[i]
   - Need[i] = Need[i] − Request[i]
4. Run the safety algorithm. **Safe → grant.** **Unsafe → Pi waits** and the old state is restored.

### Full worked example

5 processes, resource types A, B, C with 10, 5, 7 instances in total.

| | Allocation (A B C) | Max (A B C) | Need (A B C) |
|---|---|---|---|
| P0 | 0 1 0 | 7 5 3 | 7 4 3 |
| P1 | 2 0 0 | 3 2 2 | 1 2 2 |
| P2 | 3 0 2 | 9 0 2 | 6 0 0 |
| P3 | 2 1 1 | 2 2 2 | 0 1 1 |
| P4 | 0 0 2 | 4 3 3 | 4 3 1 |

Allocation column sums = (7, 2, 5), so **Available = (10, 5, 7) − (7, 2, 5) = (3, 3, 2)**.

**Is it safe?** Work = (3, 3, 2)

Pass 1 (P0 → P4):
- P0: Need (7,4,3) ≤ (3,3,2)? No
- P1: (1,2,2) ≤ (3,3,2)? **Yes** → Work = (3,3,2) + (2,0,0) = (5,3,2)
- P2: (6,0,0) ≤ (5,3,2)? No (A: 6 > 5)
- P3: (0,1,1) ≤ (5,3,2)? **Yes** → (5,3,2) + (2,1,1) = (7,4,3)
- P4: (4,3,1) ≤ (7,4,3)? **Yes** → (7,4,3) + (0,0,2) = (7,4,5)

Pass 2 (only P0 and P2 are left):
- P0: (7,4,3) ≤ (7,4,5)? **Yes** → (7,4,5) + (0,1,0) = (7,5,5)
- P2: (6,0,0) ≤ (7,5,5)? **Yes** → (7,5,5) + (3,0,2) = **(10,5,7)** = total ✓

Safe sequence: **<P1, P3, P4, P0, P2>**. (Other safe sequences exist too, such as <P1, P3, P4, P2, P0>. Any valid one is correct.)

**Request 1: P1 requests (1, 0, 2)**
1. (1,0,2) ≤ Need P1 (1,2,2) ✓
2. (1,0,2) ≤ Available (3,3,2) ✓
3. Pretend: Available = (2,3,0), Allocation P1 = (3,0,2), Need P1 = (0,2,0)
4. Safety, Work = (2,3,0). Pass 1: P0 no; P1 (0,2,0) ≤ (2,3,0) yes → (5,3,2); P2 no; P3 → (7,4,3); P4 → (7,4,5). Pass 2: P0 → (7,5,5); P2 → (10,5,7). **Safe → granted.**

**Request 2 (after request 1): P4 requests (3, 3, 0)**
(3,3,0) ≤ Need P4 (4,3,1) ✓, but (3,3,0) ≤ Available (2,3,0)? **No** (A: 3 > 2) → **P4 must wait**.

**Request 3 (after request 1): P0 requests (0, 2, 0)**
(0,2,0) ≤ Need P0 (7,4,3) ✓ and ≤ Available (2,3,0) ✓. Pretend: Available = (2,1,0).
Safety: P1 needs (0,2,0): B 2 > 1 ✗. P2 (6,0,0) ✗. P3 (0,1,1): C 1 > 0 ✗. P4 (4,3,1) ✗. P0 (7,2,3) ✗. **No process can finish → unsafe → denied** (P0 waits), even though the resources are free.

### Detection algorithm (multiple instances)

Same shape as the safety algorithm, with two changes:
- It uses **Request** (what each process is asking for **right now**) instead of Need. No Max is needed.
- Initially, Finish[i] = **true** for a process whose Allocation is all zero (it holds nothing, so it can't be part of a deadlock).

At the end, **every process with Finish[i] = false is deadlocked.**

### Limitations of Banker's algorithm

- Every process must state its **maximum** need in advance, which is rarely known.
- The number of processes and resources is assumed **fixed**.
- Processes must eventually **return** everything they hold.
- It runs on every request, which costs time (m × n²).
- That's why general-purpose OSes don't use it.

## Revision sheet

**Banker's**: Need = Max − Allocation. Safe if some order exists where each process's Need ≤ Available (then Available += its Allocation).
**Safe state → no deadlock. Unsafe → deadlock *possible*, not certain.**

Request steps: Request ≤ Need (else error) → Request ≤ Available (else wait) → pretend to allocate → safe? grant : wait and restore.
Available = Total − column sums of Allocation. Safety algorithm ≈ m × n² operations.
Detection algorithm: uses Request (not Need); processes holding nothing start as finished; unfinished at the end = deadlocked.

## Self-check (without looking)

- [ ] What is the formula for Need?
- [ ] When a process finishes, what is added to Available?
- [ ] Does unsafe mean deadlock?
- [ ] Write the 4 steps of the safety algorithm and the 4 steps of the resource-request algorithm.
- [ ] Total = (10, 5, 7), Allocation column sums = (7, 2, 5). What is Available?
- [ ] How does the detection algorithm differ from the safety algorithm?
- [ ] Why don't Linux and Windows use Banker's algorithm?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 24, 27, 29
- [ ] Written: [written-01](../written-01.md) Q8
- [ ] MCQ: [set 5](../mcq-05.md) question 15–17

---

[← Deadlock](09-deadlock.md) · [Index](../README.md) · [Memory Allocation and Fragmentation →](11-memory-fragmentation.md)
