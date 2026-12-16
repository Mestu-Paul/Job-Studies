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

Both make processes or threads wait, but they answer different questions.

**Mutex** (mutual exclusion lock): *is the critical section free?* It is either locked or unlocked.

```
lock(m);      // if already locked, wait here
   critical section
unlock(m);    // only the thread that locked it may unlock it (ownership)
```

**Semaphore**: *how many units of a resource are available?* It is an integer S, changed only by two atomic operations:

| Operation | Other names | What it does |
|---|---|---|
| `wait(S)` | P, down | If S > 0: S = S − 1 and continue. If S = 0: **block** until another process signals |
| `signal(S)` | V, up | S = S + 1, and wake one blocked process if there is one |

Example: 2 printers, so S = 2.

| Step | Event | S | Result |
|---|---|---|---|
| 1 | P1 calls wait(S) | 1 | P1 gets a printer |
| 2 | P2 calls wait(S) | 0 | P2 gets a printer |
| 3 | P3 calls wait(S) | 0 | S is 0, so **P3 blocks** |
| 4 | P1 calls signal(S) | 0 | S becomes 1, P3 wakes and takes it, so S is 0 again |

| | Mutex | Semaphore |
|---|---|---|
| Value | Locked / unlocked | Integer ≥ 0 |
| How many can enter | 1 | Up to the initial value of S |
| Who releases | Only the thread that locked it | **Any** process can signal |
| Used for | Protecting a critical section | Counting resources; making one process wait for another |

**Semaphore arithmetic:** final S = initial S − (number of P) + (number of V). With S = 7, 10 P and 4 V: 7 − 10 + 4 = **1**.

> Two definitions exist. In the one above, S never goes below 0. In the blocking implementation (see "Semaphore implementation" below), wait() always decrements, so S can be negative, and |S| = number of blocked processes. The arithmetic formula follows this second definition.

### Producer–consumer (bounded buffer)

**The setup:** a producer adds items to a shared buffer with N slots, and a consumer removes them.

**Three rules, so three semaphores:**

| Rule | Semaphore | Initial value |
|---|---|---|
| The producer must wait if the buffer is **full** | `empty` = number of empty slots | N |
| The consumer must wait if the buffer is **empty** | `full` = number of filled slots | 0 |
| Only one process may change the buffer at a time | `mutex` | 1 |

```
Producer:                          Consumer:
  wait(empty);   // need a slot      wait(full);    // need an item
  wait(mutex);   // lock buffer      wait(mutex);   // lock buffer
  add item                           remove item
  signal(mutex); // unlock           signal(mutex); // unlock
  signal(full);  // one more item    signal(empty); // one more free slot
```

Each process **waits on one counter and signals the other**: the producer uses up an empty slot and creates a filled one; the consumer does the reverse.

**Trace with N = 2:**

| Step | Action | empty | full |
|---|---|---|---|
| 0 | Start | 2 | 0 |
| 1 | Producer adds an item | 1 | 1 |
| 2 | Producer adds an item | 0 | 2 |
| 3 | Producer tries again: `empty` = 0 → **blocks** | 0 | 2 |
| 4 | Consumer removes an item, calls signal(empty) → producer wakes | 1 → 0 | 1 |
| 5 | Producer adds its item | 0 | 2 |

When no process is in the middle of an operation, **empty + full = N**.

**Why `wait(empty)` must come before `wait(mutex)`.** Suppose the producer takes the mutex first, and the buffer is full:
1. Producer: wait(mutex) succeeds, so it holds the lock.
2. Producer: wait(empty) blocks, because `empty` = 0. It is **still holding the mutex**.
3. Consumer: wait(full) succeeds, then wait(mutex) blocks, because the producer holds it.
4. The producer needs the consumer to free a slot; the consumer needs the producer to release the mutex → **deadlock**.

Rule: **wait on the counting semaphore first, then the mutex.** The order of the two signal() calls cannot cause a deadlock, because signal() never blocks.

### Dining philosophers

5 philosophers at a round table, 5 forks, each needs 2 forks to eat. If all pick up their **left fork** at the same time, all wait for the right one → deadlock.
Fix: one philosopher picks up forks in the **opposite order**, or allow at most 4 at the table at a time.

## In depth

### Structure of a solution

```
do {
    entry section        // ask permission to enter
        critical section
    exit section         // announce you have left
        remainder section
} while (true);
```

### Software solutions

**Peterson's solution (2 processes, Pi and Pj)**

```
flag[i] = true;          // I want to enter
turn = j;                // but you go first if you also want to
while (flag[j] && turn == j)
    ;                    // busy wait
    /* critical section */
flag[i] = false;         // I'm out
```

- `flag[i]` = Pi is ready to enter; `turn` = whose turn it is when both want to enter.
- Satisfies mutual exclusion, progress and bounded waiting.
- Can fail on modern CPUs that **reorder** instructions, unless memory barriers are used.

Other software solutions: **Dekker's algorithm** (the first correct solution for 2 processes), **Lamport's bakery algorithm** (for **n** processes: each process takes a number like in a bakery queue; the smallest number enters first; ties broken by process ID).

### Hardware solutions

- **Disabling interrupts:** on a **single** CPU, a process disables interrupts before its critical section, so it can't be preempted. Not usable on multiprocessors (disabling on all CPUs is slow) and dangerous to give to user programs.
- **test_and_set (TSL):** atomically returns the old value of a variable and sets it to true.

```
boolean test_and_set(boolean *target) {   // executed atomically by hardware
    boolean rv = *target;
    *target = true;
    return rv;
}
// lock initially false
while (test_and_set(&lock)) ;    // spin until it returned false
    /* critical section */
lock = false;
```
  Gives mutual exclusion but **not bounded waiting** (a process may keep losing the race).
