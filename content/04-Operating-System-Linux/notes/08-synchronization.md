# 08. Synchronization, Mutex, Semaphore

**How to read this note:** each part uses only what came before it, so go in order.

| Read | Parts | What you get |
|---|---|---|
| First time | 1–5 | The problem, and the two main tools: mutex and semaphore |
| Second time | 6–8 | Three classic problems solved with semaphores |
| Third time | 9–11 | What can go wrong, monitors, and Peterson's solution |

## 1. The problem: race condition

An account has 1000 Tk. Two ATMs each withdraw 500 at the same time. The correct final balance is 0.

Each ATM does three small steps: **read** the balance, **subtract** 500, **write** the result back. The steps of the two ATMs can get mixed:

| Time | ATM-1 | ATM-2 | Balance in the bank |
|---|---|---|---|
| 1 | reads 1000 | | 1000 |
| 2 | | reads 1000 | 1000 |
| 3 | subtracts, writes 500 | | 500 |
| 4 | | subtracts, writes 500 | **500** (should be 0) |

ATM-2 used an old value, so one withdrawal was lost.

- **Race condition:** the result depends on the order in which processes happen to run.
- **Synchronization:** controlling that order, so the result is always correct.

## 2. Critical section

The **critical section** is the part of the code that uses shared data. Here it is the read, subtract and write steps.

**The fix:** while one process is inside its critical section, no other process may enter its own.

Every solution has this shape:

```
entry section        // ask to enter; wait if someone is inside
   critical section  // use the shared data
exit section         // say that you have left
   remainder section // all other code
```

**A correct solution must meet 3 requirements:**

| Requirement | Meaning |
|---|---|
| **Mutual exclusion** | Only one process is in the critical section at a time |
| **Progress** | If nobody is inside, a process that wants to enter must be able to. Processes that don't want to enter cannot block it |
| **Bounded waiting** | There is a limit on how many times others can enter before you. Nobody waits forever |

The solution must not assume anything about process speed or the number of CPUs.

## 3. Mutex: a lock

A **mutex** (from **mut**ual **ex**clusion) is a lock with two states: locked and unlocked.

```
lock(m);       // locked already? wait here. Otherwise lock it and continue
   read balance, subtract 500, write balance
unlock(m);     // let the next one in
```

Now ATM-2 cannot read the balance until ATM-1 has written it, so the final balance is 0.

**Ownership:** only the thread that locked the mutex may unlock it.

### Two ways to wait for a lock

| | Spinning (busy waiting) | Blocking (sleeping) |
|---|---|---|
| What the waiting thread does | Checks the lock again and again in a loop | Goes to the Waiting state; the OS wakes it later |
| Cost | Wastes CPU time while waiting | Needs context switches |
| Good for | **Very short** waits on **multiprocessors** | Longer waits |

A lock that spins is called a **spinlock**.

### How the hardware makes a lock possible

Checking a lock and setting it are two steps, so two threads could both see "unlocked" and both enter. That is a race condition on the lock itself. The CPU solves it with **atomic** instructions. Atomic means the whole operation happens as one step that nothing can interrupt.

**test_and_set:** sets the lock to true and returns its **old** value, in one atomic step.

```
while (test_and_set(&lock))
    ;                  // old value was true: someone is inside, try again
critical section
lock = false;
```

| Step | Event | Returned | lock after | Result |
|---|---|---|---|---|
| 1 | P1 calls test_and_set | false | true | P1 enters |
| 2 | P2 calls test_and_set | true | true | P2 keeps looping |
| 3 | P1 sets lock = false | – | false | P1 has left |
| 4 | P2 calls test_and_set | false | true | P2 enters |

It gives mutual exclusion but **not bounded waiting**: an unlucky process can lose every time.

Other hardware support:
- **compare_and_swap (CAS):** changes a variable only if it still has the expected value; returns the old value. Used for atomic variables and lock-free data structures.
- **Memory barrier (fence):** stops the CPU from moving memory operations across this point.
- **Disabling interrupts:** the running process cannot be preempted. Works only on a **single CPU**, and is too dangerous to give to user programs.

## 4. Semaphore: a counter

A mutex answers "is it free?". A **semaphore** answers "**how many are free?**". It was invented by Dijkstra.

**S is the semaphore:** an integer shared by the processes. With 2 free printers, S starts at 2.

There are only **two operations**, and each has three names:

