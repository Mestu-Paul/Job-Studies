# Digital Logic & Computer Architecture — MCQ Set 02: Gates, Boolean algebra, K-maps & combinational circuits

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which pair of gates are called universal gates?
- a) AND and OR
- b) NAND and NOR
- c) XOR and XNOR
- d) NOT and AND

**2.** A 2-input gate gives output 1 only when its two inputs are different. Which gate is it?
- a) XNOR
- b) NAND
- c) XOR
- d) NOR

**3.** A NOR gate gives output 1 when:
- a) all inputs are 0
- b) any input is 1
- c) all inputs are 1
- d) the inputs are different

**4.** What is the minimum number of 2-input NOR gates needed to build a 2-input AND gate?
- a) 2
- b) 3
- c) 4
- d) 5

**5.** What is the minimum number of 2-input NAND gates needed to build a 2-input XOR gate?
- a) 3
- b) 5
- c) 4
- d) 6

**6.** A 2-input NAND gate has both its inputs tied together. It now works as a:
- a) AND gate
- b) OR gate
- c) buffer
- d) NOT gate

**7.** Simplify A'B' + A'B + AB.
- a) A + B
- b) A' + B
- c) A + B'
- d) A'B

**8.** Simplify X(X' + Y).
- a) X
- b) Y
- c) XY
- d) X + Y

**9.** By De Morgan's theorem, (A + B + C)' equals:
- a) A' + B' + C'
- b) (ABC)'
- c) ABC
- d) A'B'C'

**10.** The expression A + AB simplifies to:
- a) A
- b) AB
- c) B
- d) A + B

**11.** By the consensus theorem, AB + A'C + BC equals:
- a) AB + A'C
- b) AB + BC
- c) A'C + BC
- d) B + C

**12.** What is A XOR 1?
- a) 0
- b) 1
- c) A
- d) A'

**13.** The expression (A'B')' equals:
- a) AB
- b) A + B
- c) A' + B'
- d) A'B'

**14.** Simplify Q(P + P'Q').
- a) P
- b) P + Q
- c) 0
- d) PQ

**15.** In a 4-variable K-map, a group of 8 adjacent 1s gives a product term with how many literals?
- a) 1
- b) 2
- c) 3
- d) 4

**16.** In what order are the row and column labels of a K-map written?
- a) 00, 01, 10, 11
- b) 00, 01, 11, 10
- c) 00, 10, 01, 11
- d) 11, 10, 01, 00

**17.** Simplify F(A, B, C) = Σm(0, 2, 4, 6).
- a) A'
- b) B'
- c) C'
- d) A'C'

**18.** Simplify F(A, B, C, D) = Σm(0, 2, 8, 10) using a K-map.
- a) A'D'
- b) B'D'
- c) A'B'
- d) C'D'

**19.** How many minterms does a Boolean function of 4 variables have?
- a) 8
- b) 4
- c) 16
- d) 32

**20.** A half adder gets A = 1 and B = 1. What are its outputs?
- a) Sum = 1, Carry = 0
- b) Sum = 0, Carry = 0
- c) Sum = 0, Carry = 1
- d) Sum = 1, Carry = 1

**21.** A full adder gets A = 1, B = 0, Cin = 1. What are its outputs?
- a) Sum = 0, Cout = 1
- b) Sum = 1, Cout = 0
- c) Sum = 1, Cout = 1
- d) Sum = 0, Cout = 0

**22.** A full adder can be built from:
- a) two half adders and one OR gate
- b) two half adders and one NAND gate
- c) three half adders
- d) one half adder and one XOR gate

**23.** Which gates produce the Sum and the Carry of a half adder?
- a) XOR and AND
- b) OR and AND
- c) XNOR and OR
- d) NAND and NOR

**24.** How many select lines does a 16-to-1 multiplexer need?
- a) 2
- b) 3
- c) 4
- d) 16

**25.** Which statement about a 3-to-8 decoder is correct?
- a) It has 8 inputs and 3 outputs
- b) For each 3-bit input, exactly one of its 8 outputs is active
- c) It selects one of 8 data inputs onto a single output
- d) It converts parallel data to serial data

**26.** Which circuit is also called a "data selector"?
- a) Demultiplexer
- b) Decoder
- c) Encoder
- d) Multiplexer

**27.** Which of these is a combinational circuit?
- a) Counter
- b) Shift register
- c) Flip-flop
- d) Full adder

**28.** The output of a combinational circuit depends on:
- a) the present inputs only
- b) the present inputs and the stored past state
- c) the clock signal only
- d) the previous outputs only

**29.** A 4-to-2 priority encoder has inputs D3 (highest priority) to D0. Only D1 and D2 are 1. What is the output Y1Y0?
- a) 01
- b) 10
- c) 11
- d) 00

**30.** Which 2-input gate gives output 1 only when both inputs are equal, and so works as a 1-bit equality comparator?
- a) XOR
- b) NAND
- c) OR
- d) XNOR

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | NAND alone or NOR alone can build NOT, AND and OR, so any circuit |
| 2 | c | XOR = A'B + AB' → 1 when inputs differ |
| 3 | a | NOR = (A + B)' → 1 only when every input is 0 |
| 4 | b | NOR(A,A) = A', NOR(B,B) = B', NOR(A',B') = (A' + B')' = AB → 3 gates |
| 5 | c | Standard 4-NAND XOR: X = NAND(A,B); out = NAND(NAND(A,X), NAND(B,X)) |
| 6 | d | (A·A)' = A' |
| 7 | b | A'(B' + B) + AB = A' + AB = A' + B |
| 8 | c | XX' + XY = 0 + XY = XY |
| 9 | d | Complement of an OR = AND of the complements: A'B'C' |
| 10 | a | Absorption: A(1 + B) = A |
| 11 | a | BC is the consensus term of AB and A'C and is redundant |
| 12 | d | XOR with 1 inverts: A ⊕ 1 = A' |
| 13 | b | De Morgan: (A'B')' = A'' + B'' = A + B |
| 14 | d | P + P'Q' = P + Q' → Q(P + Q') = PQ + QQ' = PQ |
| 15 | a | 8 = 2³ cells removes 3 of 4 variables → 1 literal |
| 16 | b | Gray-code order, so neighbouring cells differ in one variable |
| 17 | c | Minterms 000, 010, 100, 110 all have C = 0, and A and B take every value → C' |
| 18 | b | 0000, 0010, 1000, 1010 are the four corners; common: B = 0, D = 0 → B'D' |
| 19 | c | 2⁴ = 16 minterms |
| 20 | c | Sum = 1 ⊕ 1 = 0; Carry = 1·1 = 1 (1 + 1 = 10₂) |
| 21 | a | 1 + 0 + 1 = 2 = 10₂ → Sum 0, Cout 1 |
| 22 | a | HA1 adds A, B; HA2 adds that sum and Cin; OR the two carries |
| 23 | a | Sum = A ⊕ B, Carry = A·B |
| 24 | c | 2ⁿ = 16 → n = 4 select lines |
| 25 | b | n-to-2ⁿ decoder: 3 inputs, 8 outputs, one active per input code. (c) describes a MUX |
| 26 | d | A MUX routes one of many inputs to the output under select control |
| 27 | d | A full adder has no memory; counters, shift registers and flip-flops are sequential |
| 28 | a | Combinational = no memory, so output depends only on present inputs |
| 29 | b | Highest active input is D2 → binary 2 = 10 |
| 30 | d | XNOR = AB + A'B' → 1 when A = B |

</details>
