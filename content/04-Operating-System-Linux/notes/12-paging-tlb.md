# 12. Paging, Address Translation, TLB

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## Paging

### What happens

In note 11 we saw the big problem with giving every process one unbroken block of RAM: after a while, the free memory is split into many small holes, and a new process can't fit even though there is enough free memory in total (**external fragmentation**). Paging solves this by dropping the rule that a process must sit in one unbroken block.

Here is how it works. The OS cuts RAM into small pieces of equal size, for example 4 KB each. Each piece of RAM is called a **frame**. Every process is cut into pieces of **exactly the same size**. Each piece of a process is called a **page**. So a page and a frame are always the same size: a page is a piece of the program, and a frame is a slot in RAM that can hold one page.

Now take a process of 16 KB. With 4 KB pages, it has 4 pages, numbered page 0, page 1, page 2 and page 3. To load it, the OS doesn't need 16 KB in one place. It just needs **any 4 free frames**, wherever they are. Say frames 7, 2, 9 and 5 are free. The OS puts page 0 in frame 7, page 1 in frame 2, page 2 in frame 9 and page 3 in frame 5. The pages are scattered across RAM, and that's fine.

To remember where each page went, the OS writes this down in a table for this process called the **page table**. The page table has one row per page. Row 0 says "frame 7", row 1 says "frame 2", row 2 says "frame 9", row 3 says "frame 5". When you see "page 4 → frame 7" in a book, it just means "row 4 of the page table says frame 7": page 4 of this process is stored in frame 7 of RAM.

Because every frame is the same size, any free frame can take any page. There are never "holes too small to use", so paging has **no external fragmentation**.

### Key points

- **Frame** = a fixed-size piece of physical memory (RAM). **Page** = a piece of the process of the same size.
- A process's pages can be in any free frames, not next to each other.
- The **page table** (one per process) says which frame each page is in.
- Paging has **no external fragmentation**.

## Address translation

### What happens

The program still believes it has one continuous memory starting at address 0 (the **logical address**, note 11). It never knows about frames. So every time the CPU uses an address, the hardware must find out where that byte really is in RAM. This is **address translation**.

Take this example: page size is 1024 bytes, and the CPU asks for logical address **5000**.

**Step 1: which page is address 5000 in?** Page 0 holds addresses 0 to 1023, page 1 holds 1024 to 2047, page 2 holds 2048 to 3071, page 3 holds 3072 to 4095, and page 4 holds 4096 to 5119. So address 5000 is in **page 4**. The quick way to get this is to divide: 5000 ÷ 1024 = 4 (ignoring the remainder). This whole-number result is the **page number**.

**Step 2: where inside page 4 is it?** Page 4 starts at address 4096. Address 5000 is 5000 − 4096 = **904** bytes after the start of the page. This distance from the start of the page is called the **offset**. It's the remainder of the same division: 5000 = 4 × 1024 + 904.

**Step 3: look up the page table.** The hardware reads row 4 of this process's page table. Suppose it says page 4 is in **frame 7**.

**Step 4: build the physical address.** Frame 7 starts at 7 × 1024 = 7168 in RAM. The byte we want is 904 bytes into the page, so it's also 904 bytes into the frame: 7168 + 904 = **8072**. The CPU's request for address 5000 goes to physical address 8072.

Notice that the offset (904) is the **same** before and after translation. A page is copied into a frame as a whole, so a byte that is 904 bytes into the page is still 904 bytes into the frame. Only the page number is replaced by a frame number.

### Doing it with bits

The page size is always a **power of 2** (1024 = 2¹⁰, 4096 = 2¹²). Because of that, the hardware doesn't actually divide. In binary, dividing by 2¹⁰ is the same as cutting off the last 10 bits. So with 1024-byte pages, the **last 10 bits** of an address are the offset, and **all the bits before them** are the page number.

The usual exam case is 4 KB pages and 32-bit addresses:
- 4 KB = 4096 = 2¹², so the offset needs **12 bits**.
- The remaining 32 − 12 = **20 bits** are the page number.
- 20 bits can count 2²⁰ = about one million pages, so the page table needs **2²⁰ rows**.
- If each row takes 4 bytes, the page table is 2²⁰ × 4 bytes = **4 MB**, for each process.

### Key points

- Logical address = **page number** + **offset**.
- Page number = address ÷ page size (whole part). Offset = the remainder.
- Physical address = frame number × page size + offset.
- The offset never changes during translation; only the page number is replaced by the frame number.
- Page size is a power of 2. With page size 2ⁿ, the last **n bits** are the offset and the rest are the page number.
- 32-bit address, 4 KB page: 12 offset bits, 20 page-number bits, 2²⁰ entries, 4 MB page table with 4-byte entries.

