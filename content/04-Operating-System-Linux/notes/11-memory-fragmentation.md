# 11. Memory Allocation ar Fragmentation

## Age bujho

### Fragmentation: duita alada problem

- **Internal:** 4 jon er table e 1 jon boshlo. 3 ta chair **table er bhitore** noshto. Fixed size dile hoy → **paging**.
- **External:** 5 ta chair khali, kintu ek ek jaygay. 5 jon er family eksathe boshte parche na. Variable size e hoy → **segmentation**.
- **Compaction** = shobai ke ek dike shoriye khali jayga eksathe kora.

### First, best, worst fit

Hole: 150, 400, 250, 350. Process: 220.
- **First:** prothom je ta te dhore → 400
- **Best:** shobcheye kachakachi boro → 250
- **Worst:** shobcheye boro → 400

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

## Na dekhe bolo

- [ ] Internal ar external fragmentation er difference?
- [ ] Best fit ki kore?
- [ ] Compaction ki?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 17
- [ ] Written: [written-01](../written-01.md) Q10

---

[← Banker's Algorithm](10-bankers-algorithm.md) · [Index](../README.md) · [Paging, Address Translation, TLB →](12-paging-tlb.md)
