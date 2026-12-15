# 11. Memory Allocation and Fragmentation

## Understand first

### Fragmentation: two different problems

Fragmentation means memory is free but cannot be used well.

- **Internal:** one person sits at a table for 4. The 3 empty chairs are wasted **inside the table** that was given out. Happens with fixed-size blocks → **paging**.
- **External:** 5 chairs are free in total, but scattered in different places, so a family of 5 cannot sit together. Happens with variable-size blocks → **segmentation**.
- **Compaction** = move everyone to one side so the free space becomes one block.

### First, best, worst fit

Ways to choose a free block (hole) for a process.

Holes: 150, 400, 250, 350. Process: 220.
- **First fit:** the first hole that is big enough → 400
- **Best fit:** the smallest hole that is big enough → 250
- **Worst fit:** the largest hole → 400

## Revision sheet

| Term | Remember |
|---|---|
| Logical vs physical address | CPU generates logical (virtual); **MMU** translates to physical |
| Base & limit registers | Simple protection: legal range = base … base + limit − 1 |
| Placement | First fit (fastest), best fit (smallest leftover), worst fit (largest hole). First/best beat worst |
| **Internal fragmentation** | Wasted space *inside* an allocated block — fixed partitions, **paging** (last page). Average ≈ half a page per process |
| **External fragmentation** | Free memory scattered in holes — variable partitions, **segmentation**. Fix: **compaction** or paging |
| Paging | Logical memory → pages; physical → frames (same size). **No external fragmentation** |
| Segmentation | Logical units of varying size (code, data, stack) — user's view; segment table (base, limit) |
| Swapping | Whole process moved between memory and disk |

## Self-check (without looking)

- [ ] What is the difference between internal and external fragmentation?
- [ ] What does best fit do?
- [ ] What is compaction?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 17
- [ ] Written: [written-01](../written-01.md) Q10

---

[← Banker's Algorithm](10-bankers-algorithm.md) · [Index](../README.md) · [Paging, Address Translation, TLB →](12-paging-tlb.md)
