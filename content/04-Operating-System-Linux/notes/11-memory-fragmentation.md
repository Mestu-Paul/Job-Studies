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

### Memory hierarchy

Registers → cache (L1, L2, L3) → main memory (RAM) → SSD → HDD → tape/optical. Going down: **bigger, cheaper per byte, slower**. Registers, cache and RAM are **volatile** (lost on power-off). The CPU can access only registers and main memory directly; everything else must be brought into RAM first.

### Address binding

#### The problem

When you write a program you use **names**: `count = count + 1`. The CPU doesn't know names. It only reads and writes **memory addresses**, like "the 4 bytes at address 14346". So at some point every name has to be turned into a real address. That step is called **address binding**.

It happens in stages:

1. In the **source code**, addresses are **symbolic**: `count`, `main`, `printf`.
2. The **compiler** turns each name into a **relocatable** address: an offset from the start of the program, such as "`count` is at byte 346 of this program". It doesn't yet know where in RAM the program will sit.
3. Somebody turns that offset into an **absolute** address in RAM, such as 14346.

The key question is **when** step 3 happens, because that decides whether the program can be moved in RAM after it starts.

#### The three times binding can happen

**1. Compile time**
- The compiler already knows where in RAM the program will be loaded (say, address 0x100).
- So it writes final, real addresses directly into the machine code. This is **absolute code**.
- Example: MS-DOS `.COM` files were always loaded at offset 0x100.
- Problem: if that area of RAM is busy, the program can't be loaded anywhere else. You must **recompile** it for a new address.

**2. Load time**
- The compiler doesn't know the final location, so it produces **relocatable code**: every address is written as "start + offset".
- When the **loader** puts the program into RAM (say, starting at 14000), it goes through the code and adds 14000 to every address.
- Better than compile time: the program can be loaded anywhere.
- Problem: once loaded, the addresses are fixed in the code. If the OS wants to move the process to another part of RAM (to make room, or after swapping it out), it can't, without patching every address again.

**3. Execution (run) time** — what modern OSes use
- The program's addresses are **never** rewritten. The program always thinks it starts at address 0.
- Every time the CPU touches memory, a piece of hardware called the **MMU (Memory Management Unit)** translates the address on the fly.
- To move the process, the OS just copies it somewhere else and changes one number in the MMU. The program doesn't notice.
- This needs hardware support (the MMU), which every modern CPU has.

| When | Who sets the real address | Can the process move after loading? |
|---|---|---|
| Compile time | Compiler (absolute code) | No; recompile to change location |
| Load time | Loader (relocatable code) | No; fixed once loaded |
| **Execution time** | **MMU hardware, on every access** | **Yes** |

#### Logical vs physical address

Because of run-time binding, there are two kinds of address:

- **Logical (virtual) address:** the address the **CPU generates** while running the program. It's what the program "sees". For every program it starts at 0.
- **Physical address:** the real location in **RAM** that the memory chip receives.

The MMU sits between them: CPU → logical address → **MMU** → physical address → RAM.

- With compile-time and load-time binding there's no translation, so **logical = physical**.
- With execution-time binding they are **different**, and that's the whole point.
- **Logical address space** = the set of all logical addresses a program can use. **Physical address space** = the set of real RAM addresses those map to.

#### The simplest MMU: relocation and limit registers

The simplest MMU has two registers, loaded by the OS each time it switches to a process:

- **Relocation (base) register:** where this process actually starts in RAM.
- **Limit register:** how big this process is, the largest legal logical address + 1.

On every memory access the MMU does:

```
if (logical address >= limit)  -> trap to OS (addressing error, process is killed)
else  physical address = logical address + relocation register
```

Example: the process was loaded at 14000 and is 5000 bytes long, so relocation = 14000 and limit = 5000.
- CPU asks for logical address **346** → 346 < 5000, OK → physical = 14000 + 346 = **14346**.
- CPU asks for logical address **7000** → 7000 ≥ 5000 → **trap**. The process tried to touch memory that isn't its own.

This gives two things at once:
- **Relocation:** to move the process to 30000, the OS copies it and sets relocation = 30000. Address 346 now maps to 30346 with no change to the program.
- **Protection:** a process can never reach another process's memory or the OS's memory, because the limit check blocks it.

### Loading and linking

#### First, the terms

- **Compiling** turns your source file into an **object file** (machine code with some names still unresolved, such as "call `printf`, address unknown").
- **Linking** joins your object files with **library** code (such as the C library that contains `printf`) and fills in those missing addresses. The result is an **executable**.
- **Loading** copies the executable from disk into RAM so it can run.

The question in each case: does all of it have to happen up front, for the whole program?

#### Dynamic loading

- Normally the whole program is loaded into RAM before it starts.
- With **dynamic loading**, a routine stays on disk until the moment it is first **called**. Then it is loaded and run.
- Why: large parts of most programs are rarely used, such as error handlers or rare features. With dynamic loading they never take RAM unless needed.
- It's done by the **program itself** (the programmer designs it that way). The OS only provides library calls to help; no special OS support is required.

#### Static linking

- The linker **copies** the library code (for example `printf`) **into** the executable at build time.
- Result: the executable is self-contained and runs without the library being installed.
- Downsides:
  - **Bigger files.** Every program carries its own copy of `printf`.
  - **Wasted RAM.** If 50 running programs use `printf`, RAM holds 50 copies.
  - **Updates are hard.** If a bug is fixed in the library, every program must be re-linked to get the fix.

#### Dynamic linking

