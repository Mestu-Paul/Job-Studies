# 4. Measures of Dispersion, Skewness and Kurtosis

Chapter 4 of the statistics course ([chapter map](../README.md)). After "find the average" comes "**how spread out** is the data?". Standard deviation and the coefficient of variation are the most asked, usually as "which branch or player is more consistent?".

Tables A and B are the ones from [chapter 3](03-central-tendency.md): A is the customers' waiting time (N = 40, mean 25.5); B is the students' marks (N = 50, mean 56.5).

---

## 1. Why dispersion matters ★★★

### What happens

Two branches both have an average waiting time of 20 minutes.

| Branch | Waiting times (min) | Mean |
|---|---|---|
| A | 18, 20, 22, 19, 21 | 20 |
| B | 10, 30, 25, 15, 20 | 20 |

The averages are equal, but branch A is **predictable**: every customer waits about 20 minutes. Branch B is a lottery: one customer waits 10 minutes, another 30. The average alone hides this.

A **measure of dispersion** gives one number for "how far the values are from the centre".

| Kind | Measures | Unit |
|---|---|---|
| **Absolute** | Range, quartile deviation, mean deviation, SD | Same unit as the data (minutes, Tk) |
| **Relative** (coefficient) | Coefficient of range, of QD, of variation (CV) | No unit, so different data sets can be compared |

---

## 2. Range and quartile deviation ★★

### What happens

**Range** = largest − smallest.
For 4, 7, 7, 9, 10, 12, 14: range = **10**. Coefficient of range = (L − S) ÷ (L + S) = 10/18 = **0.56**.
It is quick, but it uses only two values, so one outlier ruins it.

**Interquartile range (IQR)** = Q3 − Q1: the spread of the **middle 50%**, so it ignores the extreme quarter at each end.
- **Quartile deviation (QD)**, or semi-IQR, = (Q3 − Q1) ÷ 2.
- Coefficient of QD = (Q3 − Q1) ÷ (Q3 + Q1).

Table A (Q1 = 16.25, Q3 = 35):
- IQR = **18.75**;
- QD = **9.375**;
- coefficient of QD = 18.75/51.25 = **0.37**.

**Outlier rule (box plot):** a value below Q1 − 1.5 × IQR or above Q3 + 1.5 × IQR is an outlier. Banks use this idea to flag unusual transactions.

---

## 3. Mean deviation ★

MD = Σ|x − x̄| ÷ n: the average **absolute** distance from the mean. The signs are ignored; otherwise the deviations would sum to zero.

For 4, 7, 7, 9, 10, 12, 14 (x̄ = 9): the distances are 5, 2, 2, 0, 1, 3, 5, which sum to 18, so MD = 18/7 = **2.57**.

(MD can also be taken about the median, Σ|x − median| ÷ n. It is smallest about the median.)

---

## 4. Variance and standard deviation ★★★

### What happens

Instead of ignoring the signs, **square** the deviations. Squares are never negative, and big deviations count much more. The average squared deviation is the **variance**. Its square root, the **standard deviation (SD, σ)**, is back in the original unit.

| | Population | Sample |
|---|---|---|
| Variance | σ² = Σ(x − μ)² ÷ N | s² = Σ(x − x̄)² ÷ (n − 1) |
| Short-cut | σ² = Σx²/N − μ² | |

