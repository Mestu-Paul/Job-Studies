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

## In depth

Each topic below has two parts. **What happens** walks through one concrete situation step by step, so you can see the problem and how it gets solved. **Key points** is the short list to remember for the exam.

### Memory hierarchy

#### What happens

The CPU runs an instruction like `ADD R1, count`. It needs the value of `count`. The fastest place to get it is a **register** inside the CPU itself, but there are only a few dozen registers. If the value isn't there, the CPU looks in the **cache**, a small, very fast memory on the CPU chip (L1 first, then L2, then L3). If it isn't in the cache either, the CPU has to go out to **main memory (RAM)**, which is much bigger but many times slower.

What if the value isn't even in RAM, because the program's data is still in a file on the SSD? The CPU **cannot** read the SSD directly. The OS first has to copy that data from the SSD into RAM, and only then can the CPU use it. That's why everything a program uses has to be brought into RAM first, and why the rest of this note is about how the OS shares that limited RAM between processes.

Each level down the list is bigger and cheaper per byte, but slower. When the power goes off, registers, cache and RAM lose everything. The SSD and HDD keep it.

#### Key points

- Order: registers → cache (L1, L2, L3) → RAM → SSD → HDD → tape/optical.
- Going down: **bigger, cheaper per byte, slower**.
- Registers, cache and RAM are **volatile** (lost on power-off).
- The CPU can access **only registers and RAM directly**. Everything else must be brought into RAM first.

### Address binding

#### What happens

You write `count = count + 1;`. To you, `count` is a name. The CPU doesn't know names. It only understands "read the 4 bytes at address 14346". So somewhere between your source code and the running program, the name `count` has to become a real RAM address. That step is **address binding**.

The compiler does the first part. It doesn't know where in RAM your program will end up, so it records `count` as an **offset** from the start of the program: "`count` is at byte 346 of this program". Now someone has to turn "byte 346 of this program" into a real address like 14346. The question is **when** that happens, and there are three possible answers.

**Option 1: the compiler decides (compile time).** Suppose the compiler is told "this program will always be loaded at address 14000". It can then write 14346 straight into the machine code. This is **absolute code**. It works until the day address 14000 is already in use by another program. Then your program can't be loaded anywhere else, because the address 14346 is baked into its code. The only fix is to **recompile** it for a new address. Old MS-DOS `.COM` programs worked this way.

**Option 2: the loader decides (load time).** Now the compiler leaves everything as offsets: "start + 346". This is **relocatable code**. When you run the program, the **loader** (the part of the OS that copies the program from disk into RAM) looks for free space, say at 14000, puts the program there and goes through the code adding 14000 to every address. So `count` becomes 14346. The program can be loaded anywhere, which is better. But once it's loaded, 14346 is written into its code. Suppose that later the OS wants to move this process to 30000, to make one big free block for another program. It can't, unless it patches every address in the program again.

**Option 3: hardware decides on every access (execution time).** Here the program's addresses are **never changed**. The program always behaves as if it starts at address 0, so it simply asks for address 346. Every time the CPU sends out an address, a piece of hardware called the **MMU (Memory Management Unit)** adds the process's real starting point to it on the fly. If the process is at 14000, the MMU turns 346 into 14346. If the OS later moves the process to 30000, it changes one number in the MMU, and the same 346 now becomes 30346. The program never notices. Every modern OS works this way.

#### Logical and physical addresses

Option 3 means there are two different addresses for the same byte:

- The one the **CPU generates** while running the program (346). This is the **logical** or **virtual** address. Every program's logical addresses start at 0.
- The one the **RAM actually receives** (14346). This is the **physical** address.

With options 1 and 2 there's no translation, so the logical and physical address are the same number. With option 3 they differ, and the MMU translates between them.

#### Relocation and limit registers: the simplest MMU

The simplest MMU holds two numbers for the running process. The OS sets them every time it switches to that process.

