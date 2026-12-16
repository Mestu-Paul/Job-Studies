# 13. Virtual Memory, Page Fault, Thrashing

## Understand first

**Virtual memory** lets a process run even when it does not fit in RAM. The kitchen table is small, but a recipe does not need every ingredient at once. What is needed **right now** stays on the table (RAM); the rest stays in the store room (disk). That is how a program that needs 20 GB can run on 8 GB of RAM.

**Page fault:** you reach for an ingredient and it is not on the table. The steps:
1. The page table bit is invalid → trap to the OS
2. Check whether the address is legal. If not, the program is stopped (segmentation fault)
3. Find a free frame; if none, choose a **victim** page to remove
4. If the victim was modified (**dirty**), write it to disk first
5. Read the needed page from disk
6. Update the page table
7. **Restart the same instruction** from the beginning

### Thrashing

The table is so small that the chef spends the whole day running to the store room, and no cooking gets done. CPU utilization drops. The OS thinks "the CPU is idle" and admits more processes, which makes it **even worse**.
Fix: **reduce** the number of processes, add RAM, follow the working-set model.

## In depth

### Benefits of virtual memory

- Programs are no longer limited by the size of physical memory.
- Each program uses less physical memory, so **more programs run at the same time** → higher CPU utilization and throughput.
- **Less I/O** to load or swap programs, so they start faster.
- Easy **sharing** of files and libraries, and faster process creation (copy-on-write).
- The **virtual address space** is usually laid out as: code, data, heap (grows up), a large hole, stack (grows down). The hole costs no physical memory until used: a **sparse** address space.

### Demand paging details

- **Lazy swapper / pager:** never brings a page into memory unless it's needed.
- **Pure demand paging:** a process starts with **zero** pages in memory; even the first instruction causes a page fault.
- **Prepaging:** bring in some pages **before** they're referenced (e.g. the working set a process had when it was suspended). Pays off only if most prepaged pages are actually used.
- **Hardware needed:** a page table with a valid–invalid bit, **secondary memory** (swap space), and the ability to **restart any instruction** after a page fault.
- **Minor (soft) page fault:** the page is already in memory (e.g. a shared library page used by another process) but not mapped in this process's page table; just update the table. **Major (hard) page fault:** the page must be read from disk.
- **Free-frame list:** pool of free frames kept for page faults; frames are **zero-filled on demand** (erased) before being given out, for security.

### Performance of demand paging

**EAT = (1 − p) × memory access time + p × page-fault service time**, where p = page-fault rate (0 ≤ p ≤ 1).

Example: memory access = 200 ns, page-fault service time = 8 ms = 8,000,000 ns, p = 1/1000:
EAT = 0.999 × 200 + 0.001 × 8,000,000 ≈ 200 + 8,000 = **8,200 ns ≈ 8.2 µs** → **40 times slower** than without faults.

To keep the slowdown under 10% (EAT < 220 ns): 220 > 200 + 7,999,800 p → **p < 1 / 399,990**, i.e. fewer than 1 fault per ~400,000 accesses.

If the victim page is **dirty**, the service time roughly doubles (one write + one read). The **dirty bit** avoids writing clean pages.

### Allocation of frames

How many frames does each process get?
- **Minimum** number of frames: set by the CPU architecture: enough for all pages that one instruction can touch (e.g. an instruction, its operands, and indirect references).
- **Maximum:** the total available physical memory.

| Method | Rule |
|---|---|
| **Equal allocation** | m frames, n processes → m/n each. 93 frames, 5 processes → 18 each (3 left as a free-frame buffer) |
| **Proportional allocation** | aᵢ = (sᵢ / S) × m, where sᵢ = size of process i, S = sum of sizes. Example: m = 62, P1 = 10 pages, P2 = 127 pages → P1 ≈ 10/137 × 62 ≈ **4**, P2 ≈ 127/137 × 62 ≈ **57** |
| **Priority allocation** | Proportional to priority (or size + priority) instead of size alone |

**Global vs local replacement**
- **Global:** the victim frame can be taken from **any** process. Better throughput, more common. But a process can't control its own fault rate (it depends on other processes).
- **Local:** the victim is chosen only from the faulting process's **own** frames. More predictable per process, but may leave memory under-used.

### Thrashing in depth