| You want to | Names | What happens |
|---|---|---|
| **Take** one unit | `wait(S)` = `P(S)` = `down(S)` | If S > 0: subtract 1 and continue. If S = 0: **block** (sleep) |
| **Give back** one unit | `signal(S)` = `V(S)` = `up(S)` | Add 1. If a process is sleeping on S, wake one |

- P and V come from Dutch: *proberen* (to test) and *verhogen* (to increase).
- `wait` blocks only when nothing is free. `signal` never blocks.
- Both operations are atomic.

```
wait(S);        // take a printer
   print the file
signal(S);      // give it back
```

**Example: 2 printers, 3 processes**

| Step | Event | S before | S after | Result |
|---|---|---|---|---|
| 1 | P1 calls wait(S) | 2 | 1 | P1 gets a printer |
| 2 | P2 calls wait(S) | 1 | 0 | P2 gets the last printer |
| 3 | P3 calls wait(S) | 0 | 0 | Nothing is free, so **P3 blocks** |
| 4 | P1 calls signal(S) | 0 | 0 | S becomes 1, P3 wakes and takes it, so S is 0 again |

Look at **S before** to know what happens. P2 found 1 and took it. P3 found 0 and had to sleep.

### Two types of semaphore

| Type | Values | Used for |
|---|---|---|
| **Counting** | 0, 1, 2, … | A resource with several units |
| **Binary** | 0 or 1 | Letting one process in at a time, like a lock |

A semaphore can also **force an order**. To make P2 run step B only after P1 finishes step A, start with S = 0:

```
P1:  step A;  signal(S);
P2:  wait(S); step B;        // sleeps until P1 signals
```

### Mutex vs semaphore

| | Mutex | Semaphore |
|---|---|---|
| Value | Locked / unlocked | Integer |
| How many can enter | 1 | Up to the starting value of S |
| Who releases it | **Only the thread that locked it** | **Any** process can signal |
| Used for | Protecting a critical section | Counting resources; forcing an order |

Ownership is also the difference between a mutex and a **binary** semaphore.

## 5. Negative semaphore values

Some questions say "S = −3", but in Part 4 S never went below 0. The reason is that books describe **two versions** of `wait`:

| | Version A (Part 4) | Version B (blocking implementation) |
|---|---|---|
| `wait(S)` | Checks first; subtracts only if S > 0 | **Always** subtracts; blocks if S is now below 0 |
| Smallest value | 0 | Can be negative |
| What a negative value means | – | **\|S\| = number of blocked processes** |

Both versions block and wake the same processes. Only the number differs. Starting from S = 1:

| Event | Version A | Version B | Blocked |
|---|---|---|---|
| P1 calls wait | 0 | 0 | none |
| P2 calls wait | 0 | −1 | P2 |
| P3 calls wait | 0 | −2 | P2, P3 |
| P1 calls signal (P2 wakes) | 0 | −1 | P3 |

Version B in code:

```
wait(S)   { S.value--; if (S.value < 0)  { add this process to S.list; block(); } }
signal(S) { S.value++; if (S.value <= 0) { remove a process P from S.list; wakeup(P); } }
```

**Exam formula:** final S = initial S − (number of P) + (number of V)

- S = 7, 10 P, 4 V: 7 − 10 + 4 = **1**
- S = 2, 5 P, 0 V: 2 − 5 = **−3**, so 3 processes are blocked

## 6. Producer–consumer (bounded buffer)

A **producer** puts items into a buffer with N slots. A **consumer** takes them out.

**Three rules, one semaphore for each:**

| Rule | Semaphore | Counts | Starts at |
|---|---|---|---|
| The producer waits if the buffer is full | `empty` | Empty slots | N |
| The consumer waits if the buffer is empty | `full` | Filled slots | 0 |
| Only one process touches the buffer at a time | `mutex` | – (a lock) | 1 |

```
Producer:                             Consumer:
  wait(empty);   // take an empty slot  wait(full);    // take a filled slot
  wait(mutex);   // lock the buffer     wait(mutex);   // lock the buffer
  add item                              remove item
  signal(mutex); // unlock              signal(mutex); // unlock
  signal(full);  // one more filled     signal(empty); // one more empty
```

Each side **waits on one counter and signals the other**.

**Example with N = 2:**

| Step | Event | empty after | full after |
|---|---|---|---|
| 0 | Start | 2 | 0 |
| 1 | Producer adds an item | 1 | 1 |
| 2 | Producer adds an item | 0 | 2 |
| 3 | Producer calls wait(empty), finds 0 and **blocks** | 0 | 2 |
| 4 | Consumer removes an item. Its signal(empty) wakes the producer, which takes the free slot at once | 0 | 1 |
| 5 | Producer adds its item | 0 | 2 |

