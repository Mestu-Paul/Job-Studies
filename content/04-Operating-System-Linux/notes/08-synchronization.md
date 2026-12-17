# 08. Synchronization, Mutex, Semaphore

Read in order; each part uses the ones before it. Parts 1–4 are the base.

## 1. Race condition and critical section

An account has 1000 Tk. Two ATMs withdraw 500 each at the same time, so the balance should become 0:

| Time | ATM-1 | ATM-2 | Balance |
|---|---|---|---|
| 1 | reads 1000 | | 1000 |
| 2 | | reads 1000 | 1000 |
| 3 | writes 500 | | 500 |
| 4 | | writes 500 | **500** (wrong) |

- **Race condition:** the result depends on the order in which processes run.
- **Critical section:** the code that uses shared data (here: read, subtract, write).
- **Fix:** entry section (ask to enter) → critical section → exit section (say you left) → remainder section (other code).

**3 requirements of a correct solution:**
1. **Mutual exclusion:** only one process is inside at a time.
2. **Progress:** if nobody is inside, a process that wants to enter can. Processes that don't want to enter cannot block it.
3. **Bounded waiting:** others can enter before you only a limited number of times.

No assumption is made about process speed or the number of CPUs.

## 2. Mutex

A **mutex** is a lock: locked or unlocked. **Ownership:** only the thread that locked it may unlock it.

```
lock(m);      // already locked? wait here
   critical section
unlock(m);
```

**Two ways to wait:**
- **Spinlock (busy waiting):** check again and again in a loop. Wastes CPU but needs no context switch, so it suits very short waits on multiprocessors.
- **Blocking:** sleep until the OS wakes you. Better for longer waits.

**Hardware support.** Checking and setting a lock must be **atomic** (one step that cannot be interrupted), or two threads could both see "unlocked".

| Tool | What it does |
|---|---|
| **test_and_set** | Sets the lock to true and returns the **old** value. Old value false = you got the lock. Gives mutual exclusion, **not bounded waiting** |
| **compare_and_swap (CAS)** | Changes a variable only if it has the expected value; returns the old value. Used for atomic variables, lock-free structures |
| **Memory barrier (fence)** | Stops the CPU from reordering memory operations across it |
| **Disabling interrupts** | Prevents preemption. Only for a **single CPU** (slow on many); unsafe for user programs |

```
while (test_and_set(&lock)) ;    // loop until it returns false
   critical section
lock = false;
```

## 3. Semaphore

A **semaphore** S (Dijkstra) is a shared integer: **how many units are free**. It has two atomic operations:

| Operation | Other names | What it does |
|---|---|---|
| `wait(S)`: take one | **P** (*proberen*, test), **down** | If S > 0: S − 1 and continue. If S = 0: **block** |
| `signal(S)`: give back one | **V** (*verhogen*, increase), **up** | S + 1, and wake one sleeping process. Never blocks |

**Example: 2 printers, so S = 2**

| Event | S before | S after | Result |
|---|---|---|---|
| P1: wait(S) | 2 | 1 | Gets a printer |
| P2: wait(S) | 1 | 0 | Gets the last printer |
| P3: wait(S) | 0 | 0 | **Blocks** |
| P1: signal(S) | 0 | 0 | S becomes 1, P3 wakes and takes it |

- **Counting semaphore:** any value. **Binary semaphore:** only 0 or 1.
- **Forcing an order:** start with S = 0. P1 does `A; signal(S);` and P2 does `wait(S); B;`, so B always runs after A.

| | Mutex | Semaphore |
|---|---|---|
| How many can enter | 1 | Up to the starting value of S |
| Who releases | Only the owner (this also separates it from a **binary** semaphore) | Any process |
| Used for | Critical section | Counting resources, forcing an order |

## 4. Negative values and the formula

In the **blocking implementation**, `wait` always subtracts first, so S can go below 0. Then **|S| = number of blocked processes**.

```
wait(S)   { S.value--; if (S.value < 0)  { add this process to S.list; block(); } }
signal(S) { S.value++; if (S.value <= 0) { remove a process P from S.list; wakeup(P); } }
```

`block()` moves the process to Waiting; `wakeup(P)` moves P to Ready. The kernel keeps wait and signal atomic by disabling interrupts or with a short spinlock.

From S = 1, three waits give 0, −1, −2 (two blocked). In the Part 3 version S would stay at 0, but the same two processes block.

**Formula:** final S = initial S − (number of P) + (number of V)
- S = 7, 10 P, 4 V → **1**
- S = 2, 5 P, 0 V → **−3**, so 3 processes are blocked

## 5. Producer–consumer (bounded buffer)

A producer adds items to a buffer of N slots; a consumer removes them.

| Semaphore | Starts at | Purpose |
|---|---|---|
| `empty` | N | Empty slots; the producer waits if the buffer is full |
| `full` | 0 | Filled slots; the consumer waits if the buffer is empty |
| `mutex` | 1 | One process in the buffer at a time |

```
Producer:              Consumer:
  wait(empty);           wait(full);
  wait(mutex);           wait(mutex);
  add item               remove item
  signal(mutex);         signal(mutex);
  signal(full);          signal(empty);
```

Each side **waits on one counter and signals the other**. When nobody is in the middle of an operation, empty + full = N.

