# 12. Paging, Address Translation, TLB

## Age bujho

### Paging: boi er page er moto

Process ke shoman tukra = **page**. RAM er shoman tukra = **frame**. Page pashapashi thaka lagbe na, **page table** bole dey kon page kon frame e.

**Address translate:** page size 1024 B, logical address 5000. Page table: page 4 → frame 7.
- Page = 5000 ÷ 1024 = **4** (bhagfol)
- Offset = 5000 − 4096 = **904** (bhagshesh)
- Physical = 7 × 1024 + 904 = **8072**

Offset **bodlay na**. Boi er "page 4, line 904" onno jaygay photocopy korleo line 904-i thake.

**Bit er hishab:** 4 KB page = 2¹² → offset **12 bit**. 32-bit address → page number 20 bit → 2²⁰ entry. Entry 4 B hole page table = **4 MB**.

### TLB

Page table RAM e thake. Tai ekta data porte **2 bar** RAM e jete hoy: ekbar table, ekbar data. TLB holo pocket er chirkut jekhane ekhon use howa page er frame number lekha.

TLB 10 ns, RAM 100 ns, hit 90%:
- Hit: 10 + 100 = 110
- Miss: 10 + 100 + 100 = 210
- EAT = 0.9 × 110 + 0.1 × 210 = **120 ns**

### Paging vs segmentation

| | Paging | Segmentation |
|---|---|---|
| Size | Fixed | Variable |
| Bhag kore | Hardware er shubidhay | Programmer er chokhe (code, data, stack) |
| Fragmentation | Internal | External |
| Table e | Frame number | Base + limit |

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

## Na dekhe bolo

- [ ] 4 KB page e offset koto bit?
- [ ] Translate korar shomoy ki bodlay, ki bodlay na?
- [ ] TLB miss hole koybar RAM e jete hoy?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 1–6, 12, 15, 16
- [ ] Written: [written-01](../written-01.md) Q11, Q12

---

[← Memory Allocation ar Fragmentation](11-memory-fragmentation.md) · [Index](../README.md) · [Virtual Memory, Page Fault, Thrashing →](13-virtual-memory.md)
