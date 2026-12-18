# 13. Virtual Memory, Page Fault, Thrashing

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## Virtual memory

### What happens

With plain paging (note 12), a process can be scattered across RAM, but **all** of its pages still have to be in RAM before it can run. A 20 GB program can't run on a computer with 8 GB of RAM.

But a program never uses all of its code and data at the same moment. At any point it's running one function, touching a few variables and a bit of its stack. Error-handling code, rarely used features and large parts of big arrays sit unused most of the time. **Virtual memory** uses this fact: only the pages a process is using **right now** need to be in RAM. The rest of its pages stay on disk, in an area called **swap space** (the **backing store**), and are brought into RAM only when the process actually touches them.

So the process sees a large memory, its **virtual address space**, which can be much bigger than the RAM in the machine. That's how a program that needs 20 GB can run with 8 GB of RAM.

The virtual address space of a process is usually laid out like this, from low addresses to high: the program's **code**, then its global **data**, then the **heap** (memory from `malloc`/`new`), which grows upward, then a large empty gap, and at the top the **stack**, which grows downward. The empty gap in the middle doesn't use any RAM or disk until the heap or stack actually grows into it. An address space with such unused gaps is called **sparse**.

What does the system gain?

- Programs are no longer limited by the size of RAM.
- Each process keeps fewer pages in RAM, so **more processes fit at the same time**. The CPU then has more work to choose from, so CPU utilization and throughput go up.
- Starting a program needs **less disk I/O**, because only the first few pages are loaded, not the whole program.
- Processes can easily **share** pages (shared libraries, note 12), and creating a process with `fork()` is faster, because the parent's pages can be shared with the child until one of them writes (**copy-on-write**: the page is copied only at the moment someone writes to it).

### Key points

- **Virtual memory:** only the pages in use need to be in RAM; the rest stay on disk (swap space).
- A process can be **bigger than physical RAM**.
- Virtual address space: code, data, heap (grows up), gap, stack (grows down). The gap uses no memory (**sparse** address space).
- Benefits: programs not limited by RAM size, more processes in memory, higher CPU utilization, less I/O to start programs, easy sharing, faster `fork()` with copy-on-write.

## Demand paging

### What happens

The usual way to build virtual memory is **demand paging**: a page is brought into RAM only when it is **demanded**, meaning the first time the process touches it. The part of the OS that does this is called a **lazy pager** (older books say "lazy swapper"), because it never loads a page before it is needed.

