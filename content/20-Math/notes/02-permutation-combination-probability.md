# Permutation, Combination and Probability: every pattern once

This note is a **pattern catalogue**. Each pattern gives:
- the idea in a few lines;
- the formula;
- one or two worked examples;
- a **Trap:** line, where there is one.

The aim is simple: no counting question in the exam should be the first of its kind you have seen. All answers were checked by brute force in Python.

Marks: **★★★** common in bank and govt written papers · **★★** appears sometimes · **★** rare but quick.

---

## 1. Sum rule vs product rule ★★★

**Idea:** "OR" means **add**; "AND then" means **multiply**.
- **Sum rule:** you choose one thing from group A *or* from group B, and the groups don't overlap. Ways = a + b.
- **Product rule:** you make choice 1 *and then* choice 2. Ways = a × b.

**Example.** A branch has 4 cashiers and 3 officers.
- Pick **one person** to open the vault: 4 + 3 = **7** ways.
- Pick **one cashier and one officer**: 4 × 3 = **12** ways.

**Example.** A PIN has 4 digits, and repetition is allowed: 10 × 10 × 10 × 10 = **10,000**.

**Trap:** if the groups overlap (someone is in both), the sum rule double-counts. Subtract the overlap: |A ∪ B| = |A| + |B| − |A ∩ B|.

---

## 2. Factorial, nPr, nCr ★★★

- **n!** = n × (n−1) × … × 1, and **0! = 1**.
- **Permutation** (order matters, as in arranging or ranking): **nPr = n! / (n−r)!**
- **Combination** (order does not matter, as in choosing or a committee): **nCr = n! / (r! (n−r)!)**
- Useful facts:
  - **nCr = nC(n−r)**: choosing who is in is the same as choosing who is out;
  - nC0 = nCn = 1;
  - nPr = nCr × r!

**Ask yourself: if I swap two chosen items, is it a different outcome?**
- Yes: it is a permutation (president and secretary; a 3-digit number).
- No: it is a combination (a 3-member committee; a hand of cards).

**Example.** 8 officers. A president, VP and secretary: 8P3 = 8 × 7 × 6 = **336**. A 3-member team: 8C3 = **56**. (336 ÷ 3! = 56.)

**Example.** 20C18 = 20C2 = 20 × 19 ÷ 2 = **190**. Always use the smaller one.

---

## 3. Arranging letters with repeats ★★★

**Idea:** arrange everything as if all letters were different (n!), then divide by the factorial of each repeat count, because swapping identical letters makes no new word.

**Formula:** n! / (p! q! r! …), where p, q, r are the counts of each repeated letter.

| Word | Letters | Repeats | Arrangements |
|---|---|---|---|
| TAKA | 4 | A×2 | 4!/2! = **12** |
| BANKING | 7 | N×2 | 7!/2! = **2,520** |
| COMMITTEE | 9 | M×2, T×2, E×2 | 9!/(2!2!2!) = **45,360** |
| BANGLADESH | 10 | A×2 | 10!/2! = **1,814,400** |

**Trap:** count the letters carefully. BANGLADESH has A twice, not three times. Write the count table before using the formula.

---

## 4. Letters together / never together ★★★

**Together:** glue the group into **one block**. Arrange (the other items + 1 block), then multiply by the arrangements **inside** the block.
**Never together:** total − together. (This works for a pair. For "no two vowels together" with 3 or more vowels, use the gap method below.)

**Example.** CREDIT (6 different letters), vowels E and I.
- Together: block [EI] + C, R, D, T = 5 items, so 5! × 2! = 120 × 2 = **240**.
- Never together: 6! − 240 = 720 − 240 = **480**.

**Gap method** (no two of a group adjacent): arrange the other letters first, then place the group members in the **gaps** between them.
- CREDIT: arrange C, R, D, T in 4! = 24 ways. That leaves 5 gaps ( _C_R_D_T_ ).
- Put E and I in 2 of the 5 gaps: 5P2 = 20.
- Total 24 × 20 = **480**, the same answer as above.

