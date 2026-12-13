# 03. Process, State, PCB

## Age bujho

Recipe book = program (chup chap pore ache). Recipe dekhe ranna cholche = **process**. Ek recipe theke 3 ta order ranna hole 3 ta process.

### Process state: 5 ta, ar 2 ta impossible arrow

```
New → Ready → Running → Terminated
        ↑ ↖        |
        |   ‾‾‾‾‾‾‾| (quantum shesh / preempt)
        |          ↓ (I/O chailo)
        +----- Waiting
      (I/O shesh)
```

- **Ready:** shob ready, shudhu chef free na.
- **Waiting:** chef free thakleo kaj hobe na, karon bazar theke mach ashe nai (I/O).

Ei difference ta bujhle 2 ta impossible arrow nijei bojha jay:
- **Waiting → Running hoy na.** Mach eseche, kintu chef onno kaj korche, tai age line e (Ready) darate hobe.
- **Ready → Waiting hoy na.** Je ranna shuru-i hoy nai she mach chaibe kivabe? I/O chaite hole Running thakte hobe.

### PCB ar context switch

Chef ek order majhpothe rekhe onno ta dhorle note lekhe: "step 5 e chilam, nun dewa hoyeche". Oi note = **PCB** (program counter = step 5, register = hate ja chilo).

**Context switch** = purono note lekha + notun note pora. Ei shomoy **kono ranna hoy na**, tai eta pure overhead.

## Revision sheet

Process = program in execution (code + data + stack + heap + PCB). Program = passive file.

### States

```
New     --admit-->                     Ready --dispatch--> Running --exit--> Terminated
Running --quantum expiry / preempted--> Ready
Running --I/O request / event wait-->   Waiting (Blocked)
Waiting --I/O done / event occurs-->    Ready
```

| Transition | Cause |
|---|---|
| Running → Waiting | **I/O request**, wait for event, sleep |
| Running → Ready | Time quantum expires / preempted by higher priority |
| Waiting → Ready | I/O completed / event occurred |
| Ready → Running | Scheduler dispatches |
| Waiting → Running | **Impossible** directly (must go via Ready) |
| Ready → Waiting | **Impossible** (only a running process can request I/O) |

Suspended (swapped-out) ready/blocked states exist when medium-term scheduler swaps processes to disk.

### PCB (Process Control Block / task control block)

PID · process state · **program counter** · CPU registers · scheduling info (priority, queue pointers) · memory-management info (base/limit, page table) · accounting info (CPU time used) · I/O status (open files, devices). Linux: `task_struct`. **Not** in PCB: the program's source code.

### Context switch

Save state of current process into its PCB → load saved state of next process. **Pure overhead** (no useful work). CPU efficiency = q / (q + s), where q = quantum, s = switch time.

### Schedulers

| Scheduler | Job | Frequency |
|---|---|---|
| Long-term (job) | Admits jobs to memory → **controls degree of multiprogramming** | Least frequent |
| Short-term (CPU) | Picks next ready process for CPU | Most frequent (ms) |
| Medium-term | Swaps processes out/in (reduces multiprogramming) | Medium |
| Dispatcher | Actually gives CPU: context switch, switch to user mode, jump to PC. Time taken = dispatch latency | — |

## Na dekhe bolo

- [ ] State diagram ta aako.
- [ ] Waiting → Running keno hoy na?
- [ ] Context switch keno overhead?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 13–17, 19, 27
- [ ] Written: [written-01](../written-01.md) Q1

---

[← Boot Process](02-boot-process.md) · [Index](../README.md) · [fork(), Zombie, Orphan →](04-fork-zombie-orphan.md)
