# Algebra, Numbers, Series and Sets: every pattern once

For the 20-mark general math part of the Bangladesh Bank written exam. You already know most of this. The aim is to **see each question pattern once**, so nothing surprises you in the hall.

How each pattern is laid out:
- the idea in one or two lines;
- the formula;
- a worked example with steps;
- a **Trap:** line for the mistake examiners hope you make.

All answers are checked by script.

Marks: **★★★** common in bank exams · **★★** appears sometimes · **★** only if time.

---

## 1. Indices (exponents) ★★★

**Laws:**
- aᵐ · aⁿ = aᵐ⁺ⁿ
- aᵐ / aⁿ = aᵐ⁻ⁿ
- (aᵐ)ⁿ = aᵐⁿ
- (ab)ⁿ = aⁿbⁿ
- a⁰ = 1
- a⁻ⁿ = 1/aⁿ
- a^(1/n) = ⁿ√a

**Pattern A: make the bases equal, then equate the powers.**
- 2ˣ⁺¹ = 32 = 2⁵, so x + 1 = 5 and **x = 4**.
- 9ˣ = 27 gives 3²ˣ = 3³, so 2x = 3 and **x = 3/2**.

**Pattern B: disguised quadratic.** Solve 4ˣ − 3·2ˣ + 2 = 0.
- Put y = 2ˣ. Then 4ˣ = (2ˣ)² = y².
- y² − 3y + 2 = 0 gives (y − 1)(y − 2) = 0, so y = 1 or 2.
- 2ˣ = 1 gives x = 0; 2ˣ = 2 gives x = 1. **x = 0 or 1.**

**Trap:** (a + b)ⁿ ≠ aⁿ + bⁿ, and 2³ · 3² is not 6⁵. Bases must match before powers combine.

---

## 2. Surds ★★

**Rationalising:** multiply the top and bottom by the **conjugate**. The conjugate of √a − √b is √a + √b, because (√a − √b)(√a + √b) = a − b.

1/(√5 − √3) = (√5 + √3) / (5 − 3) = **(√5 + √3)/2**

**Square root of a + √b form.** Look for √(a + 2√(mn)) = √m + √n, where m + n = a.
- √(7 + 4√3):
  - write 4√3 = 2√12, so you need m + n = 7 and mn = 12, giving m = 4, n = 3;
  - √4 + √3 = **2 + √3**.
- √(11 − 6√2):
  - write 6√2 = 2√18, so you need m + n = 11 and mn = 18, giving m = 9, n = 2;
  - the answer is √9 − √2 = **3 − √2** (the larger part comes first with a minus).

**Trap:** √(a + b) ≠ √a + √b. Check by squaring: (2 + √3)² = 4 + 4√3 + 3 = 7 + 4√3 ✓.

---

## 3. Logarithms ★★★

**Definition:** logₐ x = y means aʸ = x (a > 0, a ≠ 1, x > 0).

**Laws:**
- log(mn) = log m + log n
- log(m/n) = log m − log n
- log(mᵏ) = k log m
- logₐ a = 1
- logₐ 1 = 0
- **Change of base:** logₐ b = log b / log a, and logₐ b · log_b a = 1.

**Log equation.** Solve log₂ x + log₂(x − 2) = 3.
- log₂[x(x − 2)] = 3, so x(x − 2) = 2³ = 8.
- x² − 2x − 8 = 0 gives (x − 4)(x + 2) = 0, so x = 4 or −2.
- x = −2 makes log₂ x undefined. **x = 4.**

**Number of digits.** How many digits does 2¹⁰⁰ have?
- log₁₀ 2¹⁰⁰ = 100 × 0.30103 = 30.103.
- Digits = integer part + 1 = **31**.
- Useful values: log 2 = 0.3010, log 3 = 0.4771, log 7 = 0.8451.

**Trap:** always **check each root** in the original equation: a log of a negative number or zero is undefined. Also, log(m + n) ≠ log m + log n.

---

## 4. Linear and simultaneous equations ★★★

**Word setup.** Name the unknowns, write one equation per fact, then solve.

A branch sold 40 seminar tickets: adults at Tk 50 and children at Tk 30, total Tk 1,600. How many of each?
- a + c = 40, and 50a + 30c = 1,600.
- Substitute c = 40 − a: 50a + 1,200 − 30a = 1,600, so 20a = 400.
- **a = 20 adults, c = 20 children.**

**Elimination.** Solve 2x + 3y = 13 and 5x − y = 7.
- Multiply the second by 3: 15x − 3y = 21.
- Add to the first: 17x = 34, so **x = 2**. Then y = 5(2) − 7 = **3**.

**Trap:** check the answer in **both** original equations, not the changed ones.

---

## 5. Quadratic equations ★★★