- **Relocation (base) register:** where the process starts in RAM, say 14000.
- **Limit register:** how big the process is, say 5000 bytes. So the legal logical addresses are 0 to 4999.

Now follow two memory accesses:

1. The program asks for address **346**. The MMU checks 346 < 5000, so it's legal. It adds 14000 and sends **14346** to RAM.
2. A bug makes the program ask for address **7000**. The MMU checks 7000 < 5000, which is false. It doesn't touch RAM. It raises a **trap** to the OS, and the OS stops the process with an addressing error.

So these two registers do two jobs at once. The relocation register lets the OS **move** the process. The limit register **protects** everyone else's memory: a process can never reach outside its own block.

#### Key points

- **Address binding** = turning names in a program into real RAM addresses.
- **Compile time:** absolute code; must recompile if the location changes (MS-DOS `.COM`).
- **Load time:** relocatable code; the loader fixes the addresses; can't move after loading.
- **Execution time:** the MMU translates on every access; **the process can move**. Used by modern OSes.
- **Logical (virtual)** address = generated by the CPU. **Physical** address = what RAM sees. They are equal under compile-time and load-time binding and different under execution-time binding.
- **Physical = logical + relocation register.** If logical ≥ limit → **trap**.
- Example: relocation 14000, logical 346 → physical **14346**.

### Loading and linking

#### What happens

Your program is `main.c`, and it calls `printf`. You didn't write `printf`. It lives in the C library. Three things happen before the program runs:

1. **Compiling:** `main.c` becomes `main.o`, an **object file**. It contains your code as machine code, but the call to `printf` is left with a blank: "call printf, address unknown".
2. **Linking:** the **linker** joins `main.o` with the library code and fills in that blank. The result is the **executable**.
3. **Loading:** when you run it, the **loader** copies the executable from disk into RAM.

There are two ways to do the linking step.

**Static linking.** The linker copies the machine code of `printf` (and everything else you use from the library) **into** your executable. The executable now contains everything it needs and runs on any machine, even one without the library. But think about what happens when 50 different programs all do this. Each executable carries its own copy of `printf`, so the files are bigger. When all 50 run at once, RAM holds 50 identical copies of `printf`. And if a security bug is found in `printf`, fixing the library file does nothing for these 50 programs. Each one has to be linked again.

**Dynamic linking.** Now the linker does **not** copy `printf` in. In its place it puts a tiny piece of code called a **stub**. You run the program, and the first time it calls `printf`, the stub runs instead. The stub asks: is the C library already in RAM? If not, it gets it loaded. Then it finds where `printf` is inside it and replaces itself with that real address. From the second call on, the program jumps straight to `printf`. Now when 50 programs run, there's **one** copy of the library in RAM, shared by all of them. Fix the bug in the library file, and all 50 programs get the fix the next time they start. These shared files are `.dll` on Windows, `.so` on Linux and `.dylib` on macOS. This needs the **OS's help**, because normally every process's memory is private, and only the OS can let many processes share the same library pages.

#### Dynamic loading

Separate from linking, there's a question about **loading**. Normally the whole program is copied into RAM before it starts. But suppose a program has a large error-reporting module that runs only when something goes wrong. On most runs it's never used, yet it sits in RAM. With **dynamic loading**, each routine stays on disk until the first time it's **called**, and only then is it loaded. The error module costs no RAM unless an error actually happens. The **programmer** designs the program to work this way; the OS doesn't need to do anything special.

#### Overlays

Before virtual memory existed, a program bigger than RAM simply couldn't run. The workaround was **overlays**. The programmer split the program into parts that never run at the same time, for example pass 1 and pass 2 of an assembler. Pass 1 was loaded and ran. When it finished, pass 2 was loaded **over** the same memory. The programmer had to plan and code all of this by hand. Virtual memory made overlays unnecessary.

#### Key points