**Trap:** don't forget the × (internal arrangement) of the block. If the block has repeats (for example [EE]), it has only 1 internal arrangement.

---

## 5. Fixed positions (vowels in odd places) ★★

**Idea:** fill the **restricted** positions first, then the rest.

**Example.** CREDIT: vowels only in odd places (1st, 3rd, 5th).
- Place E and I in 2 of the 3 odd places: 3P2 = 6.
- Arrange the 4 consonants in the remaining 4 places: 4! = 24.
- Total = 6 × 24 = **144**.

**Example.** SAVINGS arranged so that it starts with S: the other letters are A, V, I, N, G, S (all different now), so 6! = **720**.

---

## 6. Circular arrangements ★★★

**Idea:** in a circle, rotating everyone does not give a new seating. Fix one person, then arrange the rest.
- n people round a table: **(n − 1)!**
- A necklace or garland, which can also be flipped over: **(n − 1)! / 2**

**Example.** 6 directors round a table: 5! = **120**. 6 different beads on a necklace: 120 ÷ 2 = **60**.

**Two people together / apart** (7 people, A and B):
- Together: block [AB] + 5 others = 6 units in a circle, so (6−1)! × 2 = 120 × 2 = **240**.
- Apart: total − together = 6! − 240 = 720 − 240 = **480**.

**Trap:** don't divide by 2 for people at a table: clockwise and anticlockwise give different neighbours on each side. Divide by 2 only when the arrangement can be **flipped** (beads, keys on a ring).

---

## 7. Forming numbers from digits ★★★

**Idea:** fill the place with the most conditions first (usually the **last** digit for even or divisible-by-5, or the **first** digit for "no zero" or "greater than").

**Example.** Digits 0, 1, 2, 3, 4, 5. How many 3-digit numbers?

| Condition | Working | Answer |
|---|---|---|
| Repetition allowed | first ≠ 0: 5 × 6 × 6 | **180** |
| No repetition | 5 × 5 × 4 | **100** |
| No repetition, divisible by 5 | ends in 0: 5 × 4 = 20; ends in 5: first ≠ 0 or 5, so 4 × 4 = 16 | **36** |
| No repetition, even | ends in 0: 5 × 4 = 20; ends in 2 or 4: 2 × (4 × 4) = 32 | **52** |

**Example.** 4-digit numbers greater than 3000 from 1, 2, 3, 4, 5 without repetition. The first digit must be 3, 4 or 5, so 3 × 4 × 3 × 2 = **72**.

**Trap:** when zero is among the digits, **split into cases** (last digit 0 vs not 0). Zero at the end frees up the first place; a non-zero at the end does not.

---

## 8. "At least" / "at most" selections ★★★

**Idea:**
- "At least one": use the **complement**. Total − none.
- "At least 2" with small numbers: **add the cases** (2, 3, …), or use the complement (total − 0 − 1).

**Example.** A committee of 5 from 6 men and 4 women (10 people).
- Total: 10C5 = **252**.
- At least 1 woman: 252 − (all men) 6C5 = 252 − 6 = **246**.
- At least 2 women: 4C2·6C3 + 4C3·6C2 + 4C4·6C1 = 120 + 60 + 6 = **186**.

**Trap:** don't count "at least 1" as 4C1 × 9C4. That counts the same committee many times, once for each woman you call "the first". Use cases or the complement.

---

## 9. A specific person in or out ★★

- **Must be in:** put them in, then choose the rest from the others.
- **Must be out:** remove them, then choose from the others.

**Example.** Choose 4 from 9 officers.
- Rahim must be in: 8C3 = **56**.
- Rahim must be out: 8C4 = **70**.
- Check: 56 + 70 = 126 = 9C4 ✓.

**Two people who refuse to work together** (A and B): total − (both in) = 9C4 − 7C2 = 126 − 21 = **105**.

---

## 10. Distributing identical items (stars and bars) ★★

**Idea:** n identical things shared among r people is like placing r−1 dividers among n items.
- Anyone may get zero: **C(n + r − 1, r − 1)**
- Everyone gets at least 1: **C(n − 1, r − 1)**
- Everyone gets at least k: first give k to each, then share the rest with "zero allowed".