For ax² + bx + c = 0:
- **Formula:** x = [−b ± √(b² − 4ac)] / 2a
- **Discriminant** D = b² − 4ac:
  - D > 0: two different real roots
  - D = 0: two equal roots
  - D < 0: no real roots
- **Sum of the roots** α + β = −b/a; **product** αβ = c/a.
- **Forming an equation from its roots:** x² − (sum)x + (product) = 0.

**Examples:**
- x² − 5x + 6 = 0 factors as (x − 2)(x − 3), so x = 2, 3.
- 2x² + 3x − 2 = 0 factors as (2x − 1)(x + 2), so **x = 1/2, −2**.
- **Equal roots:** kx² + 4x + 1 = 0 needs D = 16 − 4k = 0, so **k = 4**.
- **Forming:** roots 3 and −5 have sum −2 and product −15, giving **x² + 2x − 15 = 0**.

**α, β expressions without finding the roots.** For 2x² − 6x + 3 = 0: α + β = 3 and αβ = 3/2.
- α² + β² = (α + β)² − 2αβ = 9 − 3 = **6**
- 1/α + 1/β = (α + β)/αβ = 3 ÷ 1.5 = **2**
- Also useful: (α − β)² = (α + β)² − 4αβ, and α³ + β³ = (α + β)³ − 3αβ(α + β).

**Trap:** the sum is **−b/a**. The minus sign is the most common lost mark.

---

## 6. Inequalities and modulus ★

- The rules are the same as for equations, except that **multiplying or dividing by a negative number flips the sign**. For example, −2x > 6 gives x < −3.
- 2x − 5 > 7 gives 2x > 12, so **x > 6**.
- **Modulus:** |x − a| < k means a − k < x < a + k. So |x − 3| < 5 gives **−2 < x < 8**.
- |x − a| > k means x < a − k **or** x > a + k.
- **Quadratic inequality:** x² − 5x + 6 < 0 gives (x − 2)(x − 3) < 0. The expression is negative **between** the roots, so **2 < x < 3**.

**Trap:** you cannot divide both sides by an unknown whose sign you don't know.

---

## 7. Arithmetic progression (AP) ★★★

A sequence with a constant difference d.
- **nth term:** aₙ = a + (n − 1)d
- **Sum:** Sₙ = n/2 [2a + (n − 1)d] = n/2 (first + last)

**Examples:**
- For 3, 7, 11, …: the 20th term = 3 + 19 × 4 = **79**, and S₂₀ = 20/2 × (3 + 79) = **820**.
- **Inserting means.** Insert 4 arithmetic means between 5 and 30. That makes 6 terms, so 30 = 5 + 5d and d = 5. The means are **10, 15, 20, 25**.
- **Finding n from the sum.** How many terms of 2, 5, 8, … add up to 155?
  - n/2 [4 + 3(n − 1)] = 155 gives n(3n + 1) = 310, so 3n² + n − 310 = 0.
  - **n = 10** (the other root is negative).
- **Count and sum of the terms in a range.** The two-digit multiples of 7 run 14, 21, …, 98.
  - n = (98 − 14)/7 + 1 = 13.
  - Sum = 13/2 × (14 + 98) = **728**.

**Standard sums:**

| Sum | Formula | n = 10 or 100 |
|---|---|---|
| 1 + 2 + … + n | n(n + 1)/2 | n = 100: 5050 |
| First n odd numbers | n² | |
| 1² + 2² + … + n² | n(n + 1)(2n + 1)/6 | n = 10: 385 |
| 1³ + 2³ + … + n³ | [n(n + 1)/2]² | n = 10: 3025 |

**Trap:** the number of terms from a to l is (l − a)/d **+ 1**.

---

## 8. Geometric progression (GP) ★★★

A sequence with a constant ratio r.
- **nth term:** aₙ = a·rⁿ⁻¹
- **Sum:** Sₙ = a(rⁿ − 1)/(r − 1) when r ≠ 1
- **Infinite sum** (when |r| < 1): S∞ = a/(1 − r)

**Examples:**
- For 2, 6, 18, …: the 8th term = 2 × 3⁷ = **4,374**, and S₈ = 2(3⁸ − 1)/2 = **6,560**.
- **Infinite sum:** 12 + 6 + 3 + … has a = 12 and r = 1/2, so S∞ = 12/(1/2) = **24**.
- **From two terms:** the 3rd term is 12 and the 6th is 96.
  - ar⁵ / ar² = r³ = 8, so r = 2 and a = 3.
  - S₆ = 3(2⁶ − 1) = **189**.

**Recurring decimal to fraction:**
- The whole part repeats: 0.3636… = 36/99 = **4/11**.
- Only part repeats: 0.1333… = (13 − 1)/90 = 12/90 = **2/15**.
  - **Rule:** (the number written once, minus the non-repeating part) over (one 9 for each repeating digit, then one 0 for each non-repeating digit).

