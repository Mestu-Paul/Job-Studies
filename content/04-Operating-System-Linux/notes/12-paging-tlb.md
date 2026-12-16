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

## In depth

### Paging basics, more precisely

- Logical address = **page number (p)** + **page offset (d)**. The page number indexes the page table; the entry gives the **frame number (f)**; physical address = f × page size + d.
- Page size is a **power of 2** (typically 4 KB; also 2 MB and 1 GB "huge pages"), so splitting an address into p and d is just splitting its bits.
- With a logical address of m bits and page size 2ⁿ: the **high-order m − n bits** = page number, the **low-order n bits** = offset.
- **Frame table:** the OS keeps one entry per physical frame saying whether it's free and, if not, which page of which process it holds.
- **No external fragmentation**, but **internal fragmentation** in the last page. Example: page size 2048 B, process of 72,766 B → 35 full pages + 1,086 B → **36 frames**, internal fragmentation = 2048 − 1086 = **962 B**. Worst case: almost a whole page (1 byte used in the last page).
- **Page size trade-off:** small pages → less internal fragmentation but bigger page tables and more I/O operations. Large pages → smaller tables, faster disk I/O, but more internal fragmentation. The trend is towards larger pages.
- The user sees memory as one contiguous space; the actual frames can be anywhere. A process **cannot** access memory outside its page table, which gives protection.

### Page-table entry (PTE) fields

| Field | Purpose |
|---|---|
| Frame number | Where the page is in physical memory |
| **Valid–invalid bit** | Valid = page belongs to the process's address space (and, with virtual memory, is in RAM). Invalid → trap |
| Protection bits | Read / write / execute permission. Writing to a read-only page → trap |
| **Dirty (modified) bit** | Page was written to since it was loaded |
| **Reference (accessed) bit** | Page was used recently (for page replacement) |
| Caching disabled | For memory-mapped I/O pages |

- **PTBR (page-table base register):** points to the current process's page table. On a context switch only this register is changed.
- **PTLR (page-table length register):** size of the page table; addresses beyond it are invalid.

### TLB details

- The TLB is **associative memory**: all entries are searched **in parallel** (by key = page number). Typically 32–1,024 entries.
- On a TLB **miss**, the page table is read from memory and the entry is added to the TLB, replacing an old one (LRU, round robin or random). Some entries can be **wired down** (never replaced), e.g. for kernel code.
- **ASID (address-space identifier):** each TLB entry is tagged with the process that owns it, so the TLB doesn't have to be **flushed** on every context switch. Without ASIDs, the whole TLB is flushed at each switch.
- **TLB reach** = number of entries × page size. Example: 64 entries × 4 KB = 256 KB of memory reachable without a miss. Larger pages increase TLB reach.
- **Hit ratio** = percentage of times the page number is found in the TLB.

### Shared pages

**Reentrant (pure) code** never changes during execution, so several processes can share **one copy** in physical memory: each process's page table maps those pages to the same frames. Example: 40 users running a text editor with 150 KB of code and 50 KB of private data need 150 + 40 × 50 = 2,150 KB with sharing, instead of 40 × 200 = 8,000 KB. Shared libraries (libc) work this way.

### Structure of the page table

A 32-bit address space with 4 KB pages needs 2²⁰ entries × 4 B = **4 MB** of page table **per process**, which is too big to keep in one contiguous block. Solutions:

**1. Hierarchical (multilevel) paging:** page the page table itself.
- **Two-level** paging for 32-bit addresses with 4 KB pages: | p1 (10 bits) | p2 (10 bits) | d (12 bits) |. p1 indexes the **outer page table**; that entry points to an inner page table, which p2 indexes to get the frame.
- Only the inner tables actually in use need to exist, which saves a lot of memory.
- Called a **forward-mapped** page table. Cost: each extra level is one more memory access on a TLB miss.
- 64-bit systems need more levels: x86-64 uses **4 levels** (48-bit addresses), newer CPUs 5 levels.

**2. Hashed page table:** used for address spaces larger than 32 bits. The virtual page number is hashed into a table; each slot holds a **linked list** of entries (virtual page number, frame number, next pointer) for pages that hash to the same slot. Variant: **clustered page tables**, where each entry covers several pages.