**Example.** 10 identical Tk 100 notes among 3 people.
- Zero allowed: C(12, 2) = **66**.
- Each at least one: C(9, 2) = **36**.

**Trap:** this is only for **identical** items. For different items, see pattern 11.

---

## 11. Distributing different items into boxes ★★

**Idea:** each item independently picks a box. With n items and k boxes, the number of ways is **kⁿ**.

**Example.** 5 different cheques, each given to one of 2 officers: 2⁵ = **32**. 4 letters into 3 post boxes: 3⁴ = **81**.

**Trap:** it is kⁿ (items choose boxes), not nᵏ. Ask: "who is choosing?" Each **item** chooses a box.

---

## 12. Handshakes, diagonals, lines and triangles ★★★

All of these are "choose 2 or 3 from n".

| Question | Formula | Example |
|---|---|---|
| Handshakes among n people | nC2 | 12 people → **66** |
| Diagonals of an n-sided polygon | nC2 − n | octagon → 28 − 8 = **20** |
| Lines through n points (no 3 collinear) | nC2 | |
| Triangles from n points (no 3 collinear) | nC3 | |

**With collinear points** (10 points, 4 of them on one line):
- Triangles: 10C3 − 4C3 = 120 − 4 = **116** (3 points on the same line make no triangle).
- Lines: 10C2 − 4C2 + 1 = 45 − 6 + 1 = **40** (the 4 collinear points give just 1 line, not 6).

**Trap:** for lines, remember the **+1**: the collinear points still form one line.

---

## 13. Paths on a grid ★★

**Idea:** to go from one corner to another moving only right (R) and up (U), you arrange a string of R's and U's.
- m steps right and n steps up: **C(m + n, n)**

**Example.** 4 right and 3 up: C(7, 3) = **35**.

**Through a given point:** multiply the two legs. From (0,0) to (4,3) via (2,1): C(3,1) × C(4,2) = 3 × 6 = **18**.

---

## 14. Derangements (nobody gets their own) ★

**Idea:** n letters go into n addressed envelopes so that **none** is in the right envelope.
- D(n) = n! (1 − 1/1! + 1/2! − 1/3! + … ± 1/n!)
- Remember: D(1) = 0, D(2) = 1, D(3) = 2, **D(4) = 9**, D(5) = 44.

**Example.** 4 officers' ID cards returned at random, with nobody getting their own: **9** ways out of 24.

---

## 15. Number of divisors ★★

**Idea:** write the number as prime powers, n = p^a × q^b × r^c. Each divisor picks a power of p (0 to a), of q (0 to b), and so on.
- Number of divisors = **(a + 1)(b + 1)(c + 1)**

**Example.** 360 = 2³ × 3² × 5: (3+1)(2+1)(1+1) = **24** divisors. 72 = 2³ × 3²: 4 × 3 = **12** divisors.

**Sum of divisors** of 72 = (1+2+4+8)(1+3+9) = 15 × 13 = **195**.

---

# Probability

## 16. Basic definition and complement ★★★

**Classical probability:**
> P(E) = favourable outcomes / total equally likely outcomes, and 0 ≤ P ≤ 1.

**Complement:** P(not E) = 1 − P(E). Use it for every "at least one" question.

**Coins.**
- n coins: at least one head = **1 − (1/2)ⁿ**. For 4 coins, 1 − 1/16 = **15/16**.
- Exactly 2 heads in 4 coins = 4C2 / 2⁴ = 6/16 = **3/8**.

**Odds vs probability.** If P = 3/8, the odds **in favour** are 3 : 5 (favourable : unfavourable), not 3 : 8.

---

## 17. Two dice ★★★

There are 36 equal outcomes. Learn the sum table:

| Sum | 2 | 3 | 4 | 5 | 6 | **7** | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ways | 1 | 2 | 3 | 4 | 5 | **6** | 5 | 4 | 3 | 2 | 1 |