**Trap:** S∞ exists only for |r| < 1. For r = 2 the series has no finite sum.

---

## 9. AM, GM and HM ★★

For two positive numbers a and b:
- AM = (a + b)/2
- GM = √(ab)
- HM = 2ab/(a + b)

Two facts to remember:
- **AM ≥ GM ≥ HM**, with equality only when a = b;
- **GM² = AM × HM**.

**Example: 4 and 16.** AM = 10, GM = 8, HM = 2·4·16/20 = 6.4. Check: 8² = 64 = 10 × 6.4 ✓.

**Where HM appears:** average speed for **equal distances**. Going at 40 km/h and returning at 60 km/h gives HM = 2·40·60/100 = 48 km/h, not 50.

---

## 10. Sets and Venn diagrams ★★★

**Two sets:** n(A ∪ B) = n(A) + n(B) − n(A ∩ B)

**Survey.** Of 120 customers, 70 use the app, 55 use a debit card, and 30 use both.
- At least one = 70 + 55 − 30 = **95**
- Neither = 120 − 95 = **25**
- Only the app = 70 − 30 = **40**; only the card = 55 − 30 = 25
- Exactly one = 40 + 25 = **65**

```
 ┌──────────── U = 120 ────────────┐
 │   App          Card             │
 │  ( 40  ( 30 )  25 )     25      │
 │   only  both  only     neither  │
 └─────────────────────────────────┘
```

**Three sets:**
- n(A ∪ B ∪ C) = ΣA − Σ(pairs) + n(A ∩ B ∩ C)
- Exactly one = ΣA − 2Σ(pairs) + 3(all three)
- Exactly two = Σ(pairs) − 3(all three)

**Example.** Of 200 staff, 90 know C, 80 Java and 70 Python. 30 know C and Java, 25 Java and Python, 20 C and Python, and 10 know all three.
- At least one = 240 − 75 + 10 = **175**, so none = **25**
- Exactly one = 240 − 150 + 30 = **120**
- Exactly two = 75 − 30 = **45**
- Check: 120 + 45 + 10 = 175 ✓

**Trap:** "30 know C and Java" **includes** the 10 who know all three. Fill the Venn diagram **from the centre outwards**.

---

## 11. Functions ★

- **Composite.** With f(x) = 2x + 3 and g(x) = x²:
  - f(g(2)) = f(4) = **11**;
  - g(f(2)) = g(7) = **49**;
  - so order matters.
- **Inverse.** Write y = 2x + 3, swap to x = 2y + 3, then solve: **f⁻¹(x) = (x − 3)/2**.
- **Domain.** The domain of √(x − 2)/(x − 5) needs x − 2 ≥ 0 and x ≠ 5, so it is **x ≥ 2, x ≠ 5**.

---

## 12. Number system ★★★

**Divisibility rules:**

| By | Rule |
|---|---|
| 2, 5, 10 | Last digit |
| 3, 9 | Sum of the digits divisible by 3 or 9 |
| 4 | Last two digits divisible by 4 |
| 8 | Last three digits divisible by 8 |
| 6 | Divisible by both 2 and 3 |
| 11 | (sum of the odd-place digits) − (sum of the even-place digits) is 0 or a multiple of 11 |

**Unit digit (cyclicity).** The unit digits of powers of 7 repeat: 7, 9, 3, 1, with cycle length 4.
- 7⁹⁵: 95 mod 4 = 3, so the 3rd in the cycle is **3**.
- 3²⁰²⁷: the cycle is 3, 9, 7, 1, and 2027 mod 4 = 3, so the unit digit is **7**.
- If the remainder is 0, take the **last** item of the cycle.

**Remainder.** Find 2¹⁰⁰ mod 7.
- 2³ = 8 ≡ 1 (mod 7), and 2¹⁰⁰ = (2³)³³ × 2.
- The remainder is 1 × 2 = **2**.

**Factors of N.** Write N = p^a · q^b · r^c.
- Number of factors = (a + 1)(b + 1)(c + 1).
- Sum of factors = [(p^(a+1) − 1)/(p − 1)] × … for each prime.
- **360** = 2³ · 3² · 5:
  - number of factors = 4 × 3 × 2 = **24**;
  - sum = 15 × 13 × 6 = **1,170**.

**Trailing zeros in n!** = ⌊n/5⌋ + ⌊n/25⌋ + ⌊n/125⌋ + …
- 100! has 20 + 4 = **24**.
- 250! has 50 + 10 + 2 = **62**.

**HCF and LCM:**
- For two numbers, HCF × LCM = the product. For 12 and 18: 6 × 36 = 216 = 12 × 18 ✓.
- **Fractions:**
  - HCF = HCF(numerators) / LCM(denominators);
  - LCM = LCM(numerators) / HCF(denominators);
  - for 2/3, 4/9, 8/15: HCF = 2/45 and LCM = 8/3.
