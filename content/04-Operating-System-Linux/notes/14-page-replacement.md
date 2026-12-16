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

## In depth

### Basic page replacement steps

1. Find the location of the wanted page on disk.
2. Find a free frame. If there is none, run the **page-replacement algorithm** to pick a **victim frame**; if the victim is dirty, write it to disk and update the page tables.
3. Read the wanted page into the freed frame; update the page and frame tables.
4. Continue the process from the instruction that faulted.

Without a free frame, a fault costs **two page transfers** (one out, one in); the **dirty bit** cuts it to one when the victim is clean.

Algorithms are compared by running them on a **reference string** (the sequence of page numbers accessed) and counting **page faults**. **Hit ratio** = hits / total references; **fault ratio** = faults / total references.

### LRU implementation

LRU needs hardware help, because the OS must know the order of past use:
- **Counters:** each page-table entry has a time-of-use field; on every reference the CPU clock/counter is copied into it. Replace the page with the **smallest** time value. Needs a search, and a write on every access.
- **Stack:** keep a stack (doubly linked list) of page numbers; on each reference move that page to the **top**. The **bottom** is the LRU page. No search, but every reference updates pointers.
- **Stack algorithms:** algorithms where the set of pages in memory with n frames is always a **subset** of the set with n + 1 frames. LRU and Optimal are stack algorithms, so they **never show Belady's anomaly**. FIFO is not a stack algorithm.

### LRU approximation algorithms

Few systems have full LRU hardware, but most have a **reference bit** per page (set to 1 by hardware when the page is used).

**Additional-reference-bits algorithm:** keep an 8-bit history byte per page. At regular intervals the OS shifts the reference bit into the high-order bit and shifts the rest right. The page with the **smallest** value (as an unsigned number) is the LRU page. Example: 11000100 was used more recently than 01110111.

**Second-chance (clock) algorithm:** FIFO with a reference bit. The frames form a circular queue with a pointer (the clock hand).
- On a fault, look at the page under the pointer:
  - reference bit = **0** → replace it.
  - reference bit = **1** → give it a **second chance**: clear the bit to 0, move the pointer on, check the next page.
- If every bit is 1, the pointer goes all the way round clearing them, and it becomes plain FIFO.

Clock example: 3 frames, reference string 2, 3, 2, 1, 5, 2, 4, 5, 3, 2, 5, 2. A newly loaded page gets reference bit 1; a hit sets the bit to 1 without moving the pointer.

| Ref | Frames (reference bits) | Result |
|---|---|---|
| 2 | 2(1) – – | Fault |
| 3 | 2(1) 3(1) – | Fault |
| 2 | 2(1) 3(1) – | Hit |
| 1 | 2(1) 3(1) 1(1) | Fault |
| 5 | 5(1) 3(0) 1(0) | Fault: all bits were 1 → all cleared, 2 replaced |
| 2 | 5(1) 2(1) 1(0) | Fault: 3 had bit 0 → replaced |
| 4 | 5(1) 2(1) 4(1) | Fault: 1 had bit 0 → replaced |
| 5 | 5(1) 2(1) 4(1) | Hit |
| 3 | 3(1) 2(0) 4(0) | Fault: all bits 1 → cleared, 5 replaced |
| 2 | 3(1) 2(1) 4(0) | Hit |
| 5 | 3(1) 2(0) 5(1) | Fault: 2 gets a second chance (bit cleared), 4 replaced |
| 2 | 3(1) 2(1) 5(1) | Hit |

Clock = **8 faults**. For the same string: FIFO = 9, LRU = 7. Clock sits between them, as expected for an approximation.

**Enhanced second-chance algorithm:** uses the pair (**reference bit, modify bit**) and picks a victim from the lowest non-empty class:

| Class | (ref, modify) | Meaning | Replace? |
|---|---|---|---|
| 1 | (0, 0) | Not recently used, not modified | **Best** victim |
| 2 | (0, 1) | Not recently used, but modified | Must be written out first |
| 3 | (1, 0) | Recently used, clean | Probably needed again soon |
| 4 | (1, 1) | Recently used and modified | Worst victim |

Preferring clean pages saves disk writes. Used by classic macOS.

### Counting-based algorithms

Keep a count of references to each page.
- **LFU (least frequently used):** replace the page with the **smallest** count, on the idea that actively used pages have large counts. Problem: a page used heavily once (at startup) keeps a high count; fix by shifting counts right periodically (exponential decay).
- **MFU (most frequently used):** replace the page with the **largest** count, on the idea that the page with the smallest count was probably just brought in and hasn't been used yet.
- Neither is common: expensive to implement and they don't approximate Optimal well.

### Page-buffering algorithms

- Keep a **pool of free frames**: on a fault, read the new page into a free frame immediately, then write the victim out later. The process restarts sooner.
- Keep a list of **modified pages** and write them to disk whenever the paging device is idle, so they're clean when chosen as victims.
- Remember which page was in each free frame; if that page is needed again before the frame is reused, no disk I/O is needed.

### Quick comparison

| Algorithm | Uses | Belady's anomaly? | Practical? |
|---|---|---|---|
| FIFO | Load order | **Yes** | Yes, simple, often poor |
| Optimal | Future | No | **No** (benchmark) |
| LRU | Past use order | No | Needs hardware support |
| Clock / second chance | Reference bit | Possible (it can become FIFO) | Yes, widely used |
| Enhanced second chance | Reference + modify bits | — | Yes |
| LFU / MFU | Reference counts | — | Rarely |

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
- [ ] What is a stack algorithm? Name two.
- [ ] Two ways to implement LRU exactly.
- [ ] Trace the clock algorithm on 2, 3, 2, 1, 5, 2, 4, 5, 3, 2, 5, 2 with 3 frames. (8 faults)
- [ ] In enhanced second chance, which (ref, modify) class is replaced first?
- [ ] LFU vs MFU: what does each replace?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 7–10
- [ ] Written: [written-01](../written-01.md) Q14
- [ ] MCQ: [set 5](../mcq-05.md) question 29–31

---

[← Virtual Memory, Page Fault, Thrashing](13-virtual-memory.md) · [Index](../README.md) · [Disk Scheduling →](15-disk-scheduling.md)