The hardware needs a way to tell "this page is in RAM" from "this page is on disk". It uses the **valid–invalid bit** in the page-table entry (note 12). If the page is in RAM, the bit is **valid** and the entry holds its frame number. If the page is on disk (or isn't part of the process at all), the bit is **invalid**.

In the extreme case, **pure demand paging**, a process starts with **no** pages in RAM at all. Even its very first instruction isn't loaded, so the very first thing that happens is a page fault. After that, pages come in one by one as they are touched.

The opposite idea is **prepaging**: load some pages **before** they are asked for. For example, when a suspended process is resumed, the OS can bring back the set of pages it was using when it was suspended, all at once. This is only worth it if most of the prepaged pages actually get used; otherwise the time spent loading them is wasted.

To make demand paging possible, the hardware must provide three things:
1. A page table with a **valid–invalid bit**.
2. **Secondary memory** (the swap space on disk) to hold the pages that aren't in RAM.
3. The ability to **restart any instruction** after a page fault, because an instruction can be stopped halfway through when it touches a missing page.

### Key points

- **Demand paging:** a page is loaded only when it's first used. Done by a **lazy pager (swapper)**.
- Valid bit = page is in RAM. Invalid bit = page is on disk or not part of the process.
- **Pure demand paging:** start with zero pages in RAM; even the first instruction faults.
- **Prepaging:** load some pages in advance; useful only if most of them get used.
- Hardware needed: valid–invalid bit, swap space, and the ability to restart an instruction.

## Page fault

### What happens

A process runs an instruction that reads from an address in page 9. The hardware looks up page 9 in the page table and finds the bit is **invalid**. It can't continue, so it stops the instruction and raises a **trap** to the OS. This trap is called a **page fault**. The OS then handles it in these steps:

1. **Is the address legal at all?** The OS checks its own records for this process. If page 9 isn't part of the process (the program used a bad pointer), there's nothing to load. The OS stops the process with an error, the familiar **segmentation fault**. If page 9 is a real page of the process that is simply on disk, the OS continues.
2. **Find a free frame.** The OS takes a frame from its list of free frames. If no frame is free, it must choose a page that is currently in RAM and remove it to make room. That page is called the **victim**. How to choose the victim is the subject of note 14.
3. **Save the victim if needed.** The OS looks at the victim's **dirty bit**. If the victim was written to since it was loaded, the copy on disk is out of date, so the OS first writes the victim back to disk. If it wasn't written to, the disk copy is still correct, and the OS can simply reuse the frame.
4. **Read the needed page.** The OS starts a disk read to bring page 9 from swap space into the frame. This takes milliseconds, so meanwhile the OS runs another process on the CPU.
5. **Update the page table.** When the read finishes, the OS writes the frame number into page 9's entry and sets the bit to **valid**.
6. **Restart the instruction.** The process is made ready to run again, and the instruction that faulted is run **again from the beginning**. This time page 9 is valid, so it succeeds. The program never knows anything happened, except that the instruction was slow.

Not every page fault needs the disk. If the page is **already in RAM** but just not yet listed in this process's page table (for example, a page of a shared library that another process already loaded), the OS only has to update the page table. This is a **minor (soft) page fault**, and it's fast. A fault that requires reading from disk is a **major (hard) page fault**.

The OS keeps a **free-frame list**, a pool of free frames ready for page faults. Before a frame from this pool is handed to a process, it is filled with zeros (**zero-fill on demand**), so that the new process can't read the old data left behind by another process.

### Key points

- **Page fault** = trap when a process touches a page whose bit is invalid.
- Steps: check the address is legal (else segmentation fault) → find a free frame or pick a **victim** → write the victim to disk if **dirty** → read the needed page from disk → update the page table (valid) → **restart the instruction**.
- **Minor (soft) fault:** page already in RAM, just map it. **Major (hard) fault:** must read from disk.
- **Free-frame list**; frames are **zero-filled on demand** before reuse, for security.

## How much a page fault costs

### What happens

A normal memory access takes about 200 ns. Handling a major page fault means a disk read, which takes about 8 ms, which is 8,000,000 ns, forty thousand times longer. So even a very small share of page faults has a huge effect on speed.

Let **p** be the **page-fault rate**: the fraction of memory accesses that cause a page fault (between 0 and 1). Then the average time of one memory access, the **effective access time (EAT)**, is:

**EAT = (1 − p) × memory access time + p × page-fault service time**

Take p = 1/1000, meaning one access in a thousand causes a page fault:

- 999 out of 1000 accesses take 200 ns: 0.999 × 200 ≈ 200 ns.
- 1 out of 1000 takes 8,000,000 ns: 0.001 × 8,000,000 = 8,000 ns.
- EAT ≈ 200 + 8,000 = **8,200 ns**, about 8.2 µs.

Without page faults, each access would be 200 ns. With just one fault per thousand accesses, the computer is about **40 times slower**.

Now the reverse question: how rare must page faults be so that the slowdown is under 10%, meaning EAT under 220 ns?

- 220 > (1 − p) × 200 + p × 8,000,000
- 220 > 200 − 200p + 8,000,000p
- 20 > 7,999,800p
- **p < 1 / 399,990**

So there may be fewer than about **one page fault in 400,000 memory accesses**. Page faults have to be extremely rare for virtual memory to be fast.

If the victim page is **dirty**, handling the fault needs a disk **write** as well as a disk **read**, so the service time roughly doubles. That's why the dirty bit is so useful: it lets the OS skip the write for pages that were only read.

### Key points

- **EAT = (1 − p) × memory time + p × page-fault service time.**
- 200 ns memory, 8 ms fault service, p = 1/1000 → EAT ≈ **8,200 ns**, about **40 times** slower.
- For less than 10% slowdown, p must be below **1 / 399,990** (about 1 fault per 400,000 accesses).
- A dirty victim roughly doubles the service time (write + read).

## How many frames each process gets

### What happens

RAM has a fixed number of frames, and several processes share them. The OS must decide how many frames each process gets.

There is a **minimum**. Some instructions touch several pages at once: the page holding the instruction itself, and the pages holding each of its operands. If such an instruction's pages can't all be in RAM together, loading one would push out another, and the instruction could never finish. So each process must have at least as many frames as the most demanding instruction on that CPU can touch. This minimum is set by the **CPU architecture**. The **maximum** is simply all the free RAM.

Between those limits, there are three ways to share the frames:

**Equal allocation.** Every process gets the same number. With 93 frames and 5 processes, each gets 93 ÷ 5 = 18 frames, and the 3 left over are kept as a free-frame buffer. Simple, but unfair: a small process gets more than it needs, and a big one gets too few.

**Proportional allocation.** Each process gets frames in proportion to its size. If process i has size sᵢ, the sizes of all processes add up to S, and there are m frames, then process i gets aᵢ = (sᵢ ÷ S) × m. Example: 62 frames, process P1 has 10 pages, process P2 has 127 pages, so S = 137.
- P1 gets 10/137 × 62 ≈ **4** frames.
- P2 gets 127/137 × 62 ≈ **57** frames.

**Priority allocation.** Like proportional allocation, but using the process's priority (or a mix of size and priority) instead of size alone, so high-priority processes get more frames.

### Global and local replacement

When a process has a page fault and no frame is free, whose page becomes the victim?

- **Global replacement:** the victim can be **any** page in RAM, even one belonging to another process. A busy process can take frames from a quiet one, so overall throughput is better, and this is the more common choice. The downside is that a process's page-fault rate depends on what the other processes are doing, so its speed is less predictable.
- **Local replacement:** the victim must be one of the faulting process's **own** pages. Each process's behavior is more predictable, but a process can't use frames that another process isn't using, so memory may be wasted.

### Key points

- **Minimum** frames per process: set by the CPU architecture (all pages one instruction can touch). **Maximum:** all free RAM.
- **Equal allocation:** m ÷ n each. 93 frames, 5 processes → 18 each, 3 spare.
- **Proportional allocation:** aᵢ = (sᵢ ÷ S) × m. 62 frames, sizes 10 and 127 → about **4** and **57**.
- **Priority allocation:** by priority instead of (or as well as) size.
- **Global replacement:** victim from any process; better throughput, less predictable; more common.
- **Local replacement:** victim from the process's own frames; more predictable, may waste memory.

## Thrashing

### What happens

Suppose a process is in the middle of a loop that uses 6 pages over and over, but it has only 4 frames. It touches page A, which isn't in RAM, so it faults, and the OS throws out page B to make room. A moment later the loop needs page B, so it faults again, and the OS throws out page C. Then it needs C... Every few instructions there's another page fault, and each one waits milliseconds for the disk. The process spends almost all its time waiting for pages and almost none actually running. This is **thrashing**: a process spends more time **paging than executing**.

It gets worse because of how the OS reacts. With many processes thrashing, they're all waiting for the disk, so the **CPU sits idle**. The OS sees low CPU utilization and concludes it needs more work, so the long-term scheduler **admits more processes** (it raises the degree of multiprogramming). The new processes need frames too, which they take from the existing ones (with global replacement), so every process now has even fewer frames, and the thrashing gets worse. CPU utilization drops further, the OS admits even more processes, and so on.

If you plot CPU utilization against the number of processes in memory, it rises at first, reaches a peak, and then **drops sharply** once thrashing starts.

The way out is to do the opposite of what the OS did: **reduce** the number of processes in memory (suspend some of them), so that the rest have enough frames. Adding more RAM also helps.

### Why it happens: locality

At any moment, a program works with a small group of pages that it uses together, for example the code of the function it's running plus the variables that function uses. This group is called a **locality**. When the program calls another function, it moves to a different locality. This is the **locality model**. If a process has enough frames to hold its **current** locality, it causes very few page faults. Thrashing happens when the frames it has are **fewer than the size of its current locality**. Two methods use this idea to prevent thrashing.

### Working-set model

The OS can't see localities directly, but it can watch which pages a process used recently. Pick a number **Δ (delta)**, called the **working-set window**, for example Δ = 10. The **working set** is the set of different pages the process touched in its last Δ memory references.

Example with Δ = 10. Say the last 10 page references were: 1, 2, 1, 5, 7, 7, 7, 7, 5, 1. The **different** pages among them are 1, 2, 5 and 7. So the working set is {1, 2, 5, 7}, and the **working-set size (WSS)** is **4**. This process needs about 4 frames right now.

The choice of Δ matters. If Δ is **too small**, the window misses part of the current locality. If Δ is **too large**, it includes old pages from previous localities too. If Δ is infinite, the working set is every page the program ever touched.

The OS adds up the working-set sizes of all processes. This total, **D**, is how many frames the processes need right now. Compare it with **m**, the number of frames in RAM:
- If **D > m**, processes need more frames than exist, so thrashing will happen. The OS **suspends** one process (swaps it out) and gives its frames to the others.
- If D is well below m, there's spare room, and the OS can start another process.

Tracking every reference exactly would be too expensive, so the OS approximates the working set using a timer interrupt and the **reference bits** in the page table (note 12).

### Page-fault frequency (PFF)

A simpler and more direct method: thrashing shows up as a very high page-fault rate, so watch the page-fault rate itself. The OS sets an **upper limit** and a **lower limit** for each process's page-fault rate.
- If a process's fault rate goes **above** the upper limit, it doesn't have enough frames. The OS **gives it more frames**. If there are no free frames, the OS suspends some process to free some.
- If a process's fault rate goes **below** the lower limit, it has more frames than it needs. The OS **takes some frames away** and gives them to others.

### Key points

- **Thrashing:** a process doesn't have enough frames for the pages it's actively using, so it spends more time paging than executing.
- **Vicious cycle:** CPU utilization drops → OS admits more processes → each gets fewer frames → worse thrashing.
- CPU utilization rises with the number of processes, then **falls sharply** when thrashing starts.
- Fix: **reduce** the degree of multiprogramming (suspend processes), add RAM, use the working-set model or PFF.
- **Locality model:** a process uses a small group of pages together; thrashing when frames < current locality size.
- **Working set** = distinct pages in the last **Δ** references. 1 2 1 5 7 7 7 7 5 1 with Δ = 10 → {1, 2, 5, 7}, **WSS = 4**.
- **D = sum of all WSS.** D > m → suspend a process. Approximated with a timer and reference bits.
- **PFF:** fault rate above the upper limit → give more frames; below the lower limit → take frames away.

## Other things that affect virtual memory

### What happens

**Memory-mapped files.** Normally a program reads a file with `read()` system calls, copying data from the file into its memory. With **memory mapping** (the `mmap()` system call), the file is attached directly to part of the process's virtual address space. Reading byte 5000 of the file becomes simply reading a memory address. The pages of the file are brought into RAM by demand paging, exactly like the process's own pages. If several processes map the same file, they all see the same pages in RAM, which is an easy way to share data.

**How a program is written affects page faults.** Take an array `int data[128][128]`. C stores it row by row, so row 0 comes first, then row 1, and so on. Suppose each row is exactly one page. A loop that goes **row by row** finishes all of row 0 (one page) before moving to row 1, so it causes at most **128** page faults, one per row. A loop that goes **column by column** reads data[0][0], then data[1][0], then data[2][0], each from a different row, meaning a different page on every single access. With only a few frames, that's up to 128 × 128 = **16,384** page faults for the same work. Same result, very different speed.

**I/O interlock (page locking).** A process asks the disk to read data into a buffer in its memory, and then waits. While it waits, another process has a page fault, and the page chosen as the victim is that buffer. The disk would then write the data into a frame that now belongs to someone else. To prevent this, pages being used for an ongoing I/O transfer are **locked** using a **lock bit**, and locked pages are never chosen as victims.

**Compressed memory.** Instead of writing a victim page to disk, some systems **compress** it and keep it in RAM in a smaller form. Uncompressing is much faster than reading from disk. macOS, iOS, Android and Windows 10 and later do this.

### Key points

- **Memory-mapped file (`mmap()`):** a file is mapped into the address space; file access becomes memory access; loaded by demand paging; easy sharing.
- **Program structure matters:** for `int data[128][128]` with one row per page, row-by-row access causes 128 faults, column-by-column up to 16,384.
- **I/O interlock:** pages used by an ongoing I/O transfer are **locked** (lock bit) so they aren't replaced.
- **Compressed memory:** compress pages in RAM instead of paging them out (macOS, iOS, Android, Windows 10+).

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
| Pure demand paging | Start with zero pages in memory |
| Prepaging | Load expected pages in advance |
| Minor vs major fault | Page in memory but not mapped vs must read from disk |
| Frame allocation | Equal (m/n), proportional (sᵢ/S × m), priority. Minimum set by architecture |
| Global vs local replacement | Victim from any process vs only own frames |
| Thrashing fix | Working-set model (D = Σ WSS > m → suspend a process), PFF (upper/lower fault-rate bounds) |
| Memory-mapped file | File mapped into address space (`mmap`); access by memory reads/writes |

## Self-check (without looking)

- [ ] List the steps of handling a page fault.
- [ ] Why is the dirty bit needed?
- [ ] During thrashing, should the OS add or remove processes?
- [ ] Memory access 200 ns, fault service 8 ms, p = 0.001. What is the EAT? (≈ 8.2 µs)
- [ ] Pure demand paging vs prepaging.
- [ ] 62 frames, processes of 10 and 127 pages: frames for each under proportional allocation? (4, 57)
- [ ] Global vs local replacement: one advantage of each.
- [ ] Δ = 10, last 10 references 1 2 1 5 7 7 7 7 5 1. What is the working set? ({1, 2, 5, 7})
- [ ] What does the OS do when the total working-set demand D exceeds the number of frames?
- [ ] How does page-fault frequency (PFF) control work?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 11, 13, 14, 18–20
- [ ] Written: [written-01](../written-01.md) Q13
- [ ] MCQ: [set 5](../mcq-05.md) question 26–28

---

[← Paging, Address Translation, TLB](12-paging-tlb.md) · [Index](../README.md) · [Page Replacement: FIFO, LRU, Optimal →](14-page-replacement.md)