- P(sum 7) = 6/36 = **1/6**.
- P(sum ≥ 10) = (3+2+1)/36 = **1/6**.
- P(doublet, both faces the same) = 6/36 = **1/6**.
- P(sum 8 **or** a doublet) = (5 + 6 − 1)/36 = 10/36 = **5/18**. (4+4 is both, so subtract it once.)

---

## 18. Addition rule: "or" ★★★

- **Not mutually exclusive:** P(A ∪ B) = P(A) + P(B) − P(A ∩ B)
- **Mutually exclusive** (they can't happen together): P(A ∪ B) = P(A) + P(B)

**Example.** If P(A) = 0.5, P(B) = 0.4 and P(A ∩ B) = 0.2, then P(A ∪ B) = **0.7**.

**Cards** (52 cards: 4 suits of 13; 26 red and 26 black; 12 face cards J, Q, K; 4 aces):
- P(king or heart) = (4 + 13 − 1)/52 = 16/52 = **4/13**.
- P(face card) = 12/52 = **3/13**.

**Trap:** "mutually exclusive" and "independent" are different. Exclusive events can't both happen. Independent events don't affect each other.

---

## 19. Multiplication rule: "and", with and without replacement ★★★

- **Independent:** P(A ∩ B) = P(A) × P(B)
- **Dependent** (without replacement): P(A ∩ B) = P(A) × P(B | A)

**Example.** A bag holds 5 red and 3 blue balls (8 in all). Draw 2.

| | Without replacement | With replacement |
|---|---|---|
| Both red | 5/8 × 4/7 = **5/14** (or 5C2/8C2 = 10/28) | 5/8 × 5/8 = **25/64** |
| One of each | 5C1·3C1/8C2 = 15/28 | |

**Cards:** two aces without replacement = 4/52 × 3/51 = **1/221**; with replacement = (1/13)² = **1/169**.

**Servers** (independent, each up with probability 0.9):
- both up = 0.81;
- at least one up = 1 − 0.1 × 0.1 = **0.99**.

This is why banks run two servers: the second one lifts availability a lot.

---

## 20. Conditional probability ★★

**Formula:** P(A | B) = P(A ∩ B) / P(B). Given that B happened, the sample space **shrinks** to B.

**Example.** Two dice show a sum of 8. What is the probability that one die shows 3?
- Sum 8 happens in 5 ways: (2,6), (3,5), (4,4), (5,3), (6,2).
- A 3 appears in 2 of them, so the answer is **2/5**.

**Example.** A family has two children, and at least one is a boy. P(both boys) = **1/3**, not 1/2. The cases are BB, BG and GB, and only one of them is BB.

Bayes' theorem, for reversing the condition, is in the [statistics chapter 6](../../21-Statistics/notes/06-probability-distributions.md), section 4.

---

## 21. "All different" (birthday-style) ★★

**Idea:** count the ways everyone differs, then use the complement for "at least two the same".

**Example.** 3 people, days of the week:
- all different = 7·6·5 / 7³ = **30/49**;
- at least two on the same day = **19/49**.

**Example.** 5 people, birth months:
- all different = (12·11·10·9·8)/12⁵ = 55/144 ≈ 0.38;
- so at least two share a month ≈ **0.62**. That is more likely than not, which surprises most people.

---

## 22. Binomial: exactly k successes in n trials ★★

**Formula:** P(X = k) = nCk × pᵏ × (1 − p)ⁿ⁻ᵏ, for independent trials with the same p.

**Example.** Each of 5 transactions is flagged with probability 0.2.
- Exactly 2 flagged: 5C2 × 0.2² × 0.8³ = 10 × 0.04 × 0.512 = **0.2048**.
- At least one flagged: 1 − 0.8⁵ = **0.6723**.

More on the binomial, Poisson and normal distributions: [statistics chapter 6](../../21-Statistics/notes/06-probability-distributions.md), sections 6–8.

---

## 23. Expected value ★

**Formula:** E(X) = Σ (value × probability). It is the long-run average per trial.

**Example.** A fair die: E = (1+2+…+6)/6 = **3.5**.

**Example.** A Tk 50 ticket wins Tk 1,000 with probability 1/40: E(gain) = 1000/40 − 50 = **−Tk 25** per ticket. On average you lose.

---

## 24. Probability from counting (the two topics together) ★★★

**Idea:** P = (count of favourable arrangements or selections) / (count of all).

**Example.** CREDIT is arranged at random. P(E and I are together) = 240/720 = **1/3**.

**Example.** A bag has 4 white and 6 black balls; 3 are drawn. P(exactly 2 white) = 4C2·6C1 / 10C3 = 36/120 = **3/10**.

---

## Practice: 12 mixed problems

1. How many arrangements of SAVINGS are there? In how many are A and I together?
2. How many 5-digit numbers divisible by 5 can be made from 0–6 without repetition?
3. A committee of 4 is chosen from 5 officers and 3 managers, with at least one manager. How many ways?
4. 8 people sit at a round table, and two of them must **not** sit together. How many ways?
5. 15 identical chocolates go to 4 children, each getting at least 2. How many ways?
6. 12 points, 5 of them collinear. How many triangles?
7. How many divisors does 540 have?
8. 3 coins are tossed. What is P(at most one head)?
9. Two dice are thrown. What is P(the sum is a prime)?
10. A bag has 4 white and 6 black balls; 3 are drawn. What is P(exactly 2 white)?
11. One card is drawn. What is P(red or ace)?
12. 6 transactions each fail independently with probability 0.1. What is P(at least one fails)?

<details><summary>Answers</summary>

1. 7!/2! = **2,520**. Together: block [AI] + S, V, N, G, S gives 6 units with S twice, so 6!/2! × 2 = **720**.
2. Ends in 0: 6 × 5 × 4 × 3 = 360. Ends in 5: first ≠ 0, so 5 × 5 × 4 × 3 = 300. Total **660**.
3. 8C4 − 5C4 = 70 − 5 = **65**.
4. Total 7! = 5040; together 6! × 2 = 1440; apart = **3,600**.
5. Give 2 each (8 used). Share the other 7 with zero allowed: C(10, 3) = **120**.
6. 12C3 − 5C3 = 220 − 10 = **210**.
7. 540 = 2² × 3³ × 5, so 3 × 4 × 2 = **24**.
8. 0 or 1 head: (1 + 3)/8 = **1/2**.
9. Sums 2, 3, 5, 7, 11 give 1 + 2 + 4 + 6 + 2 = 15 ways, so 15/36 = **5/12**.
10. 4C2 × 6C1 / 10C3 = 36/120 = **3/10**.
11. (26 + 2)/52 = **7/13**. (Only the 2 black aces are extra.)
12. 1 − 0.9⁶ = **0.4686**.

</details>

---

## Formula sheet

| Pattern | Formula |
|---|---|
| Arrange n different | n! |
| Arrange r of n (order matters) | nPr = n!/(n−r)! |
| Choose r of n (order doesn't matter) | nCr = n!/(r!(n−r)!) = nC(n−r) |
| With repeats | n!/(p! q! …) |
| Together | (items − k + 1)! × k! for a block of k |
| Never together (pair) | total − together; or the gap method |
| Circle (people) / necklace | (n−1)! / (n−1)!/2 |
| At least one | total − none |
| Identical items, zero allowed / at least one | C(n+r−1, r−1) / C(n−1, r−1) |
| Different items into k boxes | kⁿ |
| Handshakes / diagonals | nC2 / nC2 − n |
| Triangles with m collinear | nC3 − mC3 |
| Grid paths | C(m+n, n) |
| Derangements | D(4) = 9, D(5) = 44 |
| Number of divisors | (a+1)(b+1)… |
| P(at least one) | 1 − P(none) |
| P(A or B) | P(A) + P(B) − P(A and B) |
| P(A and B), independent / dependent | P(A)P(B) / P(A)P(B\|A) |
| Conditional | P(A\|B) = P(A∩B)/P(B) |
| Binomial | nCk pᵏ (1−p)ⁿ⁻ᵏ |
| Expected value | Σ x·P(x) |
