# Digital Logic & Computer Architecture — MCQ Set 04: CPU, cache, pipelining & parallel architecture

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** What does the Program Counter (PC) hold?
- a) The instruction currently being executed
- b) The address of the next instruction to be fetched
- c) The result of the last ALU operation
- d) The address of the top of the stack

**2.** What does the Stack Pointer (SP) hold?
- a) The address of the next instruction
- b) The result of the last ALU operation
- c) The data just read from memory
- d) The address of the top of the stack

**3.** What does the Memory Address Register (MAR) hold?
- a) The address of the memory location to be read or written
- b) The data to be written to memory
- c) The instruction being decoded
- d) The status flags

**4.** Which register holds the instruction that is currently being decoded?
- a) PC
- b) MDR
- c) IR
- d) SP

**5.** In an instruction such as `MVI A, 25H`, the operand value is written inside the instruction itself. Which addressing mode is this?
- a) Immediate
- b) Direct
- c) Register indirect
- d) Indexed

**6.** Which unit of the CPU decodes instructions and generates the timing and control signals?
- a) ALU
- b) Control unit
- c) Register file
- d) Cache controller

**7.** A byte-addressable processor has a 24-bit address bus. How much memory can it address?
- a) 4 MB
- b) 24 MB
- c) 64 MB
- d) 16 MB

**8.** Which description fits the Intel 8086?
- a) 8-bit data bus, 16-bit address bus, 64 KB memory
- b) 16-bit data bus, 16-bit address bus, 64 KB memory
- c) 16-bit data bus, 20-bit address bus, 1 MB memory
- d) 32-bit data bus, 32-bit address bus, 4 GB memory

**9.** In the fetch phase of the instruction cycle, which micro-operation happens first?
- a) IR ← MDR
- b) PC ← PC + 1
- c) Execute the opcode
- d) MAR ← PC

**10.** In which cache mapping can a memory block be placed in any cache line?
- a) Direct mapping
- b) 2-way set-associative mapping
- c) Fully associative mapping
- d) Paging

**11.** A direct-mapped cache is 64 KB with 16-byte blocks. Addresses are 32 bits and byte-addressable. How many tag bits are there?
- a) 12
- b) 16
- c) 20
- d) 18

**12.** A 4-way set-associative cache is 32 KB with 64-byte blocks. Addresses are 32 bits and byte-addressable. How many set-index bits are there?
- a) 7
- b) 9
- c) 6
- d) 19

**13.** How many index bits does a fully associative cache use?
- a) 4
- b) log₂(number of lines)
- c) 0
- d) The same as the number of offset bits

**14.** Cache hit ratio = 0.95, cache access time = 2 ns, main memory access time = 60 ns. On a miss, the cache is checked first and then main memory is accessed. What is the effective access time?
- a) 4.9 ns
- b) 5.0 ns
- c) 3.0 ns
- d) 5.9 ns

**15.** Cache hit ratio = 0.75, cache access time = 10 ns, main memory access time = 100 ns. Cache and memory are searched in parallel, so a miss costs only the memory time. What is the effective access time?
- a) 35 ns
- b) 27.5 ns
- c) 32.5 ns
- d) 25 ns

**16.** A program makes 2,500 memory references; 2,000 of them are cache hits. What is the hit ratio?
- a) 0.2
- b) 0.25
- c) 0.75
- d) 0.8

**17.** In a write-back cache, when is a line's dirty bit set?
- a) When the cached line has been written to, so the memory copy is stale
- b) When the line is first loaded from memory
- c) When the line is invalidated
- d) On every read miss

**18.** Which statement is true of a write-through cache?
- a) Main memory is updated only when the line is evicted
- b) Every write updates both the cache and main memory
- c) It needs a dirty bit for every line
- d) Writes go to the cache and are never sent to memory

**19.** A loop reads a[0], a[1], a[2], … one after another. Which property makes the cache effective here?
- a) Temporal locality only
- b) Neither kind of locality
- c) Branch prediction
- d) Spatial locality

**20.** A 5-stage pipeline (1 clock cycle per stage, no stalls) executes 100 instructions. What is the speedup over a non-pipelined CPU that takes 5 cycles per instruction?
- a) ≈ 4.81
- b) 5.00
- c) ≈ 4.17
- d) ≈ 1.04

**21.** What is the ideal maximum speedup of a k-stage pipeline?
- a) 1
- b) k/2
- c) k
- d) 2k

**22.** A pipeline does not know which instruction to fetch next until a branch is resolved. What kind of hazard is this?
- a) Control hazard
- b) Structural hazard
- c) Data hazard
- d) WAW hazard