- Linking is **postponed until run time**.
- The executable doesn't contain the library code. In its place is a small piece of code called a **stub**.
- The first time the program calls `printf`, the stub runs. It checks whether the library is already in RAM (loading it if not), finds `printf` there, and replaces itself with the real address. Later calls go straight to `printf`.
- Only **one copy** of the library is in RAM, **shared** by every program that uses it. These are **shared libraries**: `.dll` on Windows, `.so` on Linux, `.dylib` on macOS.
- Updating the library file updates every program that uses it, without rebuilding them.
- It **needs OS help**: each process has its own protected memory, so only the OS can let several processes share the same library pages.

| | Static linking | Dynamic linking |
|---|---|---|
| Library code is in | The executable | A separate shared file (.dll / .so) |
| Executable size | Large | Small |
| Copies in RAM | One per program | One, shared |
| Library update | Re-link every program | Replace the library file |
| Needs OS support | No | Yes |

#### Overlays

- An old technique from before virtual memory, for running a program **bigger than RAM**.
- The programmer splits the program into parts that are never needed at the same time (for example, pass 1 and pass 2 of an assembler). Only the part needed now is in RAM; when it's done, the next part is loaded **over** it.
- All of this is written **by the programmer**, by hand, which is hard and error-prone. Virtual memory made overlays unnecessary.

### Swapping

#### What it is

- RAM is limited. Sometimes there are more processes than fit.
- **Swapping** moves a whole process **out of RAM to disk** (the **backing store**, a fast disk area set aside for this), and later brings it **back into RAM** to continue from where it stopped.
- This lets the total memory of all processes be bigger than the physical RAM.
- With **execution-time binding**, the process can come back to a **different** place in RAM, since only the relocation register needs to change. With compile-time or load-time binding it must return to the **same** place.

#### Roll out, roll in

- A swapping policy used with **priority scheduling**.
- When a high-priority process arrives and there's no free RAM, a **low-priority process is swapped out** (rolled out) to make room.
- When the high-priority process finishes, the low-priority one is **swapped back in** (rolled in) and continues.

#### Why swapping is slow

- Most of the time goes into **transfer time**: copying the process's memory to and from disk. It grows with the size of the process.
- Example: a 100 MB process, disk transfer rate 50 MB/s.
  - Swap out: 100 / 50 = 2 s
  - Swap in: 100 / 50 = 2 s
  - Total = **4 s**, during which that process can't run. For a CPU, that's an extremely long time.
- Also, a process waiting for I/O into its own memory buffer can't safely be swapped out, because the data would land in memory that now belongs to someone else.

#### Swapping today

- Modern systems don't swap **whole** processes. They swap small fixed-size pieces called **pages**, and only the pages that aren't being used (**paging**, [note 13](13-virtual-memory.md)). That's much faster than moving 100 MB at once.
- On Linux the disk area used for this is still called **swap space** (a swap partition or swap file).
- **Mobile OSes (iOS, Android) usually don't swap at all.** Flash storage wears out with many writes and has limited space. When memory runs low, the OS asks apps to free memory, and if that isn't enough it **terminates** background apps (they save their state and restart later).

### Contiguous memory allocation

Each process is in **one continuous block**. Memory is split into the OS part (usually low memory, with the interrupt vector) and the user part.

**Fixed (static) partitioning — MFT (multiprogramming with a fixed number of tasks)**
- Memory is divided into partitions of fixed size before any process arrives; each partition holds exactly one process.
- Degree of multiprogramming = number of partitions.
- Problems: **internal fragmentation** (a 3 MB process in a 5 MB partition wastes 2 MB) and a process bigger than the largest partition can't run.

**Variable (dynamic) partitioning — MVT (multiprogramming with a variable number of tasks)**
- Each process gets exactly the memory it needs. The OS keeps a list of free blocks, called **holes**.
- When a process ends, its block becomes a hole; adjacent holes are **merged** (coalesced).
- No internal fragmentation, but **external fragmentation**: enough total free memory, but not in one block.

**Placement strategies:** first fit, **next fit** (like first fit, but starts searching from where the last search ended), best fit, worst fit.
- Simulations: **first fit and best fit beat worst fit** in time and memory use; first fit is generally **fastest**.
- **50-percent rule:** with first fit, for N allocated blocks about 0.5 N more blocks are lost to fragmentation, so **one third of memory may be unusable**.

**Fixing external fragmentation:**
- **Compaction:** move processes so all free memory forms one big block. Possible only with **execution-time (dynamic) relocation**, and it is expensive.
- **Non-contiguous allocation:** let a process's memory be scattered → **paging** and **segmentation** ([note 12](12-paging-tlb.md)).

### Kernel memory allocation

The kernel needs memory for structures of many different sizes, and some hardware needs physically contiguous memory, so it uses special allocators:

**Buddy system**
- Memory is allocated in blocks whose sizes are **powers of 2**. A request is rounded up to the next power of 2.
- A block too large is split into two equal halves (**buddies**) until the right size is reached.
- When a block is freed and its buddy is also free, they are **coalesced** back into one larger block (fast).
- Example: 256 KB free, request 21 KB → split 256 → 128 + 128 → 64 + 64 → 32 + 32 → give a **32 KB** block. Internal fragmentation = 32 − 21 = **11 KB**.
- Drawback: **internal fragmentation** (a 33 KB request gets 64 KB, wasting almost half).

**Slab allocation**
- A **slab** is one or more physically contiguous pages; a **cache** is one or more slabs. There's a separate cache for each kernel data structure type (one for PCBs, one for inodes, one for semaphores…).
- Each cache is filled with **objects** of that type, marked free or used. Allocating = taking a free object; freeing = marking it free again.
- **No fragmentation** (objects are exactly the right size) and very fast, since objects are pre-created. Used by Linux (SLAB, then SLUB) and Solaris.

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
