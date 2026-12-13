# 14. Page Replacement: FIFO, LRU, Optimal

## Age bujho

### Page replacement: kake shorabo?

3 ta frame, string: 1, 2, 3, 1, 4, 2, 5

Prothom 4 ta te shob same: 1, 2, 3 fault, 1 hit. Ekhon 4 ashlo, kake ber korbo?

| Algorithm | Question | Ber hoy |
|---|---|---|
| FIFO | Ke shobcheye **age dhukeche**? | 1 |
| LRU | Ke shobcheye **onek khon use hoy nai**? | 2 |
| Optimal | Ke **shamne shobcheye deri te** lagbe? | 1 (ar lagbei na) |

Baki ta: FIFO total **5**, LRU **6** (2 ke ber korar porei abar 2 laglo), Optimal **5**.

> Ekhane LRU FIFO er cheye kharap holo. Shadharonoto LRU bhalo, kintu **protibar na**. Guarantee shudhu Optimal er.

- Optimal bastobe banano jay na, karon bhobishyot jana nei. Tulona korar jonno use hoy.
- **Belady's anomaly:** FIFO te frame **baraleo** fault barte pare. 1,2,3,4,1,2,5,1,2,3,4,5 → 3 frame e 9, 4 frame e 10.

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

## Na dekhe bolo

- [ ] LRU kon page ber kore?
- [ ] Optimal keno bastobe nei?
- [ ] Belady's anomaly kon algorithm e hoy?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 7–10
- [ ] Written: [written-01](../written-01.md) Q14

---

[← Virtual Memory, Page Fault, Thrashing](13-virtual-memory.md) · [Index](../README.md) · [Disk Scheduling →](15-disk-scheduling.md)
