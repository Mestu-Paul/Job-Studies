# 6. Probability and Probability Distributions

Chapter 6 of the statistics course ([chapter map](../README.md)). Bangladesh Bank asked a probability question on **10 random bits** (Assistant Programmer 2019), which is a binomial problem. Basic rules and one distribution question are the usual asks.

For counting outcomes (permutations, combinations, arrangements), see the math note on [permutation, combination and probability](../../20-Math/notes/02-permutation-combination-probability.md).

---

## 1. Basic terms and the classical definition ★★★

### What happens

| Term | Meaning | Example: rolling one die |
|---|---|---|
| Random experiment | Its result cannot be predicted exactly | Roll the die |
| Sample space (S) | All possible outcomes | {1, 2, 3, 4, 5, 6} |
| Event | A subset of the outcomes | "Even number" = {2, 4, 6} |
| Equally likely | Each outcome has the same chance | A fair die |

**Classical probability:** P(A) = (outcomes favourable to A) ÷ (total equally likely outcomes).
P(even) = 3/6 = **1/2**. Always 0 ≤ P(A) ≤ 1: 0 means impossible, 1 means certain.

**Relative-frequency (empirical) probability:** if 30 of 1,000 card transactions were disputed, P(dispute) ≈ 30/1,000 = 0.03.

---

## 2. Rules of probability ★★★

### What happens

| Rule | Formula | When |
|---|---|---|
| Complement | P(not A) = 1 − P(A) | "At least one" questions: 1 − P(none) |
| Addition (general) | P(A ∪ B) = P(A) + P(B) − P(A ∩ B) | "A **or** B" |
| Mutually exclusive | P(A ∩ B) = 0, so P(A ∪ B) = P(A) + P(B) | Cannot happen together |
| Multiplication (independent) | P(A ∩ B) = P(A) × P(B) | "A **and** B", neither affects the other |
| Conditional | P(A \| B) = P(A ∩ B) ÷ P(B) | "A **given** B has happened" |
| Multiplication (general) | P(A ∩ B) = P(B) × P(A \| B) | Dependent events |

**Mutually exclusive ≠ independent.** Exclusive events *cannot both happen*: a card cannot be both a king and a queen. Independent events *do not affect each other*: two separate coin tosses.

**Examples:**
- **Two dice, sum 7:** the pairs (1,6), (2,5), (3,4), (4,3), (5,2), (6,1), so 6/36 = **1/6**.
- **One card, king or heart:** 4/52 + 13/52 − 1/52 = **16/52 = 4/13**. Subtract the king of hearts, which was counted twice.
- **5 red and 3 blue balls; draw 2 without replacement; both red:** 5/8 × 4/7 = **5/14**. The second draw depends on the first.

---

## 3. Conditional probability from a table ★★

### What happens

A bank surveys 200 customers:

| | Has a loan | No loan | Total |
|---|---|---|---|
| Savings account | 30 | 90 | 120 |
| Current account | 40 | 40 | 80 |
| Total | 70 | 130 | 200 |

- P(loan) = 70/200 = **0.35**.
- P(loan | current) = 40/80 = **0.5**. Look only at the current-account **row**.
- P(current | loan) = 40/70 = **0.571**. Look only at the loan **column**.
- **Independent?** P(loan) × P(current) = 0.35 × 0.4 = 0.14, but P(loan and current) = 40/200 = 0.20. They differ, so the events are **not independent**: current-account holders are more likely to have loans.

**The trick:** "given B" means **shrink the sample space to B**, then count.

---

## 4. Bayes' theorem ★★

### What happens

Bayes' theorem reverses a conditional: from P(flag | fraud), it finds P(fraud | flag).

**P(A | B) = P(B | A) × P(A) ÷ P(B)**, where P(B) = P(B | A)P(A) + P(B | not A)P(not A).

**Bank scenario:**
- 1% of transactions are fraud.
- The system flags 95% of the fraud transactions.
- It also wrongly flags 5% of the genuine ones.

A transaction is flagged. How likely is it to be fraud?

| Step | Calculation |
|---|---|
| P(F) | 0.01 |
| P(flag \| F) | 0.95 |
| P(flag \| genuine) | 0.05 |
| P(flag) | 0.95 × 0.01 + 0.05 × 0.99 = 0.0095 + 0.0495 = **0.059** |
| P(F \| flag) | 0.0095 ÷ 0.059 = **0.161** |

Only **about 16%** of flagged transactions are fraud. Because fraud is rare, most flags are false alarms, which is why banks review a flagged transaction before blocking the customer.

---

## 5. Random variable, expectation and variance ★★

### What happens

A **random variable** X gives a number to each outcome. A **discrete** one has a list of values, each with a probability. The probabilities must add to 1.

**Example:** X = the number of ATM faults at a branch in a day.

| x | 0 | 1 | 2 | 3 | Total |
|---|---|---|---|---|---|
| P(x) | 0.50 | 0.30 | 0.15 | 0.05 | 1 ✓ |
| x·P(x) | 0 | 0.30 | 0.30 | 0.15 | **0.75** |
| x²·P(x) | 0 | 0.30 | 0.60 | 0.45 | **1.35** |

- **Expectation (mean):** E(X) = Σx·P(x) = **0.75 faults a day**. This is the long-run average, even though 0.75 itself can never happen on one day.
- **Variance:** Var(X) = E(X²) − [E(X)]² = 1.35 − 0.5625 = **0.7875**; SD = 0.887.

