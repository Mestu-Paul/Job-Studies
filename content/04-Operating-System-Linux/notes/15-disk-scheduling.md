# 15. Disk Scheduling

A hard disk (HDD) has a **head** that moves from track to track. Like a lift: the less it moves, the faster it serves. **Disk scheduling** decides which request to serve next.

Head at 50, queue 30, 85, 10, 60, tracks 0–99, head moving upward:

| Algorithm | Rule | Path | Total head movement |
|---|---|---|---|
| FCFS | First come, first served | 50→30→85→10→60 | 20+55+75+50 = **200** |
| SSTF | Shortest seek time first: nearest request next | 50→60→85→30→10 | **110** |
| SCAN | Lift (elevator): go to the end of the disk, then reverse | 50→60→85→**99**→30→10 | **138** |
| C-SCAN | Go to the end, jump back to the start, go up again | 50→60→85→99→**0**→10→30 | **178** |
| LOOK | Like SCAN, but turn at the last **request**, not the disk end | 50→60→85→30→10 | **110** |
| C-LOOK | Like C-SCAN, but only up to the last request | 50→60→85→10→30 | **130** |

- With SSTF, far-away requests can **starve**.
- C-SCAN gives everyone a more uniform waiting time.
- Some books do not count C-SCAN's 99→0 return jump. In the exam, write a note: "the return jump is counted".
- **An SSD has no head**, so disk scheduling is not needed for it.

## Self-check (without looking)

- [ ] What is the difference between SCAN and LOOK?
- [ ] Which algorithm can cause starvation?
- [ ] Why is disk scheduling not needed for an SSD?

## Practice

- [ ] Written: [written-01](../written-01.md) Q15

---

[← Page Replacement: FIFO, LRU, Optimal](14-page-replacement.md) · [Index](../README.md) · [File System →](16-file-system.md)