- **compare_and_swap (CAS):** atomically sets a variable to a new value **only if** it currently equals an expected value; returns the old value. Basis of lock-free data structures and **atomic variables** (e.g. atomic increment).
- **Memory barrier (fence):** instruction that forces all earlier memory operations to complete before later ones, so reordering doesn't break synchronization.

### Semaphore implementation

**Busy-waiting version (spinlock):**
```
wait(S)   { while (S <= 0) ; S--; }
signal(S) { S++; }
```
Wastes CPU while spinning, but no context switch, so it's good for **short** waits on **multiprocessors**.

**Blocking version (no busy waiting):** each semaphore has a value and a list of waiting processes.
```
wait(S)   { S.value--; if (S.value < 0) { add this process to S.list; block(); } }
signal(S) { S.value++; if (S.value <= 0) { remove a process P from S.list; wakeup(P); } }
```
- A **negative value** means: |value| = **number of processes waiting**. Example: S = −3 → 3 processes are blocked on S.
- `block()` moves the process to the waiting state; `wakeup(P)` moves P to ready.
- wait and signal must themselves be atomic (done using disabled interrupts or a spinlock inside the kernel).

### Problems semaphores can cause

**Deadlock:** S = Q = 1
```
P0: wait(S); wait(Q); ... signal(S); signal(Q);
P1: wait(Q); wait(S); ... signal(Q); signal(S);
```
P0 gets S, P1 gets Q, then each waits forever for the other's semaphore.

**Starvation:** if a semaphore's waiting list is served in LIFO order, a process may never be woken.

**Priority inversion:** see [note 07](07-scheduling-rr-priority.md).

**Programming errors:** swapping signal and wait (breaks mutual exclusion), writing wait twice (deadlock), or forgetting one. This is why higher-level tools like monitors exist.

### Monitors

A **monitor** is a high-level language construct (an abstract data type) that bundles shared data with the procedures that operate on it. **Only one process can be active inside the monitor at a time**, and the compiler enforces this, so the programmer can't forget a lock.

**Condition variables** let a process wait inside a monitor for a condition:
- `x.wait()`: the process is suspended until another process calls `x.signal()`.
- `x.signal()`: resumes **exactly one** suspended process; if none is waiting, it does nothing (unlike a semaphore's signal, which always increments the value).

When P signals and Q is woken, both can't be active. **Signal-and-wait:** P waits until Q leaves the monitor (Hoare). **Signal-and-continue:** Q waits until P leaves (Mesa, used by Java).

Languages with monitors: Java (`synchronized` methods, `wait()`/`notify()`), C#. Concurrent Pascal introduced them.

### Classic synchronization problems

**1. Bounded buffer (producer–consumer):** see above.

**2. Readers–writers:** many readers can read shared data at the same time, but a writer needs **exclusive** access.

First readers–writers problem (readers have priority): `rw_mutex = 1`, `mutex = 1`, `read_count = 0`
```
Writer:
    wait(rw_mutex);
        /* writing */
    signal(rw_mutex);

Reader:
    wait(mutex);
    read_count++;
    if (read_count == 1) wait(rw_mutex);    // first reader locks out writers
    signal(mutex);
        /* reading */
    wait(mutex);
    read_count--;
    if (read_count == 0) signal(rw_mutex);  // last reader lets writers in
    signal(mutex);
```
- **First problem:** no reader waits unless a writer already has access → **writers can starve**.
- **Second problem:** once a writer is waiting, no new reader may start → **readers can starve**.
- Many OSes provide **reader–writer locks** (`pthread_rwlock_t`).

**3. Dining philosophers:** 5 philosophers, 5 chopsticks (semaphores, each initialized to 1). Philosopher i does `wait(chopstick[i]); wait(chopstick[(i+1) % 5]);`. If all pick up their left chopstick at once → deadlock.
Remedies:
- Allow at most **4** philosophers at the table.
- Pick up both chopsticks only if **both** are available (inside a critical section / monitor).
- **Asymmetric:** odd philosophers pick up left then right, even ones right then left.
- A deadlock-free solution can still let one philosopher **starve**.

**Other classic problems:** sleeping barber (a barber sleeps when there are no customers; limited waiting chairs), cigarette smokers.

### Liveness

- **Liveness** = the system keeps making progress. Failures: **deadlock**, **starvation** (indefinite blocking), **livelock** (processes keep reacting to each other and retrying, but none makes progress, like two people stepping aside in a corridor in the same direction again and again), **priority inversion**.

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
| Monitor | High-level construct; only one process active inside; condition variables wait/signal (signal with no waiter does nothing) |
| Dekker / Bakery | Dekker = first correct 2-process software solution; Lamport's bakery = n processes, take a number |
| Disable interrupts | Works only on a single CPU |
| Semaphore negative value | \|value\| = number of processes waiting |
| Livelock | Processes keep changing state in response to each other, no progress |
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
- [ ] Write Peterson's solution. What do `flag` and `turn` mean?
- [ ] Which requirement does a simple test_and_set lock fail to meet?
- [ ] In the blocking semaphore implementation, what does S = −2 mean?
- [ ] In the first readers–writers problem, who can starve, and why?
- [ ] How is a condition variable's signal different from a semaphore's signal?
- [ ] Give 3 remedies for the dining philosophers deadlock.

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 13–20
- [ ] Written: [written-01](../written-01.md) Q6, Q9
- [ ] MCQ: [set 5](../mcq-05.md) question 11–14

---

[← CPU Scheduling 2: Round Robin, Priority, Multilevel Queues](07-scheduling-rr-priority.md) · [Index](../README.md) · [Deadlock →](09-deadlock.md)