- **Bells ring every 12, 15 and 20 minutes:** they ring together again after LCM = **60 minutes**.
- **Largest number that leaves the same remainder** when dividing 43, 91 and 183: the HCF of the differences (48, 92, 140) = **4**. Each remainder is 3.

**Trap:** "same remainder" means the HCF of the **differences**, not of the numbers themselves.

---

## 13. Matrices and determinants (basics) ★

**2 × 2 matrix** [[a, b], [c, d]]:
- det = ad − bc;
- inverse = (1/det) [[d, −b], [−c, a]], which exists only if det ≠ 0.

For A = [[2, 3], [1, 4]]: det = 8 − 3 = **5**, and A⁻¹ = (1/5)[[4, −3], [−1, 2]].

**3 × 3 determinant** (expand along the first row): for [[1, 2, 3], [0, 1, 4], [5, 6, 0]]
= 1(0 − 24) − 2(0 − 20) + 3(0 − 5) = −24 + 40 − 15 = **1**

**Cramer's rule.** Solve 2x + 3y = 13 and 5x − y = 7.
- D = 2(−1) − 3(5) = −17
- Dx = 13(−1) − 3(7) = −34
- Dy = 2(7) − 13(5) = −51
- x = Dx/D = **2**, y = Dy/D = **3**

**Trap:** the signs in the 3 × 3 expansion go **+ − +**.

---

## Formula sheet

| Topic | Formula |
|---|---|
| Logs | logₐ b = log b / log a; digits of N = ⌊log₁₀ N⌋ + 1 |
| Quadratic | x = [−b ± √D]/2a; D = b² − 4ac; α + β = −b/a; αβ = c/a |
| Roots to equation | x² − (α + β)x + αβ = 0 |
| AP | aₙ = a + (n − 1)d; Sₙ = n/2 (a + l) |
| GP | aₙ = arⁿ⁻¹; Sₙ = a(rⁿ − 1)/(r − 1); S∞ = a/(1 − r) |
| Sums | Σn = n(n + 1)/2; Σn² = n(n + 1)(2n + 1)/6; Σn³ = [n(n + 1)/2]² |
| Means | AM ≥ GM ≥ HM; GM² = AM·HM |
| Sets | n(A∪B) = A + B − A∩B; three sets: ΣA − Σpairs + all |
| Factors | number = Π(a + 1) |
| Zeros in n! | Σ ⌊n/5ᵏ⌋ |
| Fractions | HCF = HCF(num)/LCM(den); LCM = LCM(num)/HCF(den) |
| Determinant | ad − bc |

---

## Practice (12 problems)

1. Solve 3²ˣ⁻¹ = 243.
2. Simplify √(8 + 2√15).
3. Solve log₃(x + 1) + log₃(x − 1) = 1.
4. How many digits does 3⁵⁰ have? (log 3 = 0.4771)
5. The roots of x² − 7x + k = 0 differ by 3. Find k.
6. Find the sum of all two-digit numbers divisible by 7.
7. A GP has 3rd term 12 and 6th term 96. Find the sum of its first 6 terms.
8. Write 0.24545… (45 repeating) as a fraction.
9. Of 60 students, 35 like tea, 30 like coffee and 12 like neither. How many like both? How many like only tea?
10. Find the unit digit of 3²⁰²⁷.
11. How many zeros are at the end of 500!?
12. Solve by Cramer's rule: x + 2y = 8, 3x − y = 3.

<details><summary>Answers</summary>

1. 3²ˣ⁻¹ = 3⁵, so 2x − 1 = 5 and **x = 3**.
2. m + n = 8 and mn = 15, giving 5 and 3, so the answer is **√5 + √3**.
3. (x + 1)(x − 1) = 3, so x² = 4. **x = 2** (−2 is rejected because log of a negative is undefined).
4. 50 × 0.4771 = 23.86, so there are **24 digits**.
5. α + β = 7 and α − β = 3, so α = 5, β = 2, and k = αβ = **10**.
6. The numbers run 14 … 98, so n = 13 and the sum = 13/2 × 112 = **728**.
7. r³ = 8, so r = 2 and a = 3. S₆ = 3(64 − 1) = **189**.
8. (245 − 2)/990 = 243/990 = **27/110**.
9. At least one = 60 − 12 = 48, so both = 35 + 30 − 48 = **17**. Only tea = 35 − 17 = **18**.
10. The cycle is 3, 9, 7, 1 and 2027 mod 4 = 3, so the unit digit is **7**.
11. 100 + 20 + 4 = **124**.
12. D = −1 − 6 = −7, Dx = −8 − 6 = −14, Dy = 3 − 24 = −21. **x = 2, y = 3**.

</details>
