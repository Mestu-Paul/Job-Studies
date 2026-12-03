# Digital Logic & Computer Architecture — Notes

## What recent exams ask

- Number-system conversions: hex → octal, binary → hex, decimal → binary/hex, dotted IPv4 octets → binary.
- Signed numbers: value of an 8-bit two's-complement pattern, two's complement of a hex value, overflow when adding two signed 8-bit numbers.
- Logical vs arithmetic shift of a register value given in hex.
- BCD and Gray code conversions.
- Gates: universal gates (NAND/NOR), XOR/XNOR truth behaviour, minimum number of NAND/NOR gates to build AND/OR/NOT/XOR.
- Boolean simplification (absorption, consensus, De Morgan) and K-map grouping.
- Half/full adder outputs, combinational vs sequential, MUX/DEMUX/decoder/encoder sizes.
- Latch vs flip-flop, edge triggering, next state of SR/JK/D/T, counters (mod-N, number of flip-flops).
- Memory hierarchy order by speed/cost/size, volatile vs non-volatile, SRAM vs DRAM, flash/SSD behaviour (block erase, wear, garbage collection), where BIOS/firmware lives.
- Cache: direct / fully associative / set-associative mapping, tag-index-offset bit counts, hit ratio and effective access time, dirty bit, write-through vs write-back, locality.
- CPU: role of PC, IR, MAR, MDR, SP, accumulator, flags; ALU vs control unit; fetch-decode-execute; pipelining speedup and hazards; RISC vs CISC; Von Neumann vs Harvard; DMA; interrupts.
- Address bus width → addressable memory; 8085 vs 8086 facts; Flynn's taxonomy (SISD/SIMD/MISD/MIMD).

---

## 1. Number systems

| Base | Digits | Group size vs binary |
|---|---|---|
| Binary (2) | 0–1 | — |
| Octal (8) | 0–7 | 3 bits |
| Decimal (10) | 0–9 | — |
| Hex (16) | 0–9, A–F | 4 bits |

**Hex ↔ binary table (memorise)**

| Hex | Bin | Hex | Bin |
|---|---|---|---|
| 0 | 0000 | 8 | 1000 |
| 1 | 0001 | 9 | 1001 |
| 2 | 0010 | A | 1010 |
| 3 | 0011 | B | 1011 |
| 4 | 0100 | C | 1100 |
| 5 | 0101 | D | 1101 |
| 6 | 0110 | E | 1110 |
| 7 | 0111 | F | 1111 |

**Methods**
- Hex → octal: hex → binary (4-bit groups) → regroup in 3 bits **from the right** → octal. Example: 3C9₁₆ = 0011 1100 1001 = 001 111 001 001 = 1711₈.
- Binary → hex: group 4 from the right, pad left with zeros. 1011011₂ = 0101 1011 = 5B₁₆.
- Decimal → binary: repeated ÷2, read remainders bottom-up. Or subtract powers of 2 (128, 64, 32, 16, 8, 4, 2, 1).
- Fraction → binary: repeated ×2, read integer parts top-down. 0.625 = 0.101₂.
- IPv4 octet → binary: each octet is 8 bits. 172 = 10101100, 10 = 00001010, 255 = 11111111.
- Powers of 2: 2¹⁰ = 1024 (K), 2¹⁶ = 65,536 (64 K), 2²⁰ = 1 M, 2³⁰ = 1 G, 2³² = 4 G.

**Remember**
- n bits → 2ⁿ distinct values; unsigned range 0 … 2ⁿ − 1.
- Largest 8-bit unsigned = 255 = FF₁₆ = 377₈.
- 1 hex digit = 1 nibble = 4 bits; 2 hex digits = 1 byte.

## 2. Signed numbers

| Representation | 8-bit range | Zeros | Negate |
|---|---|---|---|
| Sign-magnitude | −127 … +127 | two (+0, −0) | flip sign bit |
| One's complement | −127 … +127 | two | invert all bits |
| Two's complement | **−128 … +127** | one | invert all bits + 1 |

