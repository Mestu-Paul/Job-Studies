# 14. Page Replacement: FIFO, LRU, Optimal

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## Why page replacement is needed

### What happens

In note 13 we saw what happens on a page fault: the OS needs a free frame to load the missing page into. If every frame is already in use, the OS has to **remove** a page that's currently in RAM to make room. The page it removes is called the **victim**. A **page-replacement algorithm** is the rule the OS uses to pick the victim.

The full sequence on a page fault, when there's no free frame, is:

1. Find where the wanted page is on disk.
2. Run the page-replacement algorithm to pick a victim frame. If the victim's **dirty bit** is set (the page was written to), write it back to disk first. Mark it as no longer in RAM in its page table.
3. Read the wanted page from disk into that frame, and update the page table.
4. Restart the process at the instruction that faulted.

If the victim is dirty, one page fault costs **two** disk transfers: writing the victim out and reading the new page in. If the victim is clean, the write is skipped, so the dirty bit can cut the cost in half.

The choice of victim matters a lot. If the OS removes a page that the process needs again a moment later, that causes another page fault right away. A good algorithm removes pages that won't be needed for a long time.

### How algorithms are compared

To compare algorithms, we write down the sequence of page numbers a process uses, in order. This is called a **reference string**. For example, "1, 2, 3, 1, 4, 2, 5" means the process used page 1, then page 2, then page 3, then page 1 again, and so on. We then run each algorithm on the same reference string with the same number of frames, and count how many **page faults** it causes. Fewer faults is better.

