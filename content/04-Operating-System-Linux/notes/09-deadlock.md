# 09. Deadlock

## Age bujho

Shoru rasta, duidik theke duita gari mukhomukhi. Keu pichabe na.

4 ta shorto **eksathe** lagbe:
1. **Mutual exclusion:** rasta ek shomoy ekjon er.
2. **Hold and wait:** nijer jayga dhore rekhe aro chacche.
3. **No preemption:** jor kore shorano jay na.
4. **Circular wait:** A wait kore B er jonno, B wait kore A er jonno.

Jekono **ekta** bhangle deadlock hobe na. Eta-i **prevention**.

> Trap: condition er naam "**No** preemption". "Preemption" option e thakle oita deadlock er shorto **na**.

| Strategy | Gari er bhashay |
|---|---|
| Prevention | One-way rasta banao |
| Avoidance | Traffic police age hishab kore dhukte dey (Banker's) |
| Detection + recovery | Jam lagle crane diye ekta shorao |
| Ignore (ostrich) | Kom hoy, tai kichu koro na. Linux, Windows |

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

## Na dekhe bolo

- [ ] 4 ta condition bolo.
- [ ] Shob resource shurutei chaile kon condition bhange?
- [ ] Deadlock ar starvation er difference?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 21–23, 25, 26, 28, 30
- [ ] Written: [written-01](../written-01.md) Q7

---

[← Synchronization, Mutex, Semaphore](08-synchronization.md) · [Index](../README.md) · [Banker's Algorithm →](10-bankers-algorithm.md)