- n-bit two's complement range: −2ⁿ⁻¹ … 2ⁿ⁻¹ − 1.
- Reading a negative pattern: MSB = 1 → invert + 1 → magnitude. 11111010 → 00000110 = 6 → value −6. Shortcut: value = (unsigned) − 256. 11111010 = 250 − 256 = −6.
- Two's complement of a hex byte: 100₁₆ − value. Two's complement of 3A = 100 − 3A = C6. Check: 3A + C6 = 100 (carry out discarded) ✓. One's complement of a hex digit = F − digit.
- **Overflow (signed)**: happens only when both operands have the same sign and the result has the other sign. Equivalent: carry into MSB ≠ carry out of MSB. Adding numbers of opposite sign can never overflow.
- **Carry ≠ overflow**: carry flag is about unsigned results; overflow flag is about signed results.
- Sign extension: copy the MSB leftwards (8-bit 1110 0001 → 16-bit 1111 1111 1110 0001).

## 3. Shifts

| Shift | Fills with | Meaning |
|---|---|---|
| Logical left (SHL) | 0 on right | × 2 (unsigned) |
| Arithmetic left (SAL) | 0 on right | same bits as SHL |
| Logical right (SHR) | **0** on left | ÷ 2 unsigned |
| Arithmetic right (SAR) | **copy of sign bit** on left | ÷ 2 signed (rounds toward −∞) |
| Rotate | bit that falls out re-enters other end | no loss of bits |

- Example: 0xB4 = 1011 0100. SHR 1 → 0101 1010 = 0x5A. SAR 1 → 1101 1010 = 0xDA.
- Trap: only right shifts differ between logical and arithmetic.

## 4. Codes

| Code | Key fact |
|---|---|
| BCD (8421) | each decimal digit → its own 4 bits; 1010–1111 invalid. 59 = 0101 1001 |
| Excess-3 | BCD + 3 per digit; self-complementing |
| Gray | consecutive values differ in **one bit**; used in encoders, K-map ordering |
| ASCII | 7-bit (128 chars); 'A' = 65, 'a' = 97, '0' = 48 |
| Unicode / UTF-8 | variable 1–4 bytes; ASCII-compatible |
| Parity | even/odd parity detects single-bit errors, cannot correct |
| Hamming (7,4) | distance 3: corrects any 1-bit error (or detects 2-bit errors) |

- Binary → Gray: G(MSB) = B(MSB); Gᵢ = Bᵢ XOR Bᵢ₊₁ (XOR each bit with the bit to its left). 1011 → 1110.
- Gray → binary: B(MSB) = G(MSB); Bᵢ = Bᵢ₊₁ XOR Gᵢ (running XOR from left). 1101 → 1001.

## 5. Gates

| Gate | Output is 1 when | Expression |
|---|---|---|
| AND | all inputs 1 | AB |
| OR | any input 1 | A + B |
| NOT | input 0 | A' |
| NAND | not all inputs 1 (any input 0) | (AB)' |
| NOR | all inputs 0 | (A + B)' |
| XOR | inputs differ (odd number of 1s) | A'B + AB' |
| XNOR | inputs equal (even number of 1s) | AB + A'B' |

**Universal gates**: NAND and NOR can each build every other gate.

| Build | Min NAND gates | Min NOR gates |
|---|---|---|
| NOT | 1 | 1 |
| AND | 2 | 3 |
| OR | 3 | 2 |
| XOR | 4 | 5 |
| XNOR | 5 | 4 |

- Remember the mirror: NAND is cheap for AND (2), NOR is cheap for OR (2).
- XOR uses: parity generator, comparator (equality), half-adder sum, controlled inverter (A XOR 1 = A').
- A XOR 0 = A; A XOR A = 0; A XOR 1 = A'.

## 6. Boolean algebra

| Law | Form |
|---|---|
| Identity | A + 0 = A; A·1 = A |
| Null | A + 1 = 1; A·0 = 0 |
| Idempotent | A + A = A; A·A = A |
| Complement | A + A' = 1; A·A' = 0 |
| Absorption | A + AB = A; A(A + B) = A |
| Redundant literal | A + A'B = A + B; A(A' + B) = AB |
| Consensus | AB + A'C + BC = AB + A'C |
| De Morgan | (AB)' = A' + B'; (A + B)' = A'B' |
| Distributive (OR over AND) | A + BC = (A + B)(A + C) |