- Compile → **object file**; link → **executable**; load → into RAM.
- **Static linking:** library code copied into the executable. Bigger files, one copy per program in RAM, must re-link to update. Needs no OS support.
- **Dynamic linking:** linked at run time through a **stub**. One shared copy in RAM, update by replacing the library. **Needs OS support.** Shared libraries: `.dll`, `.so`, `.dylib`.
- **Dynamic loading:** a routine is loaded only when first **called**. Done by the program, no special OS support.
- **Overlays:** keep only the part needed now in RAM; written by the programmer; used before virtual memory.

### Swapping

#### What happens

RAM is full with processes A, B and C. Now process D starts, and there's no room for it. Instead of refusing D, the OS picks a process that isn't doing much right now, say B, and copies **all of B's memory** to a special area on disk called the **backing store**. B's RAM is now free, and D is loaded there. B isn't killed. It's just paused on disk. Later, when there's room again, the OS copies B back into RAM and B continues from exactly where it stopped. Moving B out is **swapping out**. Bringing it back is **swapping in**.

Where does B land when it comes back? With execution-time binding, anywhere that's free: the OS just sets B's relocation register to the new start address. With compile-time or load-time binding, its addresses are fixed in its code, so it has to return to the **same** place it was in before.

**Roll out, roll in** is the same idea used for priority scheduling. A high-priority process arrives and RAM is full, so a low-priority process is **rolled out** to disk to make room. When the high-priority process finishes, the low-priority one is **rolled in** again.

**Why swapping is slow.** Almost all the time goes into copying memory to and from the disk (**transfer time**), so it grows with the size of the process. Say B uses 100 MB and the disk transfers 50 MB per second. Swapping B out takes 100 / 50 = 2 seconds. Bringing it back takes another 2 seconds. That's **4 seconds** during which B can't run, and for a CPU that's an extremely long time.

There's also one process the OS must **not** swap out: one that is waiting for a disk read into its own memory. If the OS swaps it out and gives that RAM to D, the disk data will arrive in D's memory.

**Swapping today.** Because moving whole processes is so slow, modern systems don't do it. They move only small fixed-size pieces of a process (**pages**) that haven't been used recently. That's **paging** ([note 13](13-virtual-memory.md)). Linux still calls the disk area **swap space**. Phones (iOS, Android) usually don't swap at all, because flash storage is limited and wears out with heavy writing. When memory runs low, the OS asks apps to free memory, and if that isn't enough, it **terminates** background apps. They save their state and restart when you open them again.

#### Key points

- **Swapping:** a whole process is moved from RAM to the **backing store** (disk) and back later.
- **Roll out, roll in:** a low-priority process is swapped out to make room for a high-priority one.
- Swap time is mostly **transfer time**, proportional to process size. 100 MB at 50 MB/s → 2 s out + 2 s in = **4 s**.
- Execution-time binding lets the process come back to a different place in RAM.
- Don't swap out a process with pending I/O into its memory.
- Modern systems swap **pages**, not whole processes. Mobile OSes usually don't swap; they kill background apps.

### Contiguous memory allocation

#### What happens

"Contiguous" means each process gets **one unbroken block** of RAM. The OS sits in one part of memory (usually low memory, where the interrupt vector is), and the rest is for user processes. The question is how to divide that user part.

**Fixed partitions (MFT).** Before any process arrives, the OS cuts the user memory into fixed pieces, say four partitions of 5 MB each. Each partition holds exactly one process. A 3 MB process arrives and gets a 5 MB partition. The 2 MB left over inside that partition belongs to this process now, so no one else can use it, even though this process never touches it. That's **internal fragmentation**: waste **inside** an allocated block. Now a 6 MB process arrives. No partition is that big, so it can't run at all, even if the whole of RAM is empty. And at most four processes can be in memory at once, because there are four partitions. That number is the **degree of multiprogramming**.

**Variable partitions (MVT).** Now the OS doesn't cut anything in advance. A 3 MB process gets exactly 3 MB, a 6 MB process gets exactly 6 MB. No waste inside the blocks. Over time, processes finish and leave free gaps behind. These gaps are called **holes**. When two holes are next to each other, the OS **merges** them into one bigger hole. Follow this sequence with 20 MB of user memory:

1. A (5 MB), B (5 MB), C (5 MB), D (5 MB) arrive. Memory is full: A B C D.
2. B and D finish. Memory is: A, hole 5 MB, C, hole 5 MB.
3. E arrives, needing 8 MB.

There's 10 MB free in total, more than E needs. But it's split into two 5 MB holes that aren't next to each other, and E needs one unbroken block. So **E can't be loaded**. That's **external fragmentation**: enough free memory in total, but split into pieces that are too small, **outside** any allocated block.

#### Choosing a hole

When a process arrives and there are several holes big enough, which one should it get? Say the holes are 150, 400, 250 and 350, and a 220 process arrives.

- **First fit:** take the first hole that's big enough, scanning from the start → **400**. Fast, because the search stops early.
- **Next fit:** like first fit, but start scanning from where the **last** search stopped, not from the beginning.
- **Best fit:** take the **smallest** hole that's big enough → **250**. Leaves the smallest leftover (30), but must check every hole.
- **Worst fit:** take the **largest** hole → **400**. The idea is that the big leftover (180) is still useful. In practice it works worst.

Simulations show that first fit and best fit both beat worst fit, and that first fit is usually the fastest. Even so, with first fit, for every N allocated blocks about another 0.5 N blocks are lost to fragmentation. That means up to **one third of memory** can be unusable. This is the **50-percent rule**.

#### Fixing external fragmentation

Back to step 3 above: two 5 MB holes, and E needs 8 MB. There are two ways out.