Each reference is either a **hit** (the page is already in a frame) or a **fault** (it isn't, so it has to be loaded).
- **Hit ratio** = hits ÷ total references.
- **Fault ratio** = faults ÷ total references.

### Key points

- Page replacement is needed when a page fault happens and **no frame is free**. The page removed is the **victim**.
- Dirty victim: 2 disk transfers (write out + read in). Clean victim: 1.
- Algorithms are compared by counting **page faults** on the same **reference string** with the same number of frames.
- Hit ratio = hits ÷ references. Fault ratio = faults ÷ references.

## FIFO, Optimal and LRU on one example

### What happens

We'll use **3 frames** and the reference string **1, 2, 3, 1, 4, 2, 5**, and run all three algorithms.

The first four references go the same way for every algorithm. Page 1 is not in RAM, so it's a fault, and it's loaded into the first empty frame. Pages 2 and 3 are faults too, and fill the other two frames. Then page 1 is used again; it's already in a frame, so that's a hit. After four references, the frames hold 1, 2 and 3, and there have been 3 faults.

Now page 4 is needed. It's not in RAM, and all three frames are full, so one of 1, 2 or 3 must go. This is where the algorithms differ.

#### FIFO (First In, First Out)

**Rule:** remove the page that has been in RAM the **longest**, meaning the one that was **loaded first**. FIFO doesn't care whether a page was used recently, only when it arrived.

| Reference | Frames after it | Result | Why |
|---|---|---|---|
| 1 | 1 | Fault | Empty frame |
| 2 | 1, 2 | Fault | Empty frame |
| 3 | 1, 2, 3 | Fault | Empty frame |
| 1 | 1, 2, 3 | Hit | Already in RAM |
| 4 | 4, 2, 3 | Fault | Page 1 was loaded first, so it goes (even though it was just used) |
| 2 | 4, 2, 3 | Hit | Already in RAM |
| 5 | 4, 5, 3 | Fault | Of the pages left, 2 was loaded earliest, so it goes |

FIFO: **5 faults**.

#### Optimal (OPT)

**Rule:** remove the page that will be needed again **furthest in the future** (or never again). This is the best possible choice, because it delays the next fault as long as possible.

At reference 4, the frames hold 1, 2 and 3. Look at what comes after 4: the rest of the string is 2, 5. Page 2 is needed soon. Pages 1 and 3 are never needed again, so either can go. Say page 1 goes. Then 2 is a hit, and 5 is a fault. The frames now hold 2, 3 and 4, and none of them is used again, so any of them can go.

Optimal: **5 faults**.

The problem is that Optimal needs to know the **future** reference string. A real OS doesn't know which pages a program will use next, so **Optimal can't be built**. It's used as a **benchmark**: we compare real algorithms against it to see how close to the best they get.

#### LRU (Least Recently Used)

**Rule:** remove the page that **hasn't been used for the longest time**. The idea is to use the past to guess the future: a page that hasn't been used for a while probably won't be needed soon.

| Reference | Frames after it | Result | Why |
|---|---|---|---|
| 1 | 1 | Fault | Empty frame |
| 2 | 1, 2 | Fault | Empty frame |
| 3 | 1, 2, 3 | Fault | Empty frame |
| 1 | 1, 2, 3 | Hit | Page 1 is now the most recently used |
| 4 | 1, 4, 3 | Fault | Last uses: 1 just now, 3 before that, 2 longest ago. So 2 goes |
| 2 | 1, 4, 2 | Fault | 2 is needed right after being removed. Last uses: 4, then 1, then 3 longest ago. So 3 goes |
| 5 | 5, 4, 2 | Fault | Least recently used is now 1, so it goes |

LRU: **6 faults**.

Here LRU did **worse** than FIFO, because it removed page 2, which was needed immediately after. LRU is usually better than FIFO in real programs, but **not always**. Only Optimal is guaranteed to give the fewest faults.

### Belady's anomaly

You'd expect that giving a process more frames can only reduce its page faults. With FIFO, that's not always true. Take the reference string **1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5**:
- With **3 frames**, FIFO causes **9** faults.
- With **4 frames**, FIFO causes **10** faults.

More frames, more faults. This is **Belady's anomaly**. It happens with FIFO because the order in which pages leave depends only on when they arrived, so adding a frame can change which pages are in RAM at a given time in an unlucky way.

LRU and Optimal **never** show Belady's anomaly. They belong to a group called **stack algorithms**: for these, the pages in RAM with n frames are always also in RAM with n + 1 frames. Adding a frame only adds a page, never removes a useful one, so faults can't go up. FIFO is not a stack algorithm.

### Key points

- **FIFO:** remove the page **loaded first**. Simple, often poor. Shows **Belady's anomaly**.
- **Optimal:** remove the page used **furthest in the future**. Fewest faults possible, but **can't be implemented** (needs the future). Used as a **benchmark**.
- **LRU:** remove the page **not used for the longest time**. Usually good, but needs hardware support.
- 3 frames, 1, 2, 3, 1, 4, 2, 5 → FIFO **5**, Optimal **5**, LRU **6**. LRU is usually better than FIFO, but not always.
- **Belady's anomaly:** with FIFO, more frames can mean more faults. 1,2,3,4,1,2,5,1,2,3,4,5 → **9** faults with 3 frames, **10** with 4.
- **Stack algorithms** (LRU, Optimal) never show Belady's anomaly. FIFO isn't one.

## Implementing LRU

### What happens

To use LRU, the system has to know, for every page in RAM, **when it was last used**. And that has to be updated on **every** memory access, millions of times a second. Software can't do that fast enough, so LRU needs hardware help. There are two ways to do it.

**Counters.** The CPU has a clock or counter that goes up all the time. Each page-table entry gets a "time of last use" field. On every memory access, the hardware copies the current counter value into that page's field. When a victim is needed, the OS looks through the pages and picks the one with the **smallest** time value, because that's the one used longest ago. The cost: a write on every access, and a search through all pages to find the smallest.

**Stack.** Keep a list of page numbers, ordered by use, as a doubly linked list. Every time a page is used, it's moved to the **top** of the list. So the top is always the most recently used page, and the **bottom** is always the least recently used one. When a victim is needed, just take the bottom: no search. The cost: several pointers have to be changed on every access.

### Key points

- LRU needs to know the time of the last use of every page, updated on every access, so it needs **hardware support**.
- **Counters:** each page stores the time of its last use; victim = **smallest** time. Needs a search.
- **Stack:** move each used page to the **top**; victim = the **bottom**. No search, but pointer updates on every access.

## Approximating LRU

### What happens

Very few CPUs provide full LRU support. But almost all of them provide one simple thing: a **reference bit** for each page (note 12). The hardware sets it to 1 whenever the page is used. The OS can clear it to 0 whenever it wants. That bit only tells "used since the last time I cleared it" or "not used", not exactly when. Several algorithms use it to get close to LRU.

### Additional-reference-bits algorithm

The OS keeps an 8-bit **history byte** for each page. At regular intervals (say every 100 ms), a timer interrupt runs, and for every page the OS shifts the history byte one place to the right and puts the current reference bit in at the **left** end. Then it clears the reference bit.

So the history byte shows the page's use over the last 8 intervals. The leftmost bit is the most recent interval, the rightmost the oldest. A page used in each of the last 8 intervals has 11111111. A page not used at all has 00000000. A page used only in the most recent interval has 10000000.

If you read the history bytes as ordinary binary numbers, the page with the **smallest** number is the least recently used. For example, a page with **11000100** was used in the last two intervals. A page with **01110111** was not used in the last interval. 11000100 is the larger number, so that page was used more recently, and the page with 01110111 is a better victim.

### Second-chance (clock) algorithm

This is FIFO with one improvement: before removing a page, check whether it has been used recently, and if so, give it a **second chance**.

Picture the frames arranged in a circle, with a pointer (the **clock hand**) pointing at one frame. The hand marks where FIFO would look next, so it points at the page that has been in RAM the longest. When a victim is needed:

- Look at the page under the hand.
- If its reference bit is **0**, it hasn't been used recently. Replace it with the new page, set the new page's bit to 1, and move the hand to the next frame.
- If its reference bit is **1**, it was used recently. Don't remove it. Instead, clear its bit to 0 (it has used up its second chance) and move the hand to the next frame. Then repeat the check there.

If every page has its bit set to 1, the hand goes all the way around the circle clearing them, and comes back to the first page, which now has bit 0, and replaces it. In that case the clock algorithm behaves exactly like FIFO.

A **hit** (the page is already in a frame) just sets that page's bit to 1. The hand doesn't move.

### A full clock example

3 frames, reference string: **2, 3, 2, 1, 5, 2, 4, 5, 3, 2, 5, 2**. Each frame is written as "page(reference bit)". A new page starts with bit 1. The hand starts at frame 1 and moves forward each time a frame is filled.

| Ref | Frame 1, 2, 3 after it | Result | What happened |
|---|---|---|---|
| 2 | 2(1), –, – | Fault | Load 2 into frame 1. Hand moves to frame 2 |
| 3 | 2(1), 3(1), – | Fault | Load 3 into frame 2. Hand to frame 3 |
| 2 | 2(1), 3(1), – | Hit | 2's bit is already 1 |
| 1 | 2(1), 3(1), 1(1) | Fault | Load 1 into frame 3. Hand goes round to frame 1 |
| 5 | 5(1), 3(0), 1(0) | Fault | Frame 1: page 2 has bit 1, clear it, move on. Frame 2: page 3 has bit 1, clear it. Frame 3: page 1 has bit 1, clear it. Back to frame 1: page 2 now has bit 0, replace it with 5. Hand to frame 2 |
| 2 | 5(1), 2(1), 1(0) | Fault | Frame 2: page 3 has bit 0, replace it with 2. Hand to frame 3 |
| 4 | 5(1), 2(1), 4(1) | Fault | Frame 3: page 1 has bit 0, replace it with 4. Hand to frame 1 |
| 5 | 5(1), 2(1), 4(1) | Hit | |
| 3 | 3(1), 2(0), 4(0) | Fault | All three have bit 1: go round clearing them, then replace page 5 in frame 1. Hand to frame 2 |
| 2 | 3(1), 2(1), 4(0) | Hit | Set 2's bit to 1 |
| 5 | 3(1), 2(0), 5(1) | Fault | Frame 2: page 2 has bit 1, clear it, move on. Frame 3: page 4 has bit 0, replace it with 5. Hand to frame 1 |
| 2 | 3(1), 2(1), 5(1) | Hit | Set 2's bit to 1 |

Clock: **8 faults**. For the same string with 3 frames, FIFO gives **9** and LRU gives **7**. Clock falls between them, which is what you'd expect: it's better than FIFO because it keeps recently used pages, but it's only an approximation of LRU.

### Enhanced second-chance algorithm

This version looks at two bits for each page: the **reference bit** (used recently?) and the **modify (dirty) bit** (written to?). Together they put each page into one of four classes. The OS replaces a page from the **lowest** class that has any pages in it.

| Class | (reference, modify) | Meaning | As a victim |
|---|---|---|---|
| 1 | (0, 0) | Not used recently, not modified | **Best**: probably not needed, and no disk write needed |
| 2 | (0, 1) | Not used recently, but modified | Probably not needed, but must be written to disk first |
| 3 | (1, 0) | Used recently, not modified | Probably needed again soon |
| 4 | (1, 1) | Used recently and modified | **Worst**: probably needed soon, and needs a disk write |

The gain over plain clock is that it prefers **clean** pages, which saves disk writes. Classic Mac OS used this algorithm.

### Key points

- Most hardware provides only a **reference bit** per page (set to 1 on use), so real systems **approximate** LRU.
- **Additional-reference-bits:** an 8-bit history per page, shifted right at each timer interval with the reference bit added at the left. Victim = **smallest** value. 11000100 was used more recently than 01110111.
- **Second chance (clock):** FIFO in a circle. Bit 0 → replace. Bit 1 → clear to 0 and move on. If all bits are 1, it becomes FIFO.
- Example 2, 3, 2, 1, 5, 2, 4, 5, 3, 2, 5, 2 with 3 frames: Clock **8**, FIFO **9**, LRU **7** faults.
- **Enhanced second chance:** uses (reference, modify). Best victim (0, 0), worst (1, 1). Prefers clean pages. Classic Mac OS.

## Counting-based algorithms

### What happens

Another idea is to count how many times each page has been used.

**LFU (Least Frequently Used)** removes the page with the **smallest** count. The thinking is that a page in active use will have a high count. The problem: a page used heavily for a short time, for example during program startup, keeps its high count long after it stopped being useful, and it never gets removed. The fix is to shift all the counts one bit to the right at regular intervals, so old use slowly fades away.

**MFU (Most Frequently Used)** does the opposite: it removes the page with the **largest** count. The thinking is that a page with a small count was probably just loaded and hasn't had time to be used yet, so it shouldn't be removed.

Neither is common. Keeping counts is expensive, and neither one comes close to Optimal in practice.

### Key points

- **LFU:** remove the page with the **smallest** use count. Problem: pages used heavily once keep high counts; fixed by periodically shifting counts right.
- **MFU:** remove the page with the **largest** count (a small count means just loaded).
- Both are rare: expensive and not close to Optimal.

## Page-buffering

### What happens

These are tricks that make page faults faster, whatever replacement algorithm is used.

- **Keep a pool of free frames.** On a page fault, the OS doesn't wait to write the victim out first. It reads the new page straight into a frame from the free pool, so the process can continue sooner. The victim is written out afterwards, and its frame then joins the free pool.
- **Clean pages in the background.** The OS keeps a list of modified (dirty) pages. Whenever the disk has nothing else to do, it writes some of them out and clears their dirty bits. Later, when one of them is chosen as a victim, it's already clean, so no write is needed at that moment.
- **Remember what was in each free frame.** When a page is moved to the free pool, its data is still physically in that frame. If the same page is needed again before the frame is given to someone else, the OS just takes it back from the pool, with no disk read.

### Key points

- Free-frame pool: read the new page in at once, write the victim out later.
- Write dirty pages to disk when the disk is idle, so victims are already clean.
- Remember which page was in each free frame; reuse it without disk I/O if it's needed again.

## Comparison

| Algorithm | Decides using | Belady's anomaly? | Can be used in practice? |
|---|---|---|---|
| FIFO | Order pages were loaded | **Yes** | Yes; simple, often poor |
| Optimal | Future references | No | **No**; benchmark only |
| LRU | Order of last use | No | Needs hardware support |
| Clock / second chance | Reference bit | Possible (when it becomes FIFO) | Yes; widely used |
| Enhanced second chance | Reference + modify bits | — | Yes |
| LFU / MFU | Use counts | — | Rarely |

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