### Why `wait(empty)` comes before `wait(mutex)`

Suppose the producer locks first while the buffer is **full**:

1. Producer calls wait(mutex) and gets the lock.
2. Producer calls wait(empty), finds 0, and sleeps **while holding the lock**.
3. Consumer calls wait(full) and continues, then calls wait(mutex) and sleeps, because the producer has the lock.
4. Each is now waiting for the other, forever. This is a **deadlock**.

**Rule:** wait on the counter first, then on the mutex. The order of the two signals cannot cause a deadlock, because signal never blocks.

## 7. Readers–writers

Some processes only **read** shared data, others **write** it.

- Many readers together: safe, because nobody changes the data.
- A writer needs to be **alone**: no readers and no other writers.

**Idea:** the **first** reader locks writers out, and the **last** reader lets them back in. To know who is first and last, count the readers.

| Variable | Starts at | Job |
|---|---|---|
| `rw_mutex` | 1 | Held by a writer, or by the readers as a group |
| `read_count` | 0 | Number of readers inside |
| `mutex` | 1 | Protects `read_count`, which is itself shared data |

```
Writer:
    wait(rw_mutex);
       write
    signal(rw_mutex);

Reader:
    wait(mutex);
    read_count++;
    if (read_count == 1) wait(rw_mutex);     // first reader locks writers out
    signal(mutex);

       read

    wait(mutex);
    read_count--;
    if (read_count == 0) signal(rw_mutex);   // last reader lets writers in
    signal(mutex);
```

**Who can starve?**

| Version | Rule | Who can starve |
|---|---|---|
| **First** readers–writers problem (the code above) | Readers don't wait for a waiting writer | **Writers**: if new readers keep coming, read_count never reaches 0 |
| **Second** readers–writers problem | Once a writer is waiting, no new reader may start | **Readers** |

## 8. Dining philosophers

5 philosophers sit around a table with 5 chopsticks, one between each pair. Each needs **both** neighbouring chopsticks to eat. Each chopstick is a semaphore that starts at 1.

```
wait(chopstick[i]);              // left
wait(chopstick[(i + 1) % 5]);    // right
   eat
signal(chopstick[i]);
signal(chopstick[(i + 1) % 5]);
```

**Problem:** if all 5 take the left chopstick at the same moment, none are left. Everyone waits for the right one forever: **deadlock**.

**Solutions (any one is enough):**
- Allow at most **4** philosophers at the table.
- Take both chopsticks only if **both** are free, checking inside a critical section.
- **Asymmetric:** odd philosophers take left first, even ones take right first.

A solution without deadlock can still let one philosopher **starve**.

Other classic problems, by name only: sleeping barber, cigarette smokers.

## 9. What can go wrong

| Problem | Meaning |
|---|---|
| **Deadlock** | Processes wait for each other, so none can continue |
| **Starvation** | One process waits forever while others keep going, for example if the semaphore's waiting list is LIFO |
| **Livelock** | Processes keep reacting to each other and stay busy, but none makes progress |
| **Priority inversion** | A high-priority process waits for a lock held by a low-priority one (see [note 07](07-scheduling-rr-priority.md)) |

A system that avoids all of these has **liveness**: it keeps making progress.

**Deadlock with two semaphores,** S = Q = 1:

| Step | P0 | P1 |
|---|---|---|
| 1 | wait(S), gets S | |
| 2 | | wait(Q), gets Q |
| 3 | wait(Q), blocks | |
| 4 | | wait(S), blocks |

They asked in opposite order. If both ask for S first and then Q, this cannot happen.

**Common programming mistakes:**

| Mistake | Result |
|---|---|
| signal before the critical section, wait after it | Several processes enter together |
| wait written twice | The process blocks itself |
| signal forgotten | The others wait forever |

## 10. Monitors

Semaphores are easy to get wrong, so some languages offer a **monitor**: shared data packed together with the procedures that use it. **Only one process can be active inside a monitor at a time.** The compiler adds the locking, so you cannot forget it.

Sometimes a process inside must wait for a condition, such as "buffer not full". It uses a **condition variable** x:

- `x.wait()`: sleep, and let another process enter the monitor.
- `x.signal()`: wake **one** process sleeping on x.

| If nobody is waiting | Effect |
|---|---|
| Condition variable `x.signal()` | **Nothing.** The signal is lost |
| Semaphore `signal(S)` | S still goes up by 1, so it is remembered |