- **Cause:** a process doesn't have enough frames for the pages it's actively using → it faults, replaces a page it'll need again immediately, faults again… It spends more time **paging than executing**.
- **The vicious cycle:** CPU utilization drops → the long-term scheduler thinks the CPU is idle and **raises the degree of multiprogramming** → processes get even fewer frames → more thrashing.
- Graph: CPU utilization rises with the degree of multiprogramming up to a point, then **falls sharply** (thrashing).
- **Locality model:** a process moves from one **locality** (set of pages used together, e.g. one function's code and data) to another. If a process gets enough frames for its current locality, it won't thrash.

**Working-set model**
- **Working-set window Δ** = a fixed number of the most recent page references.
- **Working set (WS)** = the set of distinct pages referenced in the last Δ references.
- Example, Δ = 10: if the last 10 references were 1 2 1 5 7 7 7 7 5 1 → WS = {1, 2, 5, 7}, **WSS = 4**.
- Δ too small → doesn't cover the whole locality; Δ too large → covers several localities; Δ = ∞ → the whole program.
- **D = Σ WSSᵢ** = total demand for frames. If **D > m** (available frames) → thrashing will occur → **suspend** (swap out) a process. If D is well below m, another process can be started.
- Approximated with a timer interrupt and the **reference bits**.

**Page-fault frequency (PFF)**
- A more direct approach: set an **upper** and a **lower** bound on a process's acceptable page-fault rate.
- Fault rate **above** the upper bound → give the process **more** frames (if none are free, suspend a process).
- Fault rate **below** the lower bound → **take frames away** from it.

### Other considerations

- **Memory-mapped files:** a file is mapped into a process's virtual address space (`mmap()`); file reads and writes become ordinary memory accesses, and pages are loaded by demand paging. Several processes can map the same file to share data.
- **Program structure matters:** for `int data[128][128]` stored row by row, with one row per page, a loop that goes **column by column** touches a different page on each access (up to 128 × 128 = 16,384 faults with few frames); going **row by row** causes only 128 faults.
- **I/O interlock (page locking):** pages used as a buffer for an ongoing I/O operation are **locked** (lock bit) so they aren't replaced in the middle of the transfer.
- **Compressed memory:** instead of paging out, compress pages in RAM (used by macOS, iOS, Android, Windows 10+).

## Revision sheet

### Virtual memory

| Term | Remember |
|---|---|
| Virtual memory | Run programs **larger than physical memory**; only needed pages in RAM |
| Demand paging | Load page only when referenced (lazy swapper) |
| Page fault | Referenced page **not in memory** (valid–invalid bit = invalid) → trap to OS → find free frame (or victim) → read page from disk → update table → restart instruction |
| Swap space / page file | Disk area holding paged-out pages (Linux swap partition/file, Windows pagefile.sys) |
| Dirty (modify) bit | Page changed → must be written back to disk when replaced; clean pages just dropped |
| Copy-on-write | After fork, parent and child share pages until one writes |
| Locality of reference | Programs reuse recent/nearby addresses — why caching and paging work |
| Working set | Pages used in the last Δ references; give each process its working set |
| EAT with faults | EAT = (1 − p) × memory time + p × fault service time |
| Pure demand paging | Start with zero pages in memory |
| Prepaging | Load expected pages in advance |
| Minor vs major fault | Page in memory but not mapped vs must read from disk |
| Frame allocation | Equal (m/n), proportional (sᵢ/S × m), priority. Minimum set by architecture |
| Global vs local replacement | Victim from any process vs only own frames |
| Thrashing fix | Working-set model (D = Σ WSS > m → suspend a process), PFF (upper/lower fault-rate bounds) |
| Memory-mapped file | File mapped into address space (`mmap`); access by memory reads/writes |

## Self-check (without looking)

- [ ] List the steps of handling a page fault.
- [ ] Why is the dirty bit needed?
- [ ] During thrashing, should the OS add or remove processes?
- [ ] Memory access 200 ns, fault service 8 ms, p = 0.001. What is the EAT? (≈ 8.2 µs)
- [ ] Pure demand paging vs prepaging.
- [ ] 62 frames, processes of 10 and 127 pages: frames for each under proportional allocation? (4, 57)
- [ ] Global vs local replacement: one advantage of each.
- [ ] Δ = 10, last 10 references 1 2 1 5 7 7 7 7 5 1. What is the working set? ({1, 2, 5, 7})
- [ ] What does the OS do when the total working-set demand D exceeds the number of frames?
- [ ] How does page-fault frequency (PFF) control work?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 11, 13, 14, 18–20
- [ ] Written: [written-01](../written-01.md) Q13
- [ ] MCQ: [set 5](../mcq-05.md) question 26–28

---

[← Paging, Address Translation, TLB](12-paging-tlb.md) · [Index](../README.md) · [Page Replacement: FIFO, LRU, Optimal →](14-page-replacement.md)