**23.** Operand forwarding (bypassing) in a pipeline mainly reduces stalls caused by:
- a) structural hazards
- b) control hazards
- c) cache misses
- d) data (RAW) hazards

**24.** Which is a characteristic of RISC processors?
- a) Variable-length complex instructions and microprogrammed control
- b) Fixed-length simple instructions, load/store design and many registers
- c) Arithmetic instructions that work directly on memory operands
- d) Very few general-purpose registers

**25.** What defines the Harvard architecture?
- a) A single shared memory for instructions and data
- b) Programs stored on disk instead of memory
- c) Separate memories and buses for instructions and data
- d) No cache memory

**26.** What does DMA (Direct Memory Access) do?
- a) The CPU copies every byte between the device and memory
- b) The CPU repeatedly polls the device status
- c) The device interrupts the CPU for every byte
- d) A controller moves a whole block between the device and memory; the CPU only starts it and gets one interrupt at the end

**27.** Which statement about a non-maskable interrupt (NMI) is correct?
- a) It cannot be disabled by the interrupt-enable flag and is used for critical events such as power failure
- b) It can be ignored by the CPU at any time
- c) It is generated by a software INT instruction only
- d) It has the lowest priority of all interrupts

**28.** A GPU applies the same instruction to thousands of data elements at once. In Flynn's taxonomy, this is:
- a) SISD
- b) SIMD
- c) MISD
- d) MIMD

**29.** A multicore processor runs different threads with different instructions on different data. In Flynn's taxonomy, this is:
- a) SISD
- b) SIMD
- c) MIMD
- d) MISD

**30.** 80% of a program can be parallelised. By Amdahl's law, what is the speedup on 4 processors?
- a) 4.0
- b) 2.5
- c) 3.2
- d) 1.6

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | PC points to the next instruction; it is incremented during fetch |
| 2 | d | SP holds the address of the current top of the stack |
| 3 | a | MAR holds the address; MDR holds the data |
| 4 | c | Fetched instruction goes MDR → IR, then gets decoded |
| 5 | a | Immediate mode: the operand (25H) is part of the instruction |
| 6 | b | The control unit decodes and sequences; the ALU computes |
| 7 | d | 2²⁴ = 16,777,216 bytes = 16 MB |
| 8 | c | 8086: 16-bit data, 20-bit address → 2²⁰ = 1 MB. (a) is the 8085 |
| 9 | d | MAR ← PC; then MDR ← M[MAR], PC ← PC + 1; then IR ← MDR |
| 10 | c | Fully associative: any block → any line, so there is no index field |
| 11 | b | Lines = 64 KB / 16 B = 4096 → index 12; offset log₂16 = 4; tag = 32 − 12 − 4 = 16 |
| 12 | a | Lines = 32 KB / 64 B = 512; sets = 512 / 4 = 128 → index 7 (offset 6, tag 19) |
| 13 | c | Every line is a candidate, so the address splits into tag + offset only |
| 14 | b | Hierarchical formula: 0.95×2 + 0.05×(2 + 60) = 1.9 + 3.1 = 5.0 ns. The parallel formula would give 4.9 — trap |
| 15 | c | Parallel formula: 0.75×10 + 0.25×100 = 7.5 + 25 = 32.5 ns. The hierarchical formula would give 35 — trap |
| 16 | d | 2000 / 2500 = 0.8 |
| 17 | a | Dirty = modified; the line must be written back to memory before it is replaced |
| 18 | b | Write-through keeps memory always up to date, so no dirty bit is needed |
| 19 | d | Neighbouring addresses come into the cache in the same block → spatial locality |
| 20 | a | Pipelined = (k + n − 1) = 5 + 100 − 1 = 104 cycles; non-pipelined = 5 × 100 = 500; 500 / 104 ≈ 4.81 |
| 21 | c | With many instructions, speedup → k (one instruction completes per cycle) |
| 22 | a | Branches cause control hazards; fixed with prediction, delayed branch or flush |
| 23 | d | Forwarding sends an ALU result straight to a dependent instruction before write-back |
| 24 | b | RISC = simple fixed-length instructions, load/store, many registers, hardwired control |
| 25 | c | Harvard separates instruction and data memory, so both can be fetched at once |
| 26 | d | DMA frees the CPU from per-word transfers; one interrupt signals completion |
| 27 | a | NMI cannot be masked; e.g. TRAP on the 8085, used for power failure or memory parity errors |
| 28 | b | Single instruction stream, multiple data streams = SIMD |
| 29 | c | Multiple instruction streams, multiple data streams = MIMD |
| 30 | b | 1 / ((1 − 0.8) + 0.8/4) = 1 / (0.2 + 0.2) = 1 / 0.4 = 2.5 |

</details>