- Worked: XY + XY' + X'Y = X(Y + Y') + X'Y = X + X'Y = X + Y.
- Worked: B'(A + A'B) = B'(A + B) = AB' + BB' = AB'.
- SOP = sum of minterms (Σm); POS = product of maxterms (ΠM). n variables → 2ⁿ minterms.
- Duality: swap AND↔OR and 0↔1.

**K-maps**
- Cell order follows Gray code: 00, 01, 11, 10.
- Group sizes must be powers of 2 (1, 2, 4, 8). Larger groups → fewer literals. A group of 2ᵏ cells removes k variables.
- Edges wrap around; the four corners of a 4-variable map form one group.
- Don't-cares (X) may be used as 1 or 0, whichever helps.

## 7. Combinational circuits

| Circuit | Inputs → outputs | Note |
|---|---|---|
| Half adder | A, B → S, C | S = A XOR B; C = AB |
| Full adder | A, B, Cin → S, Cout | S = A XOR B XOR Cin; Cout = AB + Cin(A XOR B) |
| Half subtractor | A, B → D, Bo | D = A XOR B; Bo = A'B |
| Multiplexer (MUX) | 2ⁿ data + n select → 1 | "many to one", data selector |
| Demultiplexer | 1 + n select → 2ⁿ | "one to many" |
| Decoder | n → 2ⁿ | exactly one output active; address decoding |
| Encoder | 2ⁿ → n | priority encoder handles multiple active inputs |
| Comparator | A, B → <, =, > | equality uses XNOR |

- Full adder = 2 half adders + 1 OR gate.
- n-bit ripple-carry adder = n full adders; carry-lookahead removes ripple delay.
- A 2ⁿ:1 MUX can implement any n-variable function directly.
- Full adder truth: S = 1 when an odd number of inputs are 1; Cout = 1 when two or more inputs are 1.

**Combinational vs sequential**

| Combinational | Sequential |
|---|---|
| Output depends only on present inputs | Output depends on present inputs + stored state |
| No memory, no clock | Has memory (flip-flops), usually clocked |
| Adder, MUX, decoder, encoder, comparator | Flip-flop, register, counter, shift register, FSM |

## 8. Latches, flip-flops, counters

- **Latch**: level-sensitive (transparent while enable is active). **Flip-flop**: edge-triggered (samples on the clock edge). Both store 1 bit.
- SR latch from NOR: S = R = 1 is forbidden (invalid). From NAND (active-low): S' = R' = 0 is forbidden.

| FF | Inputs → Q(next) |
|---|---|
| SR | 00 hold, 01 reset (0), 10 set (1), 11 invalid |
| JK | 00 hold, 01 reset, 10 set, **11 toggle** |
| D | Q(next) = D |
| T | T = 0 hold, T = 1 toggle; Q(next) = T XOR Q |

- Characteristic equations: JK: Q⁺ = JQ' + K'Q. SR: Q⁺ = S + R'Q (with SR = 0). D: Q⁺ = D. T: Q⁺ = T ⊕ Q.
- JK with J = K tied together = T flip-flop. JK with K = J' = D flip-flop.
- Race-around: JK level-triggered with J = K = 1 and long clock pulse; fixed by master-slave or edge triggering.
- Registers: n flip-flops store n bits. Shift register types: SISO, SIPO, PISO, PIPO.

| Counter | Fact |
|---|---|
| Ripple (asynchronous) | each FF clocked by previous FF output; slower, propagation delay adds |
| Synchronous | all FFs share the clock |
| n flip-flops | max mod 2ⁿ (counts 0 … 2ⁿ − 1) |
| Mod-N | needs ⌈log₂N⌉ flip-flops (mod-10 → 4) |
| Ring counter (n FF) | mod n |
| Johnson / twisted-ring (n FF) | mod 2n |

- Each T flip-flop in a ripple chain divides the frequency by 2: n stages → f / 2ⁿ.

## 9. Memory

**Hierarchy** (fastest, smallest, costliest per bit at top):

Registers → L1 cache → L2 → L3 → main memory (DRAM) → SSD → HDD → optical / tape

