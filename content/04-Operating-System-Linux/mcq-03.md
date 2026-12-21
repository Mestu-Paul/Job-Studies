# Operating System & Linux — MCQ Set 03: Memory management, virtual memory, I/O & system calls

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** The Translation Look-aside Buffer (TLB) is:
- a) Cache of page-table entries
- b) Cache of recent data words
- c) Page-table base register
- d) Index of the swap area

**2.** A system uses 32-bit virtual addresses and 4 KB pages. How many bits are used for the page offset and the page number, respectively?
- a) 10 and 22
- b) 12 and 20
- c) 20 and 12
- d) 16 and 16

**3.** For the same system (32-bit virtual address, 4 KB pages) with a single-level page table and 4-byte page-table entries, what is the size of one process's page table?
- a) 1 MB
- b) 4 KB
- c) 16 MB
- d) 4 MB

**4.** A computer has 64 MB of physical memory divided into 4 KB frames. How many frames are there?
- a) 16,384
- b) 65,536
- c) 4,096
- d) 1,024

**5.** Page size is 1 KB (1024 bytes). The page table of a process is shown below. What physical address does logical address 2500 (decimal) map to?

```
Page  Frame
 0      3
 1      7
 2      5
 3      1
```

- a) 2500
- b) 5120
- c) 7620
- d) 5572

**6.** A TLB lookup takes 10 ns and a main-memory access takes 100 ns. The TLB hit ratio is 90%, and a single-level page table is used. What is the effective memory access time?
- a) 110 ns
- b) 120 ns
- c) 100 ns
- d) 210 ns

**7.** Using FIFO page replacement with 3 frames (initially empty), how many page faults occur for the reference string below?

```
1, 2, 3, 4, 2, 1, 5, 6, 2, 1, 2, 3
```

- a) 8
- b) 9
- c) 10
- d) 12

**8.** Using LRU page replacement with 3 frames (initially empty), how many page faults occur for this reference string?

```
1, 2, 3, 1, 4, 1, 5, 2, 1, 3
```

- a) 6
- b) 8
- c) 9
- d) 7

**9.** Belady's anomaly — more frames giving more page faults — can occur with which algorithm?
- a) LRU
- b) Optimal
- c) FIFO
- d) LRU and Optimal

**10.** The Optimal page-replacement algorithm is not used in real operating systems because:
- a) Highest fault rate
- b) Needs future references
- c) Shows Belady's anomaly
- d) Needs a dirty bit

**11.** Memory access time is 100 ns, servicing a page fault takes 10 ms, and the page-fault rate is 0.0001 (1 in 10,000 accesses). What is the effective access time, approximately?
- a) ≈ 1.1 µs
- b) 100 ns
- c) ≈ 10 µs
- d) ≈ 10 ms

**12.** With 4 KB (4096-byte) pages, a process needs 10,300 bytes. How much internal fragmentation occurs?
- a) 2108 bytes
- b) 0 bytes
- c) 1988 bytes
- d) 4096 bytes

**13.** Thrashing is most likely to occur when:
- a) Too many processes in RAM
- b) Too few processes in RAM
- c) TLB hit ratio is 99%
- d) Page size is too large

**14.** A page fault occurs when:
- a) Page not in the TLB
- b) Page not in RAM
- c) Page was modified
- d) Page is shared

**15.** Paging eliminates which type of fragmentation?
- a) Internal fragmentation
- b) Both internal and external fragmentation
- c) Neither
- d) External fragmentation

**16.** Which memory-management scheme divides a program into logical units of varying size such as code, data and stack, matching the programmer's view?
- a) Paging
- b) Overlays
- c) Segmentation
- d) Swapping

**17.** Compaction (shuffling memory contents to place all free memory in one block) is a remedy for:
- a) External fragmentation
- b) Internal fragmentation
- c) Thrashing
- d) Belady's anomaly

**18.** The dirty (modify) bit in a page-table entry indicates that:
- a) Page is invalid
- b) Page was modified
- c) Page was referenced
- d) Page is in the TLB

**19.** The main benefit of virtual memory is that:
- a) Run programs larger than RAM
- b) Access faster than RAM
- c) No disk needed
- d) No page faults

**20.** On Linux, the disk area that holds pages moved out of RAM is the swap partition or swap file. The Windows equivalent is:
- a) hiberfil.sys
- b) NTUSER.DAT
- c) bootmgr
- d) pagefile.sys

**21.** DMA (Direct Memory Access) improves performance because:
- a) One interrupt per byte
- b) One interrupt per block
- c) No interrupts at all
- d) CPU copies faster

**22.** The main drawback of polling (programmed I/O) compared with interrupt-driven I/O is that:
- a) Device can't signal
- b) Needs a DMA controller
- c) CPU busy-waits
- d) Fails with keyboards

**23.** When an interrupt occurs, the CPU finds the address of the correct interrupt service routine using the:
- a) Page table
- b) Process Control Block
- c) TLB
- d) Interrupt vector table

**24.** A system call is:
- a) Service request to the kernel
- b) Call between user functions
- c) Command typed in a shell
- d) Signal from an I/O device

**25.** A program copies the contents of one file into another. Which order of system calls is correct?
- a) read → open → write → close
- b) open → read → write → close
- c) open → write → read → close
- d) close → open → read → write