## Page size and internal fragmentation

### What happens

Paging removes external fragmentation, but not every kind of waste. A process is rarely an exact multiple of the page size. Take a page size of 2048 bytes and a process of 72,766 bytes. 72,766 ÷ 2048 = 35 full pages, with 1,086 bytes left over. Those last 1,086 bytes still need a page of their own, so the process needs **36 frames**. In the last frame only 1,086 of the 2048 bytes are used, and the other 2048 − 1086 = **962 bytes** are wasted. Nobody else can use them, because the frame belongs to this process. This is **internal fragmentation**, and in paging it only happens in a process's **last page**. In the worst case the last page holds just 1 byte, and almost a whole page is wasted.

**What if many processes each waste part of their last page? Isn't that external fragmentation again?** No. Say the page size is 4 KB and there are 3 processes, each with a last page that uses only 1 KB. Then 3 × 3 KB = 9 KB is wasted in total, which looks like enough room for two more pages. But those 3 KB pieces are not free memory. Each piece sits inside a frame that is already given to a process, and the frame table marks all three frames as used. The OS cannot hand a 3 KB piece to anyone else, because it only gives out whole frames. So the waste is **inside** allocated frames, and that is internal fragmentation, however many processes have it.

External fragmentation means something different: memory that the OS counts as **free** but can't use, because it is split into holes that are each too small for the request. In paging that can't happen. Every free frame is exactly one page in size, and any page of any process can go into any free frame, because a process's frames don't have to sit next to each other. If 5 frames are free anywhere in RAM, a process needing 5 pages can be loaded. So there are never free pieces that are "too small" or "in the wrong place."

An easy test: ask whether the OS counts the wasted space as free. If it does, but the space can't be used, that's **external** fragmentation. If it doesn't, because the space was given to a process that isn't using all of it, that's **internal** fragmentation.

So what's the right page size? With **small pages**, the last page wastes less. But a process then has more pages, so its page table is bigger, and moving data to and from disk happens in many small pieces, which is slow. With **large pages**, the page table is smaller and disk transfers are more efficient, but the last page can waste more. Today, the usual page size is 4 KB, and modern systems also support much bigger "huge pages" (2 MB and 1 GB) for programs that use a lot of memory.

Besides one page table per process, the OS also keeps a single **frame table** for the whole of RAM. It has one row per frame, saying whether that frame is free, and if not, which page of which process is in it. The OS uses it to find free frames when loading a process.

Paging also gives **protection** for free. A process can only reach memory through its own page table, and its page table only lists its own frames. So there's no way for it to name a frame that belongs to another process.

### Key points

- Paging has **internal fragmentation** in the last page of a process. Worst case: almost one whole page.
- Example: page 2048 B, process 72,766 B → 36 frames, 962 B wasted.
- Many half-empty last pages are still **internal** fragmentation: the space is inside allocated frames, not free. Paging has **no external fragmentation**, because any free frame fits any page.
- Test: wasted space counted as free but unusable → external. Allocated but unused → internal.
- **Small pages:** less internal fragmentation, bigger page tables, slower disk I/O. **Large pages:** the opposite. Typical: 4 KB; huge pages 2 MB and 1 GB.
- **Frame table:** one entry per physical frame, free or used, and by whom.
- A process can't reach frames outside its page table, which gives protection.

## What a page-table entry holds

### What happens

Each row of the page table is called a **page-table entry (PTE)**. Besides the frame number, it holds a few one-bit flags that the hardware checks or sets on every access:

- The **valid–invalid bit** says whether this page really belongs to the process. A process with 4 pages still has a page table with many more rows; rows 4 and above are marked **invalid**. If the program uses an address in an invalid page, the hardware stops and **traps** to the OS instead of reading memory. (In note 13, with virtual memory, "invalid" can also mean "this page is on disk right now".)
- **Protection bits** say whether the page may be read, written or executed. The program's code pages are usually marked read-only. If the program tries to write into a read-only page, the hardware traps.
- The **dirty (modified) bit** is set by the hardware when the page is **written to**. Later, if the OS wants to remove this page from RAM, it checks this bit: a dirty page must be written back to disk first, a clean one can simply be dropped.
- The **reference (accessed) bit** is set by the hardware when the page is **used** at all. The OS uses it to see which pages were used recently when it has to choose a page to remove (note 14).
- A **caching-disabled bit** is used for pages that are really device registers (memory-mapped I/O), where the CPU must not keep a stale copy in its cache.

