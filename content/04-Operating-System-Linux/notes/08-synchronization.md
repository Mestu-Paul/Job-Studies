# 08. Synchronization, Mutex, Semaphore

## Age bujho

Bank account e 1000 taka. Duita ATM theke eksathe 500 kore tulcho:
1. ATM-1 porlo: 1000
2. ATM-2 porlo: 1000
3. ATM-1 likhlo: 500
4. ATM-2 likhlo: 500

1000 taka beriye gelo, kintu account e 500 ache. Eta **race condition**: result nirbhor korche ke kokhon cholche tar upor. Je code e shared data te hat dewa hoy sheta **critical section**.

**Bhalo solution er 3 ta shorto**, ekta toilet er line diye:
- **Mutual exclusion:** bhitore ekjon-i.
- **Progress:** khali thakle je jete chay she jete parbe, bahire ghumano lok atkabe na.
- **Bounded waiting:** tomar shamne ononto kal keu dhukte parbe na.

### Mutex vs semaphore

- **Mutex** = toilet er **ek-i chabi**. Je niyeche shei ferot dibe (ownership).
- **Semaphore** = parking er **khali slot er board**. 5 ta slot: gari dhukle 4 (wait/P), ber hole 5 (signal/V). 0 hole wait.

Hishab: S = 7, 10 ta P, 4 ta V → 7 − 10 + 4 = **1**.

### Producer–consumer

Chef (producer) plate rakhe, waiter (consumer) ney. Counter e N ta plate er jayga.
- `empty` = koyta jayga khali (shuru N). Chef wait kore **jayga** na thakle.
- `full` = koyta plate ready (shuru 0). Waiter wait kore **plate** na thakle.
- `mutex` = counter e ek shomoy ekjon (shuru 1).

```
Chef:   wait(empty); wait(mutex); rakho; signal(mutex); signal(full);
Waiter: wait(full);  wait(mutex); nao;   signal(mutex); signal(empty);
```

**Keno mutex age na?** Counter bhorti. Chef age mutex nilo, tarpor empty er jonno wait. Waiter plate shoraibe, kintu mutex chef er hate. Duijon-i atke gelo = deadlock.
Mone rakho: **age count, pore lock**.

### Dining philosophers

5 jon gol table e, 5 ta kata-chamoch, khete 2 ta lage. Shobai eksathe **bam er ta** nilo → shobai dan er tar jonno wait → deadlock.
Fix: ekjon **ulta order** e nibe, ba ek shomoy e max 4 jon boshbe.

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

## Na dekhe bolo

- [ ] Critical section solution er 3 ta shorto?
- [ ] S = 5, 8 ta P, 4 ta V. Final value koto? (answer: 1)
- [ ] Producer keno age empty, pore mutex ney?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 13–20
- [ ] Written: [written-01](../written-01.md) Q6, Q9

---

[← CPU Scheduling 2: Round Robin, Priority](07-scheduling-rr-priority.md) · [Index](../README.md) · [Deadlock →](09-deadlock.md)