**26.** Which of the following is a C library function rather than a system call?
- a) `write()`
- b) `open()`
- c) `fork()`
- d) `printf()`

**27.** In dual-mode operation, which instruction must be privileged (allowed only in kernel mode)?
- a) Add two registers
- b) Read the time of day
- c) Disable interrupts
- d) Issue a trap (syscall)

**28.** In a tightly coupled multiprocessor system, the processors:
- a) Shared memory, one OS
- b) Private memory, one OS
- c) Shared memory, separate OSes
- d) Private memory, network links

**29.** A group of independent servers, each with its own memory and operating system, cooperating by passing messages over a LAN, forms a:
- a) Tightly coupled system
- b) Symmetric multiprocessor
- c) Loosely coupled (distributed) system
- d) Multicore processor

**30.** Spooling, where output is queued on disk until a slow device is ready, is most commonly used for:
- a) Keyboard input
- b) Printer output
- c) The CPU cache
- d) The page table

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | a | TLB caches recent page-table entries (translations) so most accesses skip the page-table lookup in memory. c is the PTBR; b is the ordinary data cache |
| 2 | b | Offset = log₂(4096) = 12 bits; page number = 32 − 12 = 20 bits |
| 3 | d | 2²⁰ entries × 4 bytes = 4 × 2²⁰ = 4 MB |
| 4 | a | 64 MB / 4 KB = 2²⁶ / 2¹² = 2¹⁴ = 16,384 |
| 5 | d | Page = ⌊2500 / 1024⌋ = 2, offset = 2500 − 2048 = 452. Page 2 → frame 5 → 5 × 1024 + 452 = 5572 |
| 6 | b | EAT = 0.9 × (10 + 100) + 0.1 × (10 + 100 + 100) = 99 + 21 = 120 ns. (110 = formula that ignores TLB time) |
| 7 | c | Frames (oldest first): 1,2,3 (3 faults) → 4 replaces 1 → 2 hit → 1 replaces 2 → 5 replaces 3 → 6 replaces 4 → 2 replaces 1 → 1 replaces 5 → 2 hit → 3 replaces 6. Faults = 12 − 2 hits = 10 |
| 8 | d | 1,2,3 faults; 1 hit; 4 replaces LRU 2; 1 hit; 5 replaces 3; 2 replaces 4; 1 hit; 3 replaces 5. Faults = 10 − 3 hits = 7 (FIFO would give 8, Optimal 6) |
| 9 | c | FIFO is the classic case. LRU and Optimal are stack algorithms and never show the anomaly |
| 10 | b | Optimal replaces the page not used for the longest time in the future — impossible to know, so it is only a benchmark |
| 11 | a | EAT = 0.9999 × 100 + 0.0001 × 10,000,000 ns = 99.99 + 1000 ≈ 1100 ns ≈ 1.1 µs. Even 1 fault in 10,000 makes memory ~11× slower |
| 12 | c | Pages = ⌈10300 / 4096⌉ = 3 → 12,288 bytes. Waste = 12,288 − 10,300 = 1988. (2108 is the part of the last page actually used) |
| 13 | a | Too many processes for the available frames → constant page faults → CPU utilisation collapses. Too few processes gives low CPU use, not thrashing |
| 14 | b | Page fault = valid-invalid bit says the page is not in RAM → trap to OS → load from disk. A TLB miss is not a fault: the page table is just read from memory |
| 15 | d | Any free frame fits any page, so no external fragmentation; the last page of a process still wastes space (internal) |
| 16 | c | Segmentation matches the logical view (variable-size segments, segment table of base + limit) |
| 17 | a | Compaction merges scattered holes; it is needed for variable partitions/segmentation |
| 18 | b | Dirty = modified, so it must be written back to disk before the frame is reused; clean pages can just be discarded. Referenced is the separate reference (use) bit |
| 19 | a | Only the needed pages stay in RAM, so a program's address space can exceed physical memory |
| 20 | d | pagefile.sys is the Windows paging file; hiberfil.sys stores RAM contents for hibernation |
| 21 | b | The DMA controller moves the whole block between device and memory (cycle stealing) and interrupts the CPU once at the end. One interrupt per byte is plain interrupt-driven I/O |
| 22 | c | Polling = busy waiting: CPU loops reading the status register |
| 23 | d | The interrupt number indexes the interrupt vector table, which holds ISR addresses |
| 24 | a | A system call is a controlled entry into the kernel (trap, user → kernel mode) to request an OS service. d describes a hardware interrupt |
| 25 | b | open (source and destination) → read from source → write to destination → close. You must open before reading |
| 26 | d | `printf()` is a stdio library function that eventually calls the `write()` system call |
| 27 | c | Disabling interrupts, setting the timer, I/O and MMU changes are privileged. Reading the clock and issuing a trap are allowed in user mode |
| 28 | a | Tightly coupled = shared memory, common bus/clock, single OS (SMP, multicore). Private memory + network = loosely coupled |
| 29 | c | Own memory + message passing over a network = loosely coupled (distributed systems, clusters) |
| 30 | b | Print jobs are spooled to disk and fed to the printer one by one |

</details>