How does the hardware find the page table? The page table lives in RAM. A CPU register called the **PTBR (page-table base register)** holds its address. When the OS switches from one process to another, it just loads the new process's page-table address into the PTBR. Some systems also have a **PTLR (page-table length register)** holding the size of the page table, so any page number beyond it is rejected right away.

### Key points

| Field | What it's for |
|---|---|
| Frame number | Where the page is in RAM |
| **Valid–invalid bit** | Is this page part of the process (and, with virtual memory, in RAM)? Invalid → trap |
| Protection bits | Read / write / execute allowed? Violation → trap |
| **Dirty (modified) bit** | Page was written to; must be saved to disk before it is removed |
| **Reference (accessed) bit** | Page was used recently; used by page replacement |
| Caching disabled | For memory-mapped I/O pages |

- **PTBR** points to the current page table; on a context switch only the PTBR changes.
- **PTLR** holds the page table's length.

## TLB (Translation Lookaside Buffer)

### What happens

There's a cost hidden in address translation. The page table is in RAM. So to read one byte of data, the CPU first has to read RAM once to get the page-table entry, and then read RAM a second time to get the data itself. Every memory access now costs **two** RAM accesses, which makes the program about twice as slow.

The fix is the **TLB**, a small, very fast memory inside the CPU that keeps a copy of the page-table entries used most recently. Each TLB entry holds a pair: a page number and the frame it's in. Programs tend to use the same few pages again and again, so most of the time the answer is already in the TLB.

Now follow one memory access:

1. The CPU splits the address into page number and offset, as before.
2. It looks for that page number in the TLB. The TLB is **associative memory**: it compares the page number against **all** its entries at the same time, so the search takes one step no matter how many entries there are.
3. **If the page is found (a TLB hit),** the frame number comes straight from the TLB. Only **one** RAM access is needed, for the data.
4. **If the page is not found (a TLB miss),** the CPU reads the page table in RAM to get the frame number, then reads the data. That's **two** RAM accesses. It also copies this entry into the TLB, so the next access to this page will be a hit. If the TLB is full, an old entry is thrown out to make room (by LRU, round robin, or at random). Some entries, such as those for important kernel code, can be **wired down** so that they are never thrown out.

The fraction of accesses that are hits is the **hit ratio**.

### Working out the average access time

Say looking in the TLB takes 10 ns, one RAM access takes 100 ns, and the hit ratio is 90%.

- On a **hit**: look in the TLB (10) + read the data from RAM (100) = **110 ns**.
- On a **miss**: look in the TLB (10) + read the page table from RAM (100) + read the data from RAM (100) = **210 ns**.
- 90% of accesses cost 110 ns and 10% cost 210 ns, so the average, called the **effective access time (EAT)**, is 0.9 × 110 + 0.1 × 210 = 99 + 21 = **120 ns**.

Without a TLB every access would cost 200 ns. With it, the average is 120 ns, only a little worse than the 100 ns of a single RAM access.

Some books leave out the TLB time. Then a hit is 100 ns, a miss is 200 ns, and the answer changes. Always use exactly the numbers the question gives.

### The TLB and context switches

The TLB entries belong to the process that's running. When the OS switches to another process, those entries are wrong for the new process: its page 4 is in a completely different frame. The simple solution is to **flush** (empty) the TLB on every context switch, but then the new process starts with nothing but misses. A better solution: each TLB entry is tagged with an **ASID (address-space identifier)**, which says which process it belongs to. The TLB then only uses entries whose ASID matches the running process, and entries from several processes can stay in the TLB at the same time without a flush.

### TLB reach

The TLB is small, so it can only remember a few pages at a time. **TLB reach** answers this question: how much memory can a program use while every single address it touches is found in the TLB, so there is never a TLB miss?

Start with one TLB entry. One entry remembers where **one page** is: for example, "page 4 of this process is in frame 7." If the page size is 4 KB, then page 4 is a block of 4 KB of memory. Any address inside that block, whether it's the first byte of page 4, the last byte or anything in between, belongs to page 4. So the CPU finds every one of those addresses through this same entry. In other words, **one entry covers 4 KB of memory**.

Now take a TLB with 64 entries. Each entry can remember a different page, so the TLB can remember 64 pages at the same time. Each of those pages is 4 KB, so together they cover 64 pages × 4 KB per page = **256 KB**. That's why the formula multiplies the two numbers:

**TLB reach = number of TLB entries × page size**

What this means in practice: if a program does all its work inside 256 KB of memory (64 pages), then once those 64 pages are loaded into the TLB, every address it uses is a TLB hit. If the program starts using a 65th page, the TLB has no free entry left, so it has to throw out one of the 64 pages it remembers to make room. Then, the next time the program uses the page that was thrown out, it gets a TLB miss and the page table has to be read from RAM again.

Bigger pages make the reach much larger, even though the TLB still has the same number of entries. With 2 MB "huge pages," each entry covers 2 MB instead of 4 KB, so 64 entries cover 64 × 2 MB = **128 MB**. Programs that use a lot of memory, such as databases, get far fewer TLB misses this way. That's one reason huge pages exist.

### Key points

- Without a TLB, every access needs **2 RAM accesses** (page table, then data).
- **TLB:** small, fast, **associative** cache of recent page-table entries; searched in parallel; typically 32 to 1,024 entries.
- **Hit:** 1 RAM access. **Miss:** 2 RAM accesses, and the entry is added to the TLB.
- **EAT = h × (t + m) + (1 − h) × (t + 2m)**. With t = 10, m = 100, h = 0.9 → **120 ns**.
- **Wired-down** entries are never replaced.
- **ASID** tags each entry with its process, so the TLB doesn't need to be flushed on a context switch.
- **TLB reach** = entries × page size, because each entry covers one page. 64 × 4 KB = 256 KB; with 2 MB huge pages, 64 × 2 MB = 128 MB.

## Shared pages

### What happens

Forty users on a server all run the same text editor. The editor's code is 150 KB, and each user also has 50 KB of their own data (the file they are editing). Without sharing, each user's process holds its own copy of everything: 40 × 200 KB = **8,000 KB**.

But the editor's code is **reentrant** (also called **pure code**): it never changes while it runs. All 40 processes are reading exactly the same bytes. So the OS keeps **one** copy of the code in RAM, and in each of the 40 page tables, the code pages point to the same frames. Each user still gets their own private data pages. Now the total is 150 KB of shared code + 40 × 50 KB of data = **2,150 KB**.