- **Compaction:** move C down so it sits right after A. Now the two holes join into one 10 MB hole at the end, and E fits. But moving C means changing where it lives, which only works with **execution-time binding** (just update C's relocation register). And copying megabytes of memory around takes time.
- **Stop requiring one unbroken block:** let a process's memory be split into pieces placed in different holes. That's **paging** and **segmentation** ([note 12](12-paging-tlb.md)).

#### Key points

- **Contiguous allocation:** each process gets one unbroken block.
- **MFT (fixed partitions):** **internal fragmentation**; a process bigger than the largest partition can't run; degree of multiprogramming = number of partitions.
- **MVT (variable partitions):** exact sizes, free gaps are **holes**, neighboring holes are merged; causes **external fragmentation**.
- Placement: **first fit** (first big enough, fastest), **next fit** (first fit from the last position), **best fit** (smallest big enough), **worst fit** (largest). First and best beat worst.
- **50-percent rule:** first fit, N allocated → 0.5 N lost → **1/3 of memory** unusable.
- Fix external fragmentation: **compaction** (needs execution-time binding, expensive) or **paging / segmentation**.

### Kernel memory allocation

#### What happens

User processes get memory in pages through paging. The **kernel** itself also needs memory all the time, and its needs are different. Every time a process is created, the kernel needs a few hundred bytes for its PCB. Every time a file is opened, it needs memory for an inode. These requests are small, of many different sizes, and happen thousands of times a second. Some hardware devices also need memory that is **physically contiguous**, one unbroken block of real RAM. If the kernel handed out a full page for every small request, it would waste most of it. So the kernel uses two special allocators.

**Buddy system.** The kernel starts with one big free block, say 256 KB, and it only ever hands out blocks whose size is a **power of 2** (4, 8, 16, 32, 64… KB). Follow a request for **21 KB**:

1. Round 21 KB up to the next power of 2: **32 KB**.
2. The only free block is 256 KB, too big. Split it into two halves of 128 KB. These two halves are **buddies** of each other.
3. 128 KB is still too big. Split one of them into two 64 KB buddies.
4. Split one 64 KB block into two 32 KB buddies.
5. 32 KB is the right size. Give one 32 KB block to the request.

The request asked for 21 KB but got 32 KB, so 32 − 21 = **11 KB** is wasted inside the block. That's **internal fragmentation**. It can be much worse: a 33 KB request is rounded up to 64 KB, wasting almost half.

Now the 21 KB is freed. The kernel looks at that block's buddy, the other 32 KB half. If the buddy is also free, the two are joined back into a 64 KB block. If that block's 64 KB buddy is free too, they join into 128 KB, and so on up. This joining is called **coalescing**, and it's fast, because each block has exactly one buddy, so the kernel knows exactly where to look.

**Slab allocation.** The buddy system still wastes space by rounding up. Slab allocation avoids that by using the fact that the kernel keeps asking for the **same kinds of objects** over and over: PCBs, inodes, semaphores. So for each kind of object, the kernel keeps a **cache**. A cache is made of one or more **slabs**, and a slab is one or more physically contiguous pages, cut into objects of exactly that type's size.

Follow a process being created. The kernel needs a PCB. It goes to the PCB cache, finds an object marked **free**, marks it **used**, and hands it over. Nothing has to be split or rounded, because every object in that cache is already exactly the size of a PCB. When the process ends, the kernel marks that PCB object **free** again. It doesn't give the memory back; it keeps it ready for the next process. If every object in the cache is in use, the kernel adds a new slab to the cache.

So slab allocation has **no fragmentation** (every object is exactly the right size) and is **very fast** (objects are already prepared, so allocating is just taking a free one). Linux uses it (first SLAB, now SLUB), and so does Solaris.

#### Key points

- The kernel needs many small objects of different sizes, and some hardware needs **physically contiguous** memory.
- **Buddy system:** sizes are **powers of 2**, a request is rounded up; blocks are split in halves (**buddies**); a free block is **coalesced** with its free buddy (fast).
  - Example: 256 KB, request 21 KB → 256 → 128 → 64 → **32 KB** given, internal fragmentation **11 KB**.
  - Drawback: **internal fragmentation** (33 KB → 64 KB).
- **Slab allocation:** one **cache** per object type (PCB, inode, semaphore); cache = one or more **slabs**; slab = one or more contiguous pages of ready-made objects marked free or used.
  - **No fragmentation, very fast.** Used by Linux (SLAB, then SLUB) and Solaris.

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
| Swapping | Whole process moved between memory and disk (backing store); roll out / roll in for priority |
| Address binding | Compile time (absolute code), load time (relocatable code), **execution time (MMU, process can move)** |
| Relocation register | Physical = logical + relocation; limit register checks logical < limit |
| Dynamic loading / linking | Load routine when called / link library at run time via stub (.dll, .so) |
| MFT / MVT | Fixed partitions → internal fragmentation; variable partitions → external fragmentation |
| Next fit | First fit starting from the last allocation point |
| 50-percent rule | First fit: N allocated blocks → 0.5 N lost → 1/3 of memory unusable |
| Buddy system | Power-of-2 blocks, split and coalesce; internal fragmentation |
| Slab allocation | Per-object-type caches of pre-made objects; no fragmentation; Linux kernel |

## Self-check (without looking)

- [ ] What is the difference between internal and external fragmentation?
- [ ] What does best fit do?
- [ ] What is compaction? Which kind of address binding does it need?
- [ ] Name the 3 times address binding can happen. Which one lets a process move in memory?
- [ ] Relocation register 14000, logical address 346. Physical address? (14346)
- [ ] Static vs dynamic linking: one advantage of dynamic linking.
- [ ] MFT vs MVT: which fragmentation does each cause?
- [ ] Buddy system: a 256 KB block, request 21 KB. Block size given and internal fragmentation? (32 KB, 11 KB)
- [ ] What is the 50-percent rule?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 17
- [ ] Written: [written-01](../written-01.md) Q10
- [ ] MCQ: [set 5](../mcq-05.md) question 19–21

---

[← Banker's Algorithm](10-bankers-algorithm.md) · [Index](../README.md) · [Paging, Address Translation, TLB →](12-paging-tlb.md)
