# Digital Logic & Computer Architecture — MCQ Set 01: Number systems, signed numbers, shifts & codes

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** How many bits does one hexadecimal digit represent?
- a) 2
- b) 3
- c) 8
- d) 4

**2.** Which of the following is NOT a valid octal number?
- a) 7654
- b) 1077
- c) 2380
- d) 4001

**3.** Convert 2AF₁₆ to octal.
- a) 1527₈
- b) 1257₈
- c) 2517₈
- d) 1275₈

**4.** Convert 1101110₂ to hexadecimal.
- a) 6E
- b) DC
- c) E6
- d) D6

**5.** What is decimal 205 in binary?
- a) 11001011
- b) 11010101
- c) 10110011
- d) 11001101

**6.** In the IPv4 address 172.16.200.1, what is the third octet in binary?
- a) 11001000
- b) 11000100
- c) 10101000
- d) 11010000

**7.** What is the decimal value of 1F4₁₆?
- a) 484
- b) 500
- c) 496
- d) 516

**8.** What is decimal 0.375 in binary?
- a) 0.101
- b) 0.110
- c) 0.011
- d) 0.0011

**9.** What is 345₈ in decimal?
- a) 229
- b) 345
- c) 227
- d) 237

**10.** What is the range of an 8-bit two's complement number?
- a) −127 to +127
- b) 0 to 255
- c) −127 to +128
- d) −128 to +127

**11.** The 8-bit pattern 11110110 is a two's complement number. What is its decimal value?
- a) −9
- b) −10
- c) −118
- d) 246

**12.** What is the 8-bit two's complement of 5C₁₆?
- a) A3₁₆
- b) C5₁₆
- c) 5D₁₆
- d) A4₁₆

**13.** Which representation has two different patterns for zero?
- a) Two's complement
- b) Unsigned binary
- c) One's complement
- d) Gray code

**14.** Two 8-bit signed (two's complement) numbers, 64₁₆ and 32₁₆, are added. Which statement is correct?
- a) Result is 96₁₆ and no overflow occurs
- b) Result is 96₁₆ and the overflow flag is set
- c) Result is 96₁₆, the carry flag is set and there is no overflow
- d) Result is 86₁₆ and the overflow flag is set

**15.** In two's complement addition, overflow can never occur when you:
- a) add two positive numbers
- b) add two negative numbers
- c) add a positive and a negative number
- d) subtract a negative number from a positive number

**16.** A CPU detects signed overflow when:
- a) the carry out of the MSB is 1
- b) the result is zero
- c) there is a carry out of the LSB
- d) the carry into the MSB differs from the carry out of the MSB

**17.** An 8-bit register holds C6₁₆. What does it hold after one logical right shift?
- a) 63₁₆
- b) E3₁₆
- c) 8C₁₆
- d) 31₁₆

**18.** An 8-bit register holds 9A₁₆. What does it hold after one arithmetic right shift?
- a) 4D₁₆
- b) 34₁₆
- c) CD₁₆
- d) 35₁₆

**19.** For an unsigned number, one logical left shift (with no bits lost) is equivalent to:
- a) dividing by 2
- b) multiplying by 2
- c) taking the one's complement
- d) adding 1

**20.** How does an arithmetic right shift differ from a logical right shift?
- a) It fills the vacated MSB with a copy of the sign bit
- b) It fills the vacated MSB with 0
- c) It moves the LSB into the MSB
- d) It fills the vacated LSB with 1

**21.** What is the BCD (8421) code for decimal 74?
- a) 01001010
- b) 01110100
- c) 01000111
- d) 1001010

**22.** Which 4-bit group is invalid in BCD?
- a) 1001
- b) 0111
- c) 0000
- d) 1100

**23.** What is the main property of Gray code?
- a) Consecutive values differ in exactly one bit
- b) It is a weighted code like 8421
- c) It corrects single-bit errors
- d) It uses 5 bits per decimal digit

**24.** Convert binary 1100 to Gray code.
- a) 1010
- b) 1001
- c) 0110
- d) 1110

**25.** Convert Gray code 1011 to binary.
- a) 1110
- b) 1001
- c) 1101
- d) 0110

**26.** What is the Excess-3 code for decimal digit 5?
- a) 0101
- b) 0110
- c) 1011
- d) 1000