After a signal there are two candidates, but only one may be active:
- **Signal-and-wait (Hoare):** the signalling process waits.
- **Signal-and-continue (Mesa, used by Java):** the woken process waits.

Examples: Java (`synchronized`, `wait()`, `notify()`), C#, Concurrent Pascal.

## 11. Software-only solutions

These need no special hardware instruction. Today they matter mostly for exams.

### Peterson's solution: exactly 2 processes

| Variable | Meaning |
|---|---|
| `flag[i]` | "Process i wants to enter" |
| `turn` | Who goes first if both want to enter |

Code for process i, where j is the other process:

```
flag[i] = true;                  // I want to enter
turn = j;                        // but you may go first
while (flag[j] && turn == j)
    ;                            // wait only if you want in AND it is your turn
critical section
flag[i] = false;                 // I have left
```

**When both want to enter:** both write to `turn`, and the later write stays.

| Step | Event | turn | Result |
|---|---|---|---|
| 1 | P0 sets flag[0] = true, turn = 1 | 1 | |
| 2 | P1 sets flag[1] = true, turn = 0 | 0 | |
| 3 | P0 checks: is turn 1? No | 0 | **P0 enters** |
| 4 | P1 checks: flag[0] true and turn 0? Yes | 0 | P1 waits |
| 5 | P0 leaves: flag[0] = false | 0 | P1 enters |

It meets all 3 requirements. On modern CPUs it can fail, because they may reorder instructions, so it needs memory barriers.

### Others

- **Dekker's algorithm:** the first correct solution for 2 processes.
- **Lamport's bakery algorithm:** for **n** processes. Each takes a number and the smallest goes first. Equal numbers are decided by process ID.

## Revision sheet

| Term | Remember |
|---|---|
| Race condition | Result depends on the order of access to shared data |
| Critical section | Code that uses shared data |
| 3 requirements | **Mutual exclusion, progress, bounded waiting.** No assumption about speed or number of CPUs |
| Atomic | Happens as one step, cannot be interrupted |
| Mutex | Lock with **ownership**: only the locker unlocks |
| Spinlock | Waits by looping (busy waiting); for short waits on multiprocessors |
| test_and_set | Atomic; mutual exclusion but **not** bounded waiting |
| Disabling interrupts | Works only on a single CPU |
| Semaphore | Integer with two atomic operations. Dijkstra |
| P = wait = down | S − 1, block if not available |
| V = signal = up | S + 1, wake one |
| Counting / binary | Any value / only 0 and 1 |
| Semaphore formula | Final = initial − P + V |
| S = −3 | 3 processes are blocked |
| Producer–consumer | mutex = 1, empty = N, full = 0. Wait on the counter **before** the mutex |
| Readers–writers | First problem: writers starve. Second problem: readers starve |
| Dining philosophers | All take left → deadlock. Fix: at most 4, both or none, asymmetric |
| Monitor | One process active inside; a signal with no waiter is lost |
| Livelock | Busy, but no progress |
| Peterson | **2** processes; flag[] and turn; meets all 3 requirements |
| Dekker / Bakery | First correct 2-process solution / n processes |

## Self-check (without looking)

**Parts 1–5**
- [ ] Show with a table how two withdrawals of 500 from 1000 can leave 500.
- [ ] What are the 3 requirements of a critical-section solution?
- [ ] What do P and V do? Give their two other names.
- [ ] S = 1. P1 and then P2 call wait(S). What happens to each?
- [ ] S = 5, 8 P operations, 4 V operations. What is the final value? (answer: 1)
- [ ] In the blocking implementation, what does S = −2 mean?
- [ ] Who may unlock a mutex? Who may signal a semaphore?
- [ ] Which requirement does a simple test_and_set lock fail to meet?

**Parts 6–11**
- [ ] Write the producer and consumer code. Why does the producer wait on `empty` before `mutex`?
- [ ] In the first readers–writers problem, who can starve, and why?
- [ ] Give 3 solutions to the dining philosophers deadlock.
- [ ] How is a condition variable's signal different from a semaphore's signal?
- [ ] Write Peterson's solution. What do `flag` and `turn` mean?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 13–20
- [ ] MCQ: [set 5](../mcq-05.md) question 11–14
- [ ] Written: [written-01](../written-01.md) Q6, Q9

---

[← CPU Scheduling 2: Round Robin, Priority, Multilevel Queues](07-scheduling-rr-priority.md) · [Index](../README.md) · [Deadlock →](09-deadlock.md)
