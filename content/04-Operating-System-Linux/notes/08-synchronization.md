# 08. Synchronization, Mutex, Semaphore

## Understand first

A bank account has 1000 Tk. You withdraw 500 from two ATMs at the same moment:
1. ATM-1 reads the balance: 1000
2. ATM-2 reads the balance: 1000
3. ATM-1 writes: 500
4. ATM-2 writes: 500

1000 Tk came out, but the account still shows 500. This is a **race condition**: the result depends on which process runs when. The part of the code that touches shared data is the **critical section**.

**3 requirements of a correct solution**, explained with a queue for one toilet:
- **Mutual exclusion:** only one person inside at a time.
- **Progress:** if it is empty, someone who wants to go in can go in; a person sleeping outside cannot block it.
- **Bounded waiting:** others cannot keep going ahead of you forever.

### Mutex vs semaphore

- **Mutex** = the toilet's **single key**. Whoever took it must return it (ownership).
- **Semaphore** = a parking lot's **free-slots board**. 5 slots: a car enters → 4 (wait/P), a car leaves → 5 (signal/V). At 0, the next car waits.

Calculation: S = 7, 10 P operations, 4 V operations → 7 − 10 + 4 = **1**.

### Producer–consumer

The chef (producer) puts plates on the counter; the waiter (consumer) takes them. The counter holds N plates.
- `empty` = number of free spaces (starts at N). The chef waits when there is **no space**.
- `full` = number of ready plates (starts at 0). The waiter waits when there is **no plate**.
- `mutex` = only one person at the counter at a time (starts at 1).

```
Chef:   wait(empty); wait(mutex); put plate;  signal(mutex); signal(full);
Waiter: wait(full);  wait(mutex); take plate; signal(mutex); signal(empty);
```

**Why not take the mutex first?** Suppose the counter is full. The chef takes the mutex first, then waits for `empty`. The waiter wants to take a plate, but the chef holds the mutex. Both are stuck = deadlock.
Remember: **count first, lock second**.

### Dining philosophers

5 philosophers at a round table, 5 forks, each needs 2 forks to eat. If all pick up their **left fork** at the same time, all wait for the right one → deadlock.
Fix: one philosopher picks up forks in the **opposite order**, or allow at most 4 at the table at a time.

## Revision sheet

| Term | Remember |
|---|---|
| Race condition | Outcome depends on order of concurrent access to shared data |
| Critical section (CS) | Code that touches shared data |
| CS requirements | **Mutual exclusion** (one at a time) · **Progress** (if CS free, a waiting process must be able to enter; decision not postponed forever) · **Bounded waiting** (limit on how many times others enter before you). **No assumption about relative speed or number of CPUs** |
| Peterson's solution | Software solution for **2 processes** (flag[] + turn); satisfies all three |
| Hardware support | Test-and-Set, Compare-and-Swap (atomic) |
| Semaphore | Integer S with atomic **wait()/P()/down** (S−−, block if not available) and **signal()/V()/up** (S++, wake one). Dijkstra |
| Counting vs binary | Counting: any value (pool of N resources). Binary: 0/1 |
| Mutex | Lock with **ownership** — only the thread that locked it unlocks it |
| Spinlock | Waiting thread **busy-waits** (loops); fine for short waits on multiprocessors |
| Monitor | High-level construct; only one process active inside; condition variables wait/signal |
| Semaphore arithmetic | Final value = initial − (#P) + (#V) |

**Producer–consumer (bounded buffer of N)**: `mutex = 1, empty = N, full = 0`

```
Producer:  wait(empty); wait(mutex); add item;    signal(mutex); signal(full);
Consumer:  wait(full);  wait(mutex); remove item; signal(mutex); signal(empty);
```

Trap: swapping the order to `wait(mutex)` before `wait(empty)` can deadlock.

Other classics: readers–writers (writer starvation), dining philosophers (all pick left fork → deadlock; fix: allow ≤ 4 at table, asymmetric pick-up).

## Self-check (without looking)

- [ ] What are the 3 requirements of a critical-section solution?
- [ ] S = 5, 8 P operations, 4 V operations. What is the final value? (answer: 1)
- [ ] Why does the producer wait on `empty` before `mutex`?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 13–20
- [ ] Written: [written-01](../written-01.md) Q6, Q9

---

[← CPU Scheduling 2: Round Robin, Priority, Multilevel Queues](07-scheduling-rr-priority.md) · [Index](../README.md) · [Deadlock →](09-deadlock.md)