**27.** How many bits does standard ASCII use per character?
- a) 5
- b) 7
- c) 16
- d) 32

**28.** What can a single even-parity bit do?
- a) Detect a single-bit error, but not correct it
- b) Correct a single-bit error
- c) Detect and correct all errors
- d) Detect every two-bit error

**29.** How many distinct values can 12 bits represent?
- a) 1024
- b) 2048
- c) 4096
- d) 12

**30.** The 8-bit two's complement value 10010110 is sign-extended to 16 bits. What is the result in hex?
- a) 0096₁₆
- b) 8096₁₆
- c) 9600₁₆
- d) FF96₁₆

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | d | 16 = 2⁴, so one hex digit = 4 bits (a nibble) |
| 2 | c | Octal digits are 0–7; 8 is not allowed |
| 3 | b | 2AF = 0010 1010 1111 → regroup in 3s from the right: 001 010 101 111 = 1257₈ (check: 687 decimal both ways) |
| 4 | a | Group 4 from the right: 110 1110 → 0110 1110 = 6E (= 110). DC comes from wrongly padding on the right |
| 5 | d | 205 = 128 + 64 + 8 + 4 + 1 → 11001101 |
| 6 | a | 200 = 128 + 64 + 8 → 11001000 |
| 7 | b | 1×256 + 15×16 + 4 = 256 + 240 + 4 = 500 |
| 8 | c | 0.375×2 = 0.75 → 0; 0.75×2 = 1.5 → 1; 0.5×2 = 1.0 → 1 → 0.011 |
| 9 | a | 3×64 + 4×8 + 5 = 192 + 32 + 5 = 229 |
| 10 | d | n-bit two's complement: −2ⁿ⁻¹ to 2ⁿ⁻¹ − 1 → −128 to +127 |
| 11 | b | Unsigned value 246 − 256 = −10 (invert 11110110 → 00001001, +1 → 00001010 = 10). −118 is the sign-magnitude reading — trap |
| 12 | d | 100₁₆ − 5C₁₆ = A4₁₆ (256 − 92 = 164). Check: 5C + A4 = 100, carry discarded |
| 13 | c | One's complement has +0 (00000000) and −0 (11111111); two's complement has a single zero |
| 14 | b | 64₁₆ + 32₁₆ = 100 + 50 = 150 → 96₁₆ = 10010110. Two positives gave a negative result → overflow. 150 < 256 so no carry out |
| 15 | c | Overflow needs both operands to have the same sign; a mixed-sign sum always fits in range |
| 16 | d | Overflow = carry into MSB XOR carry out of MSB. A carry out alone is only an unsigned carry |
| 17 | a | C6 = 1100 0110 → shift right, insert 0: 0110 0011 = 63₁₆ |
| 18 | c | 9A = 1001 1010 → shift right, copy sign bit 1: 1100 1101 = CD₁₆ (logical shift would give 4D₁₆) |
| 19 | b | Each left shift doubles the unsigned value |
| 20 | a | Arithmetic right shift preserves the sign by copying the MSB; logical right shift inserts 0 |
| 21 | b | 7 → 0111, 4 → 0100 → 0111 0100. 01001010 is pure binary 74, not BCD |
| 22 | d | BCD uses only 0000–1001; 1010–1111 (here 1100 = 12) are invalid |
| 23 | a | Gray code is a unit-distance code: only one bit changes between neighbours |
| 24 | a | G3 = 1; G2 = 1⊕1 = 0; G1 = 1⊕0 = 1; G0 = 0⊕0 = 0 → 1010 |
| 25 | c | B3 = 1; B2 = 1⊕0 = 1; B1 = 1⊕1 = 0; B0 = 0⊕1 = 1 → 1101 |
| 26 | d | Excess-3 = BCD + 3: 5 + 3 = 8 → 1000 |
| 27 | b | Standard ASCII is a 7-bit code (128 characters); extended ASCII uses 8 bits |
| 28 | a | A parity bit detects any odd number of flipped bits but cannot locate the error, and misses 2-bit errors |
| 29 | c | 2¹² = 4096 |
| 30 | d | MSB is 1, so fill the upper byte with 1s: 1111 1111 1001 0110 = FF96₁₆ |

</details>