**Rules:** E(aX + b) = aE(X) + b; Var(aX + b) = a²Var(X).

---

## 6. Binomial distribution ★★★

### What happens

Use it when **all four** hold:
1. a fixed number of trials n;
2. each trial has **two outcomes** (success or failure);
3. the **same p** on every trial;
4. the trials are **independent**.

**P(X = r) = ⁿCᵣ pʳ qⁿ⁻ʳ**, with q = 1 − p. **Mean = np, variance = npq.**

**The BB-style question:** 10 random bits, each 1 with probability 1/2.
- P(exactly 5 ones) = ¹⁰C₅ × (1/2)¹⁰ = 252/1024 = **0.246**
- P(at least one 1) = 1 − P(all zeros) = 1 − 1/1024 = **0.999**
- Mean number of ones = 10 × 0.5 = **5**; variance = 10 × 0.5 × 0.5 = **2.5**

**A bank example:** 20% of loan applicants are rejected. Of 5 applicants:
- P(exactly 2 rejected) = ⁵C₂ (0.2)² (0.8)³ = 10 × 0.04 × 0.512 = **0.2048**
- P(at least one rejected) = 1 − 0.8⁵ = **0.672**

---

## 7. Poisson distribution ★★

### What happens

Use it for the **count of rare, independent events in a fixed interval** of time or space: ATM breakdowns a day, calls per minute, typing errors per page.

**P(X = r) = e^(−λ) λʳ ÷ r!**, where λ is the average count. **Mean = variance = λ.**

**Example:** an ATM network averages 3 failures a day (λ = 3).
- P(no failure) = e⁻³ = **0.0498**
- P(exactly 1) = 3e⁻³ = **0.149**
- P(exactly 2) = 9e⁻³/2 = **0.224**
- P(2 or more) = 1 − 0.0498 − 0.149 = **0.801**

**Poisson as an approximation to the binomial:** when n is large and p is small, use λ = np. For example, 1,000 transactions with p = 0.002 gives λ = 2.

---

## 8. Normal distribution ★★

### What happens

This is the symmetric **bell curve**. Mean = median = mode, at the centre. It is fully fixed by μ and σ, and the total area under it is 1.

```
                 ▁▄█▄▁
              ▁▄███████▄▁
          ▁▂▄█████████████▄▂▁
   ──────┼─────┼─────┼─────┼─────┼──────
       μ−2σ  μ−σ    μ    μ+σ   μ+2σ
         |<--- 68% --->|
     |<-------- 95% -------->|
```

**Empirical rule:** about **68%** of values lie within μ ± σ, **95%** within μ ± 2σ, and **99.7%** within μ ± 3σ.

**Z-score:** z = (x − μ) ÷ σ, the number of SDs a value lies from the mean. It converts any normal distribution to the standard one (mean 0, SD 1).

**Example:** the daily ATM cash withdrawn at a branch averages Tk 50 lakh, with SD Tk 10 lakh.
- **P(day < 70 lakh):** z = (70 − 50)/10 = 2, so P(Z < 2) = **0.9772**. About 2.3% of days exceed 70 lakh, so load extra cash for them.
- **P(40 < X < 60):** z from −1 to 1, so **0.6827** (the 68% rule).
- **P(X > 65):** z = 1.5, so 1 − 0.9332 = **0.0668**.

**Z values to remember:**
- P(Z < 1) = 0.8413
- P(Z < 1.5) = 0.9332
- P(Z < 1.96) = 0.975
- P(Z < 2) = 0.9772
- P(Z < 3) = 0.9987

### Key points

| Distribution | Type | Use | Mean | Variance |
|---|---|---|---|---|
| Binomial | Discrete | Successes in n trials | np | npq |
| Poisson | Discrete | Rare events per interval | λ | λ |
| Normal | Continuous | Measurements around an average | μ | σ² |

---

## 9. Practice ★★

1. A coin is tossed 6 times. Find P(exactly 4 heads).
2. A hotline averages 2 calls a minute. Find P(no call in a minute).
3. Of 200 customers, 120 use the app, 90 use the ATM and 50 use both. Find P(app or ATM), and P(ATM | app).

<details>
<summary>Answers</summary>

1. ⁶C₄ (1/2)⁶ = 15/64 = **0.234**.
2. e⁻² = **0.135**.
3. P(app ∪ ATM) = (120 + 90 − 50)/200 = 160/200 = **0.8**. P(ATM | app) = 50/120 = **0.417**.

</details>

---

## Quick revision

| Item | Formula |
|---|---|
| Classical | favourable ÷ total |
| Addition | P(A) + P(B) − P(A ∩ B) |
| Independent | P(A ∩ B) = P(A)P(B) |
| Conditional | P(A \| B) = P(A ∩ B)/P(B) |
| Bayes | P(A \| B) = P(B \| A)P(A)/P(B) |
| Expectation | E(X) = Σx·P(x); Var = E(X²) − E(X)² |
| Binomial | ⁿCᵣ pʳ qⁿ⁻ʳ; mean np, variance npq |
| Poisson | e^(−λ)λʳ/r!; mean = variance = λ |
| Normal | z = (x − μ)/σ; 68–95–99.7 |
