# Digital Logic & Computer Architecture — MCQ Set 03: Flip-flops, counters & memory technologies

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which hardware cache speeds up virtual-to-physical address translation by keeping recently used page-table entries?
- a) TLB (Translation Lookaside Buffer)
- b) MAR
- c) L3 cache
- d) Page file

**2.** What is the key difference between a latch and a flip-flop?
- a) A latch is edge-triggered; a flip-flop is level-sensitive
- b) A latch has no memory
- c) A flip-flop is a combinational circuit
- d) A latch is level-sensitive; a flip-flop is edge-triggered

**3.** Which input combination is invalid for an SR latch built from NOR gates?
- a) S = 0, R = 0
- b) S = 0, R = 1
- c) S = 1, R = 0
- d) S = 1, R = 1

**4.** A JK flip-flop has J = 1, K = 1 and Q = 0. What is Q after the next active clock edge?
- a) Q stays 0
- b) Q becomes 1
- c) Invalid state
- d) High impedance

**5.** A D flip-flop has D = 0 and present output Q = 1. What is Q after the next active clock edge?
- a) 1
- b) 0
- c) Undefined (race)
- d) High impedance

**6.** How does a T flip-flop behave when T = 1?
- a) Holds its state
- b) Resets to 0
- c) Toggles
- d) Sets to 1

**7.** Which flip-flop do you get by tying the J and K inputs of a JK flip-flop together?
- a) D
- b) SR
- c) T
- d) Master-slave SR

**8.** What is the characteristic equation of a JK flip-flop?
- a) Q⁺ = J + K'Q
- b) Q⁺ = JQ' + K'Q
- c) Q⁺ = JK + Q
- d) Q⁺ = J'Q + KQ'

**9.** The race-around condition occurs in:
- a) a level-triggered JK flip-flop with J = K = 1 and a long clock pulse
- b) an edge-triggered D flip-flop
- c) a T flip-flop with T = 0
- d) an edge-triggered SR flip-flop with S = R = 0

**10.** What is the minimum number of flip-flops needed to build a mod-12 counter?
- a) 3
- b) 4
- c) 12
- d) 6

**11.** A 5-stage ripple counter is driven by a 64 kHz clock. What is the frequency at the output of the last flip-flop?
- a) 2 kHz
- b) 12.8 kHz
- c) 4 kHz
- d) 320 kHz

**12.** How many distinct states does a 4-flip-flop Johnson (twisted-ring) counter have?
- a) 4
- b) 16
- c) 8
- d) 15

**13.** Which statement describes a synchronous counter?
- a) Each flip-flop is clocked by the output of the previous one
- b) It uses no flip-flops
- c) It can only count down
- d) All flip-flops share the same clock, so it is faster than a ripple counter

**14.** Which of these is a sequential circuit?
- a) Multiplexer
- b) Decoder
- c) Shift register
- d) Full subtractor

**15.** A 3-bit binary up counter now shows 110. What does it show after 3 more clock pulses?
- a) 001
- b) 000
- c) 111
- d) 010

**16.** Which is the fastest storage in a computer?
- a) L1 cache
- b) CPU registers
- c) Main memory (DRAM)
- d) SSD

**17.** Which list goes from fastest to slowest?
- a) Cache, registers, RAM, HDD, SSD
- b) Registers, RAM, cache, SSD, HDD
- c) RAM, cache, registers, SSD, HDD
- d) Registers, cache, RAM, SSD, HDD

**18.** Which memory must be refreshed periodically to keep its data?
- a) SRAM
- b) ROM
- c) Flash
- d) DRAM

**19.** CPU cache memory is usually built from:
- a) DRAM
- b) SRAM
- c) EPROM
- d) Flash

**20.** A typical SRAM cell stores a bit using:
- a) one capacitor and one transistor
- b) a floating-gate transistor
- c) a magnetic domain
- d) a flip-flop made of about six transistors

**21.** Which of these memories is non-volatile?
- a) EEPROM
- b) SRAM
- c) DRAM
- d) CPU registers

**22.** How is an EPROM erased?
- a) By an electrical pulse, one byte at a time
- b) By a magnetic field
- c) It cannot be erased
- d) By ultraviolet light through a window on the chip