**3. Inverted page table:** **one entry per physical frame** instead of one per page per process. Each entry holds <**process-id, page-number**>.
- **Only one table for the whole system**, so memory use drops a lot.
- Searching is slow (the table is indexed by frame, but we look up by page), so a **hash table** is used to speed it up, plus the TLB.
- **Shared memory is hard**, because each frame can map to only one virtual page.
- Used by IBM PowerPC and UltraSPARC.

### Segmentation in detail

- Memory is divided as the **programmer sees it**: separate segments for the main program, functions, stack, global variables, heap, symbol table, libraries.
- Logical address = **<segment number, offset>**.
- **Segment table**: one entry per segment, with **base** (starting physical address) and **limit** (length).
- **STBR** (segment-table base register) points to the segment table; **STLR** (segment-table length register) holds the number of segments.
- Translation: if **offset < limit** → physical = **base + offset**; otherwise → **trap** (addressing error / segmentation fault).

Example segment table:

| Segment | Base | Limit |
|---|---|---|
| 0 | 1400 | 1000 |
| 1 | 6300 | 400 |
| 2 | 4300 | 400 |
| 3 | 3200 | 1100 |
| 4 | 4700 | 1000 |

- (2, 53): 53 < 400 → 4300 + 53 = **4353**
- (3, 852): 852 < 1100 → 3200 + 852 = **4052**
- (0, 1222): 1222 ≥ 1000 → **trap** (invalid address)

Advantages: matches the program's logical structure, easy **protection** (code segment read-only) and **sharing** (share the code segment) per segment, no internal fragmentation. Disadvantage: **external fragmentation**, because segments have different sizes.

### Segmentation with paging

Each segment is itself divided into pages. The logical address is translated in two steps: segment table → that segment's page table → frame. This keeps segmentation's logical view and protection but removes external fragmentation (only internal fragmentation in each segment's last page). Used by **MULTICS** and **Intel x86 (IA-32)**: segmentation unit produces a **linear address**, then the paging unit turns it into a physical address. x86-64 mostly drops segmentation and relies on paging.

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

| Term | Remember |
|---|---|
| Two-level paging (32-bit, 4 KB) | p1 10 bits + p2 10 bits + offset 12 bits; outer table → inner table → frame |
| Hashed page table | For > 32-bit; hash virtual page number, chain collisions |
| Inverted page table | One table for the system, entry = <pid, page>; saves memory, slow search (hash), sharing hard |
| ASID | Tags TLB entries per process → no flush on context switch |
| TLB reach | Entries × page size |
| Shared pages | Reentrant (read-only) code mapped into many processes |
| Segmentation | <segment, offset>; offset < limit → base + offset, else trap; external fragmentation |
| Segmentation + paging | MULTICS, Intel x86: segment → linear address → paging → physical |

## Self-check (without looking)

- [ ] How many offset bits does a 4 KB page have?
- [ ] During translation, what changes and what stays the same?
- [ ] On a TLB miss, how many times is RAM accessed?
- [ ] Page size 2048 B, process 72,766 B: how many frames, and how much internal fragmentation? (36, 962 B)
- [ ] What does the valid–invalid bit do? The dirty bit?
- [ ] What is an ASID, and what does it save?
- [ ] TLB with 64 entries and 4 KB pages: what is the TLB reach? (256 KB)
- [ ] Why use multilevel paging? How is a 32-bit address split in two-level paging?
- [ ] Inverted page table: one entry per what? One advantage, one disadvantage.
- [ ] Segment 2 has base 4300 and limit 400. Translate (2, 53) and (2, 500). (4353, trap)

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 1–6, 12, 15, 16
- [ ] Written: [written-01](../written-01.md) Q11, Q12
- [ ] MCQ: [set 5](../mcq-05.md) question 22–25

---

[← Memory Allocation and Fragmentation](11-memory-fragmentation.md) · [Index](../README.md) · [Virtual Memory, Page Fault, Thrashing →](13-virtual-memory.md)