| Type | Volatile? | Fact |
|---|---|---|
| SRAM | yes | flip-flop cell (6 transistors), no refresh, fast, costly → **cache** |
| DRAM | yes | capacitor + transistor cell, needs **refresh**, dense, cheap → **main memory** |
| ROM / PROM | no | PROM programmed once |
| EPROM | no | erased by **UV light** |
| EEPROM | no | erased electrically, byte-level |
| Flash | no | electrically erased in **blocks**; limited program/erase cycles; NAND (SSD, USB) vs NOR (code, firmware) |

- BIOS/UEFI firmware is stored in ROM (today flash/EEPROM) on the motherboard; CMOS RAM + battery keeps settings and clock.
- SSD facts: no moving parts; cannot overwrite a page in place — must erase whole block first, so the controller does **garbage collection** (copies valid pages out, erases blocks) and **wear levelling** (spreads writes across cells). TRIM tells the SSD which blocks are no longer in use.
- Virtual memory uses disk as an extension of RAM; page table maps virtual → physical; TLB caches page-table entries.

## 10. Cache

| Mapping | Where a block may go | Comparators | Conflict misses |
|---|---|---|---|
| Direct | exactly one line (block mod lines) | 1 | most |
| Fully associative | **any** line | one per line | none |
| k-way set-associative | any of k lines in one set (block mod sets) | k | between |

**Address split** (byte-addressable):
- Offset bits = log₂(block size in bytes).
- Index bits = log₂(number of lines) for direct; log₂(number of sets) for set-associative; **0** for fully associative.
- Tag bits = address bits − index − offset.
- Number of lines = cache size / block size. Sets = lines / k.
- Example: 32-bit address, 16 KB direct-mapped, 32-byte blocks → lines = 512 → index 9, offset 5, tag 18.

**Performance**
- Hit ratio h = hits / (hits + misses). Miss ratio = 1 − h.
- **Formula A (hierarchical / look-through — cache checked first)**: EAT = h·Tc + (1 − h)(Tc + Tm). Simplifies to Tc + (1 − h)·Tm.
- **Formula B (simultaneous / parallel lookup)**: EAT = h·Tc + (1 − h)·Tm.
- Trap: always see which formula the question implies. If it says "on a miss, the cache is accessed first and then main memory", use A. If it gives no hint, many papers use B — check whether only one option matches.
- Example: h = 0.9, Tc = 10 ns, Tm = 100 ns → A: 0.9·10 + 0.1·110 = 20 ns; B: 9 + 10 = 19 ns.
- AMAT = hit time + miss rate × miss penalty (same as Formula A).

**Writes**

| Policy | On write hit | Memory always current? | Uses dirty bit? |
|---|---|---|---|
| Write-through | write cache **and** memory | yes | no |
| Write-back | write cache only; memory updated on eviction | no | **yes** — set when the line is modified |

- Write-allocate (fetch the block on a write miss) usually pairs with write-back; no-write-allocate pairs with write-through.
- Valid bit: line holds real data. Dirty (modified) bit: line must be written back before replacement.
- Replacement: LRU, FIFO, random (direct-mapped needs none — only one choice).
- **Locality**: temporal (same item soon again — loops, counters) and spatial (nearby items soon — arrays, sequential code). Caches work because of locality.
- Miss types (3 Cs): compulsory (first access), capacity (cache too small), conflict (mapping collisions).

## 11. CPU organisation

| Register | Holds |
|---|---|
| PC (program counter) | address of the **next** instruction |
| IR (instruction register) | the instruction currently being decoded/executed |
| MAR | address to read/write in memory |
| MDR / MBR | data just read from / to be written to memory |
| SP (stack pointer) | address of the **top of stack** |
| Accumulator | ALU operand / result in accumulator machines |
| Flag / status register | Zero, Carry, Sign, Overflow, Parity, etc. |

- ALU: arithmetic and logic operations. Control Unit: decodes instructions and generates control signals (hardwired = fast, microprogrammed = flexible).
- Instruction cycle: fetch (MAR ← PC; MDR ← M[MAR]; IR ← MDR; PC ← PC + 1) → decode → fetch operands → execute → write back → check interrupts.
- Buses: address bus (unidirectional, CPU → memory), data bus (bidirectional), control bus.
- **Addressable memory = 2^(address lines) × word size.** 16 lines → 64 K locations; 20 lines → 1 M; 32 lines → 4 G.