(Dividing by n − 1 for a sample is **Bessel's correction**. School questions use N unless they say "sample".)

### Ungrouped example

4, 7, 7, 9, 10, 12, 14 (mean 9):

| x | x − 9 | (x − 9)² |
|---|---|---|
| 4 | −5 | 25 |
| 7 | −2 | 4 |
| 7 | −2 | 4 |
| 9 | 0 | 0 |
| 10 | 1 | 1 |
| 12 | 3 | 9 |
| 14 | 5 | 25 |
| | | **68** |

σ² = 68/7 = **9.71**, σ = **3.12**. (As a sample: s² = 68/6 = 11.33, s = 3.37.)

### Grouped: direct method

σ² = Σf(x − x̄)² ÷ N. Table A (x̄ = 25.5):

| Mid x | f | (x − 25.5)² | f(x − 25.5)² |
|---|---|---|---|
| 5 | 5 | 420.25 | 2101.25 |
| 15 | 8 | 110.25 | 882.00 |
| 25 | 12 | 0.25 | 3.00 |
| 35 | 10 | 90.25 | 902.50 |
| 45 | 5 | 380.25 | 1901.25 |
| | 40 | | **5790** |

σ² = 5790/40 = **144.75**, σ = **12.03 minutes**.

### Grouped: short-cut (step-deviation) method

This is faster when the mean is not a whole number:

σ = h × √( Σfu²/N − (Σfu/N)² ), where u = (x − a) ÷ h.

Table A, a = 25, h = 10:

| Mid x | f | u | fu | fu² |
|---|---|---|---|---|
| 5 | 5 | −2 | −10 | 20 |
| 15 | 8 | −1 | −8 | 8 |
| 25 | 12 | 0 | 0 | 0 |
| 35 | 10 | 1 | 10 | 10 |
| 45 | 5 | 2 | 10 | 20 |
| | 40 | | **2** | **58** |

σ = 10 × √(58/40 − (2/40)²) = 10 × √(1.45 − 0.0025) = 10 × √1.4475 = **12.03**, the same answer.

Table B (a = 55.5, h = 10): Σfu = 5, Σfu² = 24 + 10 + 0 + 11 + 32 = 77.
σ = 10 × √(77/50 − 0.01) = 10 × √1.53 = **12.37 marks**.

### Properties

- The SD is never negative; it is 0 only if all the values are equal.
- **Adding** a constant to every value does **not** change the SD (everyone shifts together).
- **Multiplying** every value by k multiplies the SD by |k| and the variance by k².
- For the same data, SD ≥ MD.

### Key points

- Variance = average squared deviation; SD = √variance, in the data's unit.
- The short-cut: σ = h√(Σfu²/N − (Σfu/N)²).

**Exam line:** "Standard deviation is the square root of the mean of the squared deviations from the arithmetic mean; it is the most widely used measure of dispersion because it uses every value and is suitable for further algebra."

---

## 5. Coefficient of variation: who is more consistent? ★★★

### What happens

SD is in units, so it cannot compare a data set in minutes with one in taka, or two data sets with very different means. The **coefficient of variation** makes it relative:

**CV = (SD ÷ Mean) × 100%**. A **lower CV means more consistent** (less relative variation, less risk).

**The two branches from section 1** (population SD):

| | Mean | SD | CV |
|---|---|---|---|
| Branch A | 20 | 1.41 | **7.1%** |
| Branch B | 20 | 7.07 | **35.4%** |

Branch A's service is far more consistent.

**Different means.** Investment A returns 12% on average with SD 3%; investment B returns 18% with SD 6%.
CV(A) = 3/12 = **25%**; CV(B) = 6/18 = **33.3%**. **A is more consistent**, meaning less risk per unit of return, even though B pays more on average.

Table A: CV = 12.03/25.5 × 100 = **47.2%**. Table B: CV = 12.37/56.5 × 100 = **21.9%**.

**Exam answer pattern:** "CV of A = …%, CV of B = …%. Since A has the smaller CV, A is more consistent (uniform, stable)."

---

## 6. Moments (briefly) ★

The **r-th central moment** is μr = Σf(x − x̄)^r ÷ N.
- μ1 = 0 always.
- μ2 = variance.
- μ3 measures skewness: its sign gives the direction of the tail.
- μ4 measures kurtosis: how peaked the curve is, or how heavy its tails are.

Standard coefficients: β₁ = μ3² ÷ μ2³ (skewness) and β₂ = μ4 ÷ μ2² (kurtosis; 3 for the normal curve).

---

## 7. Skewness ★★

### What happens

**Skewness** says whether the distribution is **lopsided**, and which side has the long tail.

```
 Symmetric              Positive (right) skew        Negative (left) skew
     ▁▃▇▃▁                  ▇▅▃▂▁▁                      ▁▁▂▃▅▇
 Mean = Median = Mode   Mode < Median < Mean         Mean < Median < Mode
 e.g. heights           e.g. income, loan sizes      e.g. marks in an easy exam
```

The mean is dragged **towards the tail**, the median sits in the middle, and the mode stays at the peak.

**Karl Pearson's coefficient:**
- Sk = (Mean − Mode) ÷ SD, or
- Sk = 3(Mean − Median) ÷ SD, used when the mode is ill-defined.
- It usually lies between −3 and +3. 0 means symmetric.

Table A (mean 25.5, median 25.83, mode 26.67, SD 12.03):
- 3(25.5 − 25.83)/12.03 = **−0.08**;
- (25.5 − 26.67)/12.03 = **−0.10**.
- Both are close to 0, so the distribution is **almost symmetric, with a very slight left (negative) skew**.

**Bowley's coefficient** (quartiles; good with open-ended classes) = (Q3 + Q1 − 2 × Median) ÷ (Q3 − Q1). It lies between −1 and +1.
Table A: (35 + 16.25 − 51.67)/18.75 = **−0.02**.

---

## 8. Kurtosis ★

**Kurtosis** describes the **peak and the tails** compared with the normal curve.

| Type | β₂ | Shape |
|---|---|---|
| Leptokurtic | > 3 | Tall, thin peak and **heavy tails** |
| Mesokurtic | = 3 | Normal curve |
| Platykurtic | < 3 | Flat top and thin tails |

**Why banks care:** financial losses are often leptokurtic. Extreme losses happen **more often** than a normal curve predicts, so risk models that assume normality underestimate crises.

---

## 9. Practice ★★★

1. Find the mean and SD of 2, 4, 6, 8, 10 (population).
2. Two batsmen score, over 5 innings: X 40, 50, 45, 55, 60; Y 20, 80, 40, 70, 40. Who is more consistent?
3. A distribution has mean 50, median 48 and SD 12. Find Pearson's skewness and interpret it.

<details>
<summary>Answers</summary>

1. Mean = **6**. The squared deviations 16, 4, 0, 4, 16 sum to 40. Variance = 8, SD = **2.83**.
2. X: mean 50, SD 7.07, CV **14.1%**. Y: mean 50, SD 21.91, CV **43.8%**. **X is more consistent.**
3. Sk = 3(50 − 48)/12 = **0.5**: a moderate positive (right) skew, with a longer tail towards high values.

</details>

---

## Quick revision

| Measure | Formula | Note |
|---|---|---|
| Range | L − S | Coefficient (L − S)/(L + S) |
| QD | (Q3 − Q1)/2 | Resists outliers |
| MD | Σ\|x − x̄\|/n | |
| Variance | Σf(x − x̄)²/N = Σfx²/N − x̄² | Sample: ÷ (n − 1) |
| SD (short-cut) | h√(Σfu²/N − (Σfu/N)²) | |
| CV | SD/Mean × 100 | Lower = more consistent |
| Pearson Sk | (Mean − Mode)/SD = 3(Mean − Median)/SD | + right tail, − left tail |
| Bowley Sk | (Q3 + Q1 − 2Q2)/(Q3 − Q1) | |
| Kurtosis | β₂ = μ4/μ2² | 3 normal, > 3 lepto, < 3 platy |
