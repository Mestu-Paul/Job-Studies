# 05. Thread

## Age bujho

Ek kitchen e **ek-i order** e 3 jon chef: ekjon bhat, ekjon mangsho, ekjon salad. Shobai ek-i table ar moshla share kore, kintu protteker **nijer hater kaj** alada.

- **Share kore:** code, data (global), heap, open file
- **Alada:** stack, register, program counter

Stack keno alada? Protita thread alada function call kore, tai local variable ar return address mishle shob bhul jaygay firto.

| | Process | Thread |
|---|---|---|
| Memory | Alada | Share |
| Banano / switch | Slow | Fast |
| Ekta crash korle | Onno gula thik thake | Puro process more |
| Kotha bola | IPC lage | Direct shared memory |

Example: Word e tumi type korcho (thread 1), spell check cholche (thread 2), autosave hocche (thread 3).

## Revision sheet

| Per thread (private) | Shared by all threads of a process |
|---|---|
| Thread ID | Code (text) section |
| **Program counter** | Data section (global/static variables) |
| **Register set** | **Heap** |
| **Stack** (local variables, return addresses) | Open files, signals, address space |

| Item | Remember |
|---|---|
| Benefits | Responsiveness, resource sharing, economy (creating thread cheaper than process), multicore scalability |
| User-level threads | Managed by library, kernel unaware; fast switching; **one blocking call blocks the whole process** (many-to-one) |
| Kernel-level threads | Managed by OS; can run on multiple cores |
| Models | Many-to-one (Green threads), **one-to-one (Linux, Windows)**, many-to-many |
| Hyper-threading | Intel's **SMT (simultaneous multithreading)**: one physical core exposes **2 logical processors** (duplicated registers/architectural state, shared execution units). 4 cores + HT → OS sees 8 logical CPUs. Gain is well below 2× |

## Na dekhe bolo

- [ ] Thread ra ki ki share kore?
- [ ] Protita thread er nijer stack keno lage?
- [ ] Process ar thread er 4 ta difference bolo.

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 23–26, 30
- [ ] Written: [written-01](../written-01.md) Q3

---

[← fork(), Zombie, Orphan](04-fork-zombie-orphan.md) · [Index](../README.md) · [CPU Scheduling 1: FCFS, SJF, SRTF →](06-scheduling-fcfs-sjf-srtf.md)