| Microprocessor | Data bus | Address bus | Addressable |
|---|---|---|---|
| Intel 8085 | 8-bit | 16-bit | 64 KB |
| Intel 8086 | 16-bit | 20-bit | 1 MB (segmented) |
| Intel 80386 | 32-bit | 32-bit | 4 GB |

**Addressing modes**: immediate (operand in instruction), direct (address in instruction), indirect (address of address), register, register-indirect, indexed/base+offset, relative (PC + offset).

## 12. Pipelining

- k-stage pipeline, n instructions, stage time t: time = (k + n − 1)·t. Non-pipelined: n·k·t.
- Speedup = n·k / (k + n − 1) → approaches k for large n. Ideal speedup = number of stages.
- Throughput ≈ 1 instruction per cycle once the pipeline is full.
- If stage delays differ, the clock period = slowest stage (+ latch delay).

| Hazard | Cause | Fix |
|---|---|---|
| Structural | two instructions need the same hardware | duplicate resources, separate I/D caches |
| Data | instruction needs a result not yet written (RAW) | forwarding/bypassing, stalls, reordering |
| Control | branch outcome unknown | branch prediction, delayed branch, flush |

- Data hazard types: RAW (true dependence — the real one in simple pipelines), WAR, WAW.

## 13. Architecture styles

| RISC | CISC |
|---|---|
| Few, simple, fixed-length instructions | Many, complex, variable-length |
| Mostly 1 cycle per instruction | Multi-cycle |
| Load/store architecture | Memory operands in many instructions |
| Many registers, hardwired control | Fewer registers, microprogrammed control |
| Pipelines easily | Harder to pipeline |
| ARM, MIPS, RISC-V | Intel x86 |

| Von Neumann | Harvard |
|---|---|
| One memory and one bus for instructions and data | Separate memories/buses for instructions and data |
| Von Neumann bottleneck | Fetch instruction and data at the same time |
| General-purpose PCs | DSPs, microcontrollers; modern CPUs use split L1 caches (modified Harvard) |

- Stored-program concept = Von Neumann.

## 14. I/O, DMA, interrupts

| I/O method | CPU involvement |
|---|---|
| Programmed I/O (polling) | CPU loops checking status — wastes cycles |
| Interrupt-driven | device signals CPU when ready; CPU moves data |
| DMA | DMA controller moves a whole block between device and memory; CPU only sets it up and gets one interrupt at the end |

- DMA modes: burst, cycle stealing, transparent.
- Interrupt flow: finish current instruction → save PC/flags on stack → jump via interrupt vector to ISR → restore and return.
- Maskable (can be disabled, e.g. INTR) vs non-maskable (NMI, e.g. power failure; 8085 TRAP).
- Hardware interrupt (device), software interrupt (INT instruction / system call), exception/trap (divide by zero, page fault).
- Memory-mapped I/O (devices share address space) vs isolated I/O (separate IN/OUT instructions).

## 15. Parallelism — Flynn's taxonomy

| Class | Instruction streams | Data streams | Example |
|---|---|---|---|
| SISD | 1 | 1 | classic uniprocessor |
| SIMD | 1 | many | GPU, vector/array processors, SSE/AVX |
| MISD | many | 1 | rare; fault-tolerant systems |
| MIMD | many | many | multicore CPUs, clusters |

- Amdahl's law: speedup = 1 / ((1 − p) + p/n), p = parallel fraction. Max speedup = 1 / (1 − p).
- Multicore = MIMD with shared memory; clusters = MIMD with distributed memory.

## Quick traps

- 8-bit two's complement range is −128 to +127, not −127.
- 10000000₂ in two's complement = −128 (it has no positive counterpart).
- Fully associative cache has **no index bits**.
- Write-through does not need a dirty bit.
- Registers are faster than L1 cache.
- DRAM needs refresh; SRAM does not.
- Flash erases in blocks, writes in pages.
- PC points to the next instruction, not the current one.
- Latch = level, flip-flop = edge.
- JK 11 toggles; SR 11 is invalid.
- Mod-N counter needs ⌈log₂N⌉ flip-flops.
- Ideal pipeline speedup = number of stages.
