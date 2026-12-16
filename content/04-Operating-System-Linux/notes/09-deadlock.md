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

## In depth

### System model

A process uses a resource in 3 steps: **request** (wait if not available) → **use** → **release**. Resources are of several **types** (CPU cycles, memory, printers, files, mutex locks), and each type has one or more identical **instances**.

### Resource-allocation graph (RAG)

- **Vertices:** processes (circles, P1, P2, …) and resource types (rectangles R1, R2, …). Each **dot** inside a rectangle is one instance.
- **Request edge** P → R: the process has requested the resource and is waiting.
- **Assignment edge** R → P: an instance of the resource is held by the process.
- **Claim edge** P ⇢ R (dashed): the process **may** request R in the future (used for avoidance).

Rules:
- **No cycle → no deadlock.**
- **Cycle, and every resource type in it has one instance → deadlock.**
- **Cycle, with multiple instances → deadlock possible but not certain.** (Example: P1 waits for R1, held by P2 and P3; if P3 isn't in the cycle, it can finish and release its instance, breaking the cycle.)

**Wait-for graph:** remove the resource nodes and draw Pi → Pj if Pi waits for a resource Pj holds. Used for **detection when every resource has a single instance**: deadlock exists **if and only if** there's a cycle. Detecting a cycle costs O(n²) for n processes.

### Prevention: drawbacks of each rule

- Breaking **hold and wait** (request everything at the start) → **low resource utilization** (resources held but unused for a long time) and possible **starvation** (a process needing many popular resources waits forever).
- Breaking **no preemption** → works only for resources whose state can be saved and restored (CPU registers, memory), **not** for printers or mutexes.
- Breaking **circular wait** (order resource types, request only in increasing order) → the most practical. Example: F(tape) = 1, F(disk) = 5, F(printer) = 12; a process holding the disk may request the printer but not the tape. Lock-ordering tools such as **witness** (BSD) check this.
- Mutual exclusion usually can't be broken: some resources (printers, mutex locks) are non-shareable by nature. Read-only files are shareable.

### Avoidance: safe state

- **Safe state:** there exists a **safe sequence** <P1, P2, …, Pn> in which every process can get the resources it still needs from what's available plus what all earlier processes release.
- **Safe → no deadlock. Unsafe → deadlock possible. Deadlocked states are a subset of unsafe states.**
- Avoidance requires each process to declare its **maximum** need in advance.
- **Single instance per type:** use the **resource-allocation-graph algorithm**: convert a claim edge into an assignment edge only if doing so creates **no cycle**.
- **Multiple instances:** use the **Banker's algorithm** ([note 10](10-bankers-algorithm.md)).

### Detection

- Single instance per type → find a cycle in the **wait-for graph**.
- Multiple instances → **detection algorithm**, similar to Banker's safety algorithm but using the current **Request** matrix instead of Need ([note 10](10-bankers-algorithm.md)).
- **How often to run it?** Depends on how often deadlocks happen and how many processes they affect. Running it on every request that can't be granted immediately finds the culprit but is expensive; running it periodically (say once an hour, or when CPU utilization drops below 40%) is cheaper but can't tell which process caused it.

### Recovery

**1. Process termination**
- **Abort all** deadlocked processes: breaks the deadlock for sure, but expensive: all their work is lost.
- **Abort one at a time** until the cycle is gone: less waste, but the detection algorithm must run again after each abort.
- Choosing whom to abort (minimum cost): priority, how long it has run and how long it still needs, resources used, resources still needed, how many processes would have to be terminated, interactive or batch.

**2. Resource preemption**
- **Selecting a victim:** which resources from which process, at minimum cost.
- **Rollback:** the victim can't continue normally, so roll it back to a **safe state** (a checkpoint) and restart it from there. **Total rollback** = abort and restart from the beginning.
- **Starvation:** the same process may be picked as victim every time. Fix: include the **number of rollbacks** in the cost factor.

### Comparison

| | Prevention | Avoidance | Detection + recovery | Ignore |
|---|---|---|---|---|
| Idea | Make one condition impossible | Check every request; stay in safe states | Allow deadlock, find it, fix it | Pretend it never happens |
| Needs advance info | No | **Yes, maximum need** | No | No |
| Cost | Low utilization | Runtime check on every request | Detection runs + lost work | None; manual reboot if it happens |
| Example | Resource ordering | Banker's | Wait-for graph, detection algorithm | Ostrich (Linux, Windows) |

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
- [ ] When does a cycle in a RAG mean deadlock for certain?
- [ ] What is a wait-for graph, and when can it be used?
- [ ] Give one drawback of breaking hold and wait.
- [ ] Two ways to recover from deadlock, and the three issues with resource preemption.

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 21–23, 25, 26, 28, 30
- [ ] Written: [written-01](../written-01.md) Q7
- [ ] MCQ: [set 5](../mcq-05.md) question 17, 18

---

[← Synchronization, Mutex, Semaphore](08-synchronization.md) · [Index](../README.md) · [Banker's Algorithm →](10-bankers-algorithm.md)
