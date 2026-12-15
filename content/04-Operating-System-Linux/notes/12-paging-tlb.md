# 12. Paging, Address Translation, TLB

## Understand first

### Paging: like the pages of a book

The process is split into equal pieces = **pages**. RAM is split into pieces of the same size = **frames**. The pages do not have to sit next to each other in RAM; the **page table** says which page is in which frame.

**Address translation:** page size 1024 B, logical address 5000. Page table: page 4 → frame 7.
- Page = 5000 ÷ 1024 = **4** (quotient)
- Offset = 5000 − 4096 = **904** (remainder)
- Physical = 7 × 1024 + 904 = **8072**

The offset **never changes**. If you photocopy "page 4, line 904" of a book somewhere else, it is still line 904.

**Bit calculation:** 4 KB page = 2¹² → offset is **12 bits**. 32-bit address → page number is 20 bits → 2²⁰ entries. With 4 B per entry, the page table = **4 MB**.

### TLB (Translation Lookaside Buffer)

The page table is in RAM, so reading one piece of data needs **2 RAM accesses**: one for the page table, one for the data. The TLB is a small, fast cache, like a note in your pocket listing the frame numbers of the pages in use right now.

TLB 10 ns, RAM 100 ns, hit ratio 90%:
- Hit: 10 + 100 = 110
- Miss: 10 + 100 + 100 = 210
- EAT (effective access time) = 0.9 × 110 + 0.1 × 210 = **120 ns**

### Paging vs segmentation

| | Paging | Segmentation |
|---|---|---|
| Size | Fixed | Variable |
| Divided by | What suits the hardware | The programmer's view (code, data, stack) |
| Fragmentation | Internal | External |
| Table holds | Frame number | Base + limit |

## Revision sheet

### Paging arithmetic

| Quantity | Formula |
|---|---|
| Offset bits | log₂(page size) |
| Page-number bits | VA bits − offset bits |
| Page-table entries | 2^(page-number bits) |
| Page-table size | entries × PTE size |
| Frames | physical memory / frame size |
| Physical address | frame × page size + offset |

32-bit VA, 4 KB page → **12 offset bits, 20 page bits**, 2²⁰ ≈ 1 M entries; with 4-byte PTEs → **4 MB page table** (per process). 1 KB = 2¹⁰, 4 KB = 2¹², 1 MB = 2²⁰, 1 GB = 2³⁰.

Logical address → page = ⌊addr / page size⌋, offset = addr mod page size.

### TLB and effective access time

- **TLB** (translation look-aside buffer): small fast associative cache of recent page-table entries → avoids the extra memory access for the page table.
- Hit ratio h, TLB time t, memory time m:
  **EAT = h(t + m) + (1 − h)(t + 2m)**
  e.g. t = 20, m = 100, h = 0.8 → 0.8×120 + 0.2×220 = **140 ns**. (Some books ignore t: 0.8×100 + 0.2×200 = 120 ns — read what the question gives.)
- Page-table base register (PTBR) points to page table; multilevel page tables cut table size; **inverted page table** = one entry per physical frame.

## Self-check (without looking)

- [ ] How many offset bits does a 4 KB page have?
- [ ] During translation, what changes and what stays the same?
- [ ] On a TLB miss, how many times is RAM accessed?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 1–6, 12, 15, 16
- [ ] Written: [written-01](../written-01.md) Q11, Q12

---

[← Memory Allocation and Fragmentation](11-memory-fragmentation.md) · [Index](../README.md) · [Virtual Memory, Page Fault, Thrashing →](13-virtual-memory.md)