This only works because the shared code is never written to. Shared libraries such as the C library (`libc`, note 11's dynamic linking) are shared this way.

### Key points

- **Reentrant (pure) code** never changes, so many processes can share one copy.
- Each process's page table maps the shared pages to the **same frames**; data pages stay private.
- Example: 40 users, 150 KB code, 50 KB data → 2,150 KB shared instead of 8,000 KB.

## Structure of the page table

### What happens

We worked out above that with 32-bit addresses and 4 KB pages, a page table has 2²⁰ entries and takes **4 MB** for each process. That 4 MB would itself have to be one unbroken block of RAM, which is exactly the problem paging was meant to remove. And most of those entries are unused, since a typical process uses only a small part of its address space. There are three ways to deal with this.

**1. Hierarchical (multilevel) paging.** The idea is to page the page table itself. Split the 4 MB page table into 4 KB pieces. Each piece holds 1,024 entries (4 KB ÷ 4 bytes). Now make a small **outer page table** that says where each piece of the page table is. The 32-bit address is then split into three parts instead of two: the first 10 bits (p1) select a row in the outer page table, the next 10 bits (p2) select a row in that piece of the inner page table, and the last 12 bits are the offset as before.

To translate an address, the hardware reads the outer table using p1, which gives it the location of one inner table. It reads that inner table using p2, which gives the frame number. Then it adds the offset. The big saving is that pieces of the inner page table that cover unused memory **don't need to exist at all**. The cost is one extra memory read for each level on a TLB miss. This is also called a **forward-mapped** page table. 64-bit systems need more levels: x86-64 uses **4 levels** for 48-bit addresses, and newer CPUs use 5.

**2. Hashed page table.** Used for address spaces bigger than 32 bits. The page number is put through a **hash function**, which gives a slot number in a table. Different pages can land in the same slot, so each slot holds a **linked list** of entries. Each entry holds a page number, its frame number, and a pointer to the next entry in the list. To translate, the hardware hashes the page number, goes to that slot and walks the list until it finds the matching page number. A variant called the **clustered page table** lets each entry cover several pages.

**3. Inverted page table.** Turn the idea around. Instead of one row per page for every process, keep **one row per frame of RAM**, for the whole system. Each row says which process and which page is in that frame: <process-id, page-number>. If RAM has 1 million frames, the table has 1 million rows, however many processes there are. So memory use drops a lot. The problem is lookup. The hardware knows the process and page number and must find the frame, but the table is ordered by frame, so it would have to search the whole table. To make this fast, a hash table is used (plus the TLB). Another problem: **shared memory is hard**, because each frame's row can name only one process and page. IBM PowerPC and UltraSPARC used inverted page tables.

### Key points

- 32-bit, 4 KB pages → 4 MB page table per process: too big to keep as one block.
- **Two-level paging** (32-bit, 4 KB): p1 10 bits + p2 10 bits + offset 12 bits. Outer table, then inner table, then frame. Unused inner tables don't exist. Called **forward-mapped**. x86-64 uses 4 levels.
- **Hashed page table:** for addresses bigger than 32 bits; hash the page number; collisions are chained in a linked list. Variant: clustered page table.
- **Inverted page table:** one entry per **physical frame**, one table for the whole system; entry = <process-id, page-number>; saves memory, slow to search (use a hash), sharing is hard. IBM PowerPC, UltraSPARC.

## Segmentation

### What happens

Paging cuts a program into equal pieces without caring what is in them. One page might hold the end of a function and the start of some global variables. Programmers don't think of a program that way. They think of it as separate parts: the main code, each function, the global variables, the stack, the heap, and so on. **Segmentation** divides memory into these parts, called **segments**, and each segment can have a different size.

An address is now written as two numbers: <segment number, offset>, meaning "this many bytes from the start of this segment". Each process has a **segment table** with one row per segment. Each row holds the **base** (where the segment starts in RAM) and the **limit** (how long the segment is). A register called the **STBR (segment-table base register)** points to the segment table, and the **STLR (segment-table length register)** holds how many segments the process has.

To translate an address, the hardware does two things: it checks that the offset is **smaller than the limit** of that segment, and if it is, it adds the offset to the **base**. If the offset is too big, the program has gone past the end of the segment, and the hardware **traps** to the OS. This is where the name **segmentation fault** comes from.

Take this segment table:

| Segment | Base | Limit |
|---|---|---|
| 0 | 1400 | 1000 |
| 1 | 6300 | 400 |
| 2 | 4300 | 400 |
| 3 | 3200 | 1100 |
| 4 | 4700 | 1000 |

- Address **(2, 53)**: segment 2 has limit 400, and 53 is less than 400, so it's valid. Physical address = base 4300 + 53 = **4353**.
- Address **(3, 852)**: segment 3 has limit 1100, and 852 is less than 1100, so it's valid. Physical address = 3200 + 852 = **4052**.
- Address **(0, 1222)**: segment 0 has limit 1000, and 1222 is not less than 1000. The address is past the end of segment 0, so the hardware **traps**.

Because each segment is one meaningful part of the program, protection and sharing are natural: the code segment can be marked read-only, and several processes can share the same code segment. Segments are exactly as big as they need to be, so there's **no internal fragmentation**. But segments have different sizes and each one must be one unbroken block, so we're back to holes of the wrong size: **external fragmentation**, the same problem as in note 11.

### Segmentation with paging

To keep the logical view of segmentation without its external fragmentation, some systems combine both. Each segment is itself cut into pages. Translation takes two steps: the segment table finds the segment's page table, and that page table finds the frame. Only the last page of each segment wastes space (internal fragmentation), and there's no external fragmentation. **MULTICS** worked this way, and so did **Intel x86 (32-bit)**: its segmentation unit first turns the address into a **linear address**, and its paging unit then turns that into a physical address. 64-bit x86 has mostly dropped segmentation and uses paging alone.

### Key points

- **Segmentation** divides memory by the programmer's view (code, functions, stack, globals, heap), with **variable** sizes.
- Address = **<segment, offset>**. **Segment table** row = **base + limit**. **STBR** points to the table, **STLR** holds the number of segments.
- If offset < limit: physical = base + offset. Otherwise: **trap** (segmentation fault).
- Advantages: matches the program's structure, easy per-segment protection and sharing, no internal fragmentation.
- Disadvantage: **external fragmentation**.
- **Segmentation with paging:** each segment is paged. MULTICS, Intel x86 (segment → linear address → paging → physical).

## Paging vs segmentation

| | Paging | Segmentation |
|---|---|---|
| Piece size | Fixed (all pages equal) | Variable (each segment its own size) |
| Pieces decided by | Hardware page size | The program's logical parts (code, data, stack) |
| Fragmentation | Internal (last page) | External |
| Each table row holds | Frame number | Base and limit |
| Visible to the programmer | No | Yes |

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
