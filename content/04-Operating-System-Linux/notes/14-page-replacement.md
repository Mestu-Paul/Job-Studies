# 14. Page Replacement: FIFO, LRU, Optimal

## Understand first

### Page replacement: which page to remove?

When a page fault happens and every frame is full, the OS must remove one page to make room.

3 frames, reference string: 1, 2, 3, 1, 4, 2, 5

The first 4 references are the same for every algorithm: 1, 2, 3 are faults, 1 is a hit. Now 4 arrives. Which page goes out?

| Algorithm | Question it asks | Removed |
|---|---|---|
| FIFO | Who **came in first**? | 1 |
| LRU | Who has **not been used for the longest time**? | 2 |
| Optimal | Who will be needed **furthest in the future**? | 1 (never needed again) |

For the full string: FIFO total **5** faults, LRU **6** (2 is needed again right after it was removed), Optimal **5**.

> Here LRU did worse than FIFO. LRU is usually better, but **not always**. Only Optimal is guaranteed to give the fewest faults.

- Optimal cannot be built in practice, because the OS cannot know the future. It is used as a benchmark for comparison.
- **Belady's anomaly:** with FIFO, **adding frames** can increase faults. 1,2,3,4,1,2,5,1,2,3,4,5 → 9 faults with 3 frames, 10 with 4.

## Revision sheet

### Page replacement

| Algorithm | Replace | Notes |
|---|---|---|
| FIFO | Oldest loaded page | **Belady's anomaly**: more frames can give more faults |
| Optimal (OPT/MIN) | Page not used for the **longest time in future** | Fewest faults; **not implementable** (needs future) → benchmark |
| LRU | Page **least recently used** (past) | Good approximation of OPT; stack algorithm → **no Belady's anomaly** |
| Clock / second chance | FIFO + reference bit | LRU approximation |
| LFU / MFU | Least / most frequently used | Counting-based |

Classic: string 7,0,1,2,0,3,0,4,2,3,0,3,2,1,2,0,1,7,0,1, 3 frames → FIFO 15, LRU 12, OPT 9.
Belady: 1,2,3,4,1,2,5,1,2,3,4,5 with FIFO → 3 frames 9 faults, 4 frames 10 faults.
Counting tip: first k distinct references are always faults (compulsory misses).

**Thrashing**: process spends more time paging than executing; CPU utilisation collapses. Cause: **too high degree of multiprogramming** / too few frames. Fix: working-set model, page-fault-frequency control, reduce multiprogramming (suspend processes), add RAM.

## Self-check (without looking)

- [ ] Which page does LRU remove?
- [ ] Why can Optimal not be used in practice?
- [ ] Which algorithm shows Belady's anomaly?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 7–10
- [ ] Written: [written-01](../written-01.md) Q14

---

[← Virtual Memory, Page Fault, Thrashing](13-virtual-memory.md) · [Index](../README.md) · [Disk Scheduling →](15-disk-scheduling.md)
