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

## Self-check (without looking)

- [ ] List the steps of handling a page fault.
- [ ] Why is the dirty bit needed?
- [ ] During thrashing, should the OS add or remove processes?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 11, 13, 14, 18–20
- [ ] Written: [written-01](../written-01.md) Q13

---

[← Paging, Address Translation, TLB](12-paging-tlb.md) · [Index](../README.md) · [Page Replacement: FIFO, LRU, Optimal →](14-page-replacement.md)