**23.** In flash memory, what is the smallest unit that can be erased?
- a) A bit
- b) A byte
- c) A block
- d) Only the whole chip

**24.** Why does an SSD controller run garbage collection?
- a) To defragment files and reduce seek time
- b) To remove malware from unused space
- c) Because a flash page cannot be overwritten in place, and erasing works only on whole blocks
- d) To refresh the charge in DRAM capacitors

**25.** What is the purpose of wear levelling in an SSD?
- a) To spread write/erase cycles evenly, because each flash cell survives only a limited number of them
- b) To reduce rotational latency
- c) To compress data before storing it
- d) To encrypt data at rest

**26.** Where is the BIOS/UEFI firmware of a PC stored?
- a) In RAM
- b) On the hard disk's boot sector
- c) In a ROM/flash chip on the motherboard
- d) In the L2 cache

**27.** Which statement about RAM and ROM is correct?
- a) RAM is non-volatile; ROM is volatile
- b) Both are volatile
- c) RAM is volatile; ROM is non-volatile
- d) Both are non-volatile

**28.** Moving down the memory hierarchy from registers to hard disk:
- a) cost per bit and speed both increase
- b) access time increases and cost per bit decreases
- c) capacity decreases
- d) access time decreases

**29.** A 4-bit shift-right register holds 1011. One shift is applied with serial input 0 entering at the MSB. What does it hold now?
- a) 0101
- b) 0110
- c) 1101
- d) 0111

**30.** Which memory type is used in SSDs and USB pen drives?
- a) SRAM
- b) DRAM
- c) EPROM
- d) NAND flash

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | a | The TLB caches page-table entries so most translations skip the page-table walk |
| 2 | d | Latch is transparent while enable is active (level); flip-flop samples only on a clock edge |
| 3 | d | With NOR, S = R = 1 forces Q = Q' = 0, which is invalid |
| 4 | b | J = K = 1 → toggle: 0 → 1 |
| 5 | b | D flip-flop: Q⁺ = D = 0 |
| 6 | c | T = 1 → toggle; T = 0 → hold |
| 7 | c | J = K = T gives hold (00) and toggle (11) → T flip-flop |
| 8 | b | JK: Q⁺ = JQ' + K'Q |
| 9 | a | With J = K = 1, the output keeps toggling while the clock stays high; master-slave or edge triggering fixes it |
| 10 | b | 2³ = 8 < 12 ≤ 16 = 2⁴ → 4 flip-flops |
| 11 | a | Each stage divides by 2: 64 kHz / 2⁵ = 64 / 32 = 2 kHz |
| 12 | c | Johnson counter with n flip-flops has 2n states → 8 |
| 13 | d | Synchronous = common clock; no ripple delay. (a) is a ripple counter |
| 14 | c | A shift register is built from flip-flops (memory); the rest are combinational |
| 15 | a | 110 (6) → 111 (7) → 000 (wraps) → 001 |
| 16 | b | Registers are inside the CPU core and are faster than L1 cache |
| 17 | d | Registers → cache → RAM → SSD → HDD |
| 18 | d | DRAM stores charge on a capacitor that leaks, so it needs refresh |
| 19 | b | SRAM is fast and needs no refresh → cache; DRAM is used for main memory |
| 20 | d | SRAM = 6-transistor flip-flop cell; (a) is DRAM, (b) is flash |
| 21 | a | EEPROM keeps data without power; SRAM, DRAM and registers are volatile |
| 22 | d | EPROM = UV-erasable; EEPROM is erased electrically |
| 23 | c | Flash writes in pages but erases in blocks |
| 24 | c | Garbage collection copies valid pages out of a block, then erases the block so it can be written again |
| 25 | a | Flash cells wear out after limited program/erase cycles; wear levelling spreads them out |
| 26 | c | Firmware lives in non-volatile ROM (today flash/EEPROM) on the motherboard |
| 27 | c | RAM loses data without power; ROM keeps it |
| 28 | b | Lower levels are slower, larger and cheaper per bit |
| 29 | a | 1011 → each bit moves right, LSB 1 falls out, 0 enters MSB → 0101 |
| 30 | d | NAND flash is dense and cheap per bit, so it is used for bulk storage |

</details>