**Trap:** `wait(mutex)` before `wait(empty)` can **deadlock**. If the buffer is full, the producer sleeps holding the mutex, and the consumer cannot get the mutex to free a slot. So wait on the counter first. The order of the signals doesn't matter, because signal never blocks.

## 6. Readers–writers

Many readers may read together, but a writer must be alone. **The first reader locks writers out; the last reader lets them in.**

`rw_mutex = 1` (held by a writer, or by the readers as a group), `mutex = 1` (protects read_count), `read_count = 0`

```
Writer:  wait(rw_mutex);  write;  signal(rw_mutex);

Reader:  wait(mutex);
         if (++read_count == 1) wait(rw_mutex);     // first reader
         signal(mutex);
         read;
         wait(mutex);
         if (--read_count == 0) signal(rw_mutex);   // last reader
         signal(mutex);
```

- **First problem** (this code): readers don't wait for a waiting writer → **writers can starve**.
- **Second problem:** once a writer waits, no new reader starts → **readers can starve**.
- Ready-made version: reader–writer locks (`pthread_rwlock_t`).

## 7. Dining philosophers

5 philosophers, 5 chopsticks (each a semaphore = 1), and each needs the chopstick on both sides to eat:

```
wait(chopstick[i]);  wait(chopstick[(i + 1) % 5]);  eat;  signal both;
```

If all take the left one at once, all wait for the right one: **deadlock**. Any one of these fixes it:
- At most **4** philosophers at the table.
- Take both chopsticks only if both are free.
- **Asymmetric:** odd philosophers take left first, even ones right first.

Even without deadlock, one philosopher can still **starve**. Other classics: sleeping barber, cigarette smokers.

## 8. What can go wrong

**Liveness** means the system keeps making progress. It fails through:

| Failure | Meaning |
|---|---|
| **Deadlock** | Processes wait for each other forever. Example: P0 does wait(S), wait(Q) while P1 does wait(Q), wait(S). Fix: same order in both |
| **Starvation** | One process waits forever while others continue (e.g. a LIFO waiting list) |
| **Livelock** | Processes stay busy reacting to each other, with no progress |
| **Priority inversion** | A high-priority process waits for a lock held by a low-priority one ([note 07](07-scheduling-rr-priority.md)) |

**Coding mistakes:** wait and signal swapped → several enter together. wait twice → blocks itself. signal forgotten → others wait forever.

## 9. Monitor

A **monitor** packs shared data with its procedures, and **only one process can be active inside**. The compiler adds the locking, so it can't be forgotten. Examples: Java (`synchronized`, `wait()`, `notify()`), C#, Concurrent Pascal.

A **condition variable** x lets a process wait inside:
- `x.wait()`: sleep and let another process in.
- `x.signal()`: wake **one** sleeper. If there is none, **the signal is lost** (a semaphore's signal would still add 1).

After a signal, who runs? **Signal-and-wait (Hoare):** the woken process. **Signal-and-continue (Mesa, Java):** the signaller.

## 10. Software-only solutions

**Peterson's solution** (exactly **2** processes, i and j) meets all 3 requirements:

```
flag[i] = true;                   // I want to enter
turn = j;                         // you may go first
while (flag[j] && turn == j) ;    // wait if you want in and it is your turn
   critical section
flag[i] = false;                  // I left
```

If both want in, the one that writes `turn` **last** waits. It can fail on modern CPUs that reorder instructions, unless memory barriers are used.

- **Dekker:** first correct solution for 2 processes.
- **Lamport's bakery:** for **n** processes. Take a number, smallest goes first, ties go by process ID.

## Revision sheet

| Topic | Remember |
|---|---|
| 3 requirements | Mutual exclusion, progress, bounded waiting |
| P / V | P = wait = down = −1. V = signal = up = +1 |
| Semaphore value | Final = initial − P + V. Negative: \|S\| processes blocked |
| Mutex vs semaphore | Mutex has ownership |
| test_and_set | No bounded waiting |
| Producer–consumer | mutex = 1, empty = N, full = 0. Counter before mutex |
| Readers–writers | First: writers starve. Second: readers starve |
| Monitor signal | Lost if nobody waits |
| Peterson / Dekker / Bakery | 2 / 2 (first correct) / n processes |

## Self-check (without looking)

- [ ] What are the 3 requirements of a critical-section solution?
- [ ] S = 1. P1 and then P2 call wait(S). What happens to each?
- [ ] S = 5, 8 P operations, 4 V operations. What is the final value? (answer: 1)
- [ ] In the blocking implementation, what does S = −2 mean?
- [ ] Which requirement does a simple test_and_set lock fail to meet?
- [ ] Write the producer and consumer code. Why `empty` before `mutex`?
- [ ] In the first readers–writers problem, who can starve, and why?
- [ ] Give 3 solutions to the dining philosophers deadlock.
- [ ] How is a condition variable's signal different from a semaphore's?
- [ ] Write Peterson's solution. What do `flag` and `turn` mean?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 13–20 · [set 5](../mcq-05.md) question 11–14
- [ ] Written: [written-01](../written-01.md) Q6, Q9

---

[← CPU Scheduling 2: Round Robin, Priority, Multilevel Queues](07-scheduling-rr-priority.md) · [Index](../README.md) · [Deadlock →](09-deadlock.md)
