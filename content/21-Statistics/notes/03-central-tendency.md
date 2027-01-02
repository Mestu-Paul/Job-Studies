# 3. Measures of Central Tendency (Averages) and Positional Values

Chapter 3 of the statistics course ([chapter map](../README.md)). It is **the most asked chapter**: "find the mean, median and mode from this table" appears in almost every statistics paper at school and job level.

**How to answer:** write the formula, show the table with the working columns, put in the values, and give the answer with its unit and one line of meaning. The method earns marks even if the arithmetic slips.

Two tables are used throughout this chapter and the next.

**Table A: continuous classes.** Waiting time (minutes) of 40 customers at a bank branch.

| Class | f | Mid x | fx | cf |
|---|---|---|---|---|
| 0–10 | 5 | 5 | 25 | 5 |
| 10–20 | 8 | 15 | 120 | 13 |
| 20–30 | 12 | 25 | 300 | 25 |
| 30–40 | 10 | 35 | 350 | 35 |
| 40–50 | 5 | 45 | 225 | 40 |
| **Total** | **N = 40** | | **1020** | |

**Table B: classes with gaps (SSC style).** Marks of 50 students (built in [chapter 2](02-organising-and-presenting-data.md)).

| Class | Boundaries | f | Mid x | fx | cf |
|---|---|---|---|---|---|
| 31–40 | 30.5–40.5 | 6 | 35.5 | 213.0 | 6 |
| 41–50 | 40.5–50.5 | 10 | 45.5 | 455.0 | 16 |
| 51–60 | 50.5–60.5 | 15 | 55.5 | 832.5 | 31 |
| 61–70 | 60.5–70.5 | 11 | 65.5 | 720.5 | 42 |
| 71–80 | 70.5–80.5 | 8 | 75.5 | 604.0 | 50 |
| | | **50** | | **2825** | |

---

## 1. Arithmetic mean ★★★

### What happens

The mean is the "fair share" value: if all the values were pooled and shared equally, each would get the mean.

**Ungrouped:** x̄ = Σx ÷ n.
4, 7, 7, 9, 10, 12, 14 → Σx = 63, n = 7, so x̄ = **9**.

**Grouped (direct method):** x̄ = Σfx ÷ N, using the **mid-value** of each class as x.
- Table A: 1020 ÷ 40 = **25.5 minutes**.
- Table B: 2825 ÷ 50 = **56.5 marks**.

**Short-cut (assumed-mean / step-deviation) method.** SSC questions ask for it **by name**. Use it when the numbers are large.

x̄ = a + (Σfu ÷ N) × h, where u = (x − a) ÷ h and a is the assumed mean (pick a middle mid-value).

Table B with a = 55.5, h = 10:

| Mid x | f | u = (x − 55.5)/10 | fu |
|---|---|---|---|
| 35.5 | 6 | −2 | −12 |
| 45.5 | 10 | −1 | −10 |
| 55.5 | 15 | 0 | 0 |
| 65.5 | 11 | 1 | 11 |
| 75.5 | 8 | 2 | 16 |
| | 50 | | **Σfu = 5** |

x̄ = 55.5 + (5 ÷ 50) × 10 = 55.5 + 1 = **56.5**, the same as the direct method.

(Table A with a = 25 gives u = −2 … 2, Σfu = 2, so x̄ = 25 + (2/40) × 10 = 25.5.)

**Weighted mean:** x̄w = Σwx ÷ Σw, used when items are not equally important.
80 marks in a 3-credit course and 60 in a 1-credit course: (80 × 3 + 60 × 1) ÷ 4 = **75**, not 70.

**Combined mean:** branch A has 30 staff with an average salary of Tk 25,000; branch B has 20 staff averaging Tk 30,000.
Combined mean = (30 × 25,000 + 20 × 30,000) ÷ 50 = **Tk 27,000**. It is not (25,000 + 30,000) ÷ 2.

**Missing frequency** (a favourite SSC twist). Classes 0–10 … 40–50 have f = 4, 6, **f**, 5, 3, and the mean is 24. Find f.
- Σfx = 20 + 90 + 25f + 175 + 135 = 420 + 25f, and N = 18 + f.
- (420 + 25f) ÷ (18 + f) = 24, so 420 + 25f = 432 + 24f, so **f = 12**.

**Properties:**
- Σ(x − x̄) = 0: deviations from the mean cancel out.
- The mean uses every value, so it is **pulled by extreme values**.

### Key points

- Grouped mean: use the mid-values. Short-cut: x̄ = a + (Σfu/N)h.
- Combined mean: weight each group by its size.

---

## 2. Median ★★★

### What happens

The median is the **middle** value when the data is arranged in order: half the values lie below it and half above. A billionaire joining the group does not move it much, so it is used for **income, loan sizes and house prices**.

**Ungrouped:** arrange in order first.
- n odd: median = the ((n + 1) ÷ 2)th value. For 4, 7, 7, 9, 10, 12, 14: the 4th value = **9**.
- n even: the average of the (n/2)th and (n/2 + 1)th values. For 3, 5, 8, 10: (5 + 8) ÷ 2 = **6.5**.

**Grouped:** Median = L + ((N/2 − F) ÷ f) × h

| Symbol | Meaning |
|---|---|
| L | Lower **boundary** of the median class |
| N/2 | Half the total frequency |
| F | Cumulative frequency of the class **before** the median class |
| f | Frequency of the median class |
| h | Class width |

**Step 1:** find N/2. **Step 2:** the median class is the first class whose cf reaches N/2. **Step 3:** substitute.

- **Table A:** N/2 = 20. The cf goes 5, 13, **25**, so the median class is 20–30 (L = 20, F = 13, f = 12, h = 10).
  Median = 20 + ((20 − 13) ÷ 12) × 10 = 20 + 5.83 = **25.83 minutes**.
- **Table B:** N/2 = 25. The cf goes 6, 16, **31**, so the median class is 51–60. Use the boundary **L = 50.5**, with F = 16, f = 15.
  Median = 50.5 + ((25 − 16) ÷ 15) × 10 = 50.5 + 6 = **56.5 marks**.

**The classic mistake:** using 51 instead of 50.5. It shifts the answer by 0.5 and costs marks.

### Key points

- Find N/2; the median class is where the cf first reaches it.
- Use the lower **boundary** when the classes have gaps.

---

## 3. Mode ★★★

### What happens

The mode is the **most frequent** value: the most popular card type, the most common loan size.

**Ungrouped:** 4, 7, 7, 9, 10, 12, 14 → mode = **7**. A data set can have no mode, one, or two (bimodal).

**Grouped:** Mode = L + (Δ₁ ÷ (Δ₁ + Δ₂)) × h
- modal class = the class with the **highest frequency**;
- Δ₁ = (its f) − (f of the class before);
- Δ₂ = (its f) − (f of the class after).

(Some books write this as L + (f₁ − f₀)/(2f₁ − f₀ − f₂) × h. It is the same formula.)

- **Table A:** modal class 20–30 (f = 12), Δ₁ = 12 − 8 = 4, Δ₂ = 12 − 10 = 2.
  Mode = 20 + (4 ÷ 6) × 10 = **26.67 minutes**.
- **Table B:** modal class 51–60 (f = 15), L = 50.5, Δ₁ = 15 − 10 = 5, Δ₂ = 15 − 11 = 4.
  Mode = 50.5 + (5 ÷ 9) × 10 = **56.06 marks**.

**Empirical relation** (for moderately skewed data): **Mean − Mode = 3(Mean − Median)**, or equivalently **Mode ≈ 3 Median − 2 Mean**.
- Table A: 3 × 25.83 − 2 × 25.5 = 26.5, close to the 26.67 from the formula.
- Use this when a question gives two averages and asks for the third.

### Key points

- Modal class = highest f. Δ₁ and Δ₂ are the differences from the classes before and after.
- Mean − Mode ≈ 3(Mean − Median).

---

## 4. Geometric mean and harmonic mean ★★

### What happens

**Geometric mean (GM)** = (x₁ × x₂ × … × xₙ)^(1/n). Use it for **growth rates and ratios**.
- GM of 2 and 8 = √16 = **4**.
- Deposits grew 10% one year and 20% the next. The average growth factor is √(1.10 × 1.20) = 1.149, so the average growth is **about 14.9% a year**, not 15%.

**Harmonic mean (HM)** = n ÷ Σ(1/x); for two values, 2ab ÷ (a + b). Use it for **average speed and rates over the same distance**.
- You drive to Gazipur at 60 km/h and back at 40 km/h. Average speed = 2 × 60 × 40 ÷ 100 = **48 km/h**, not 50.
- Why: the slow trip takes longer, so it counts for more time.

**Relation:** for positive values, **AM ≥ GM ≥ HM**. Equality holds only if all the values are equal.
For two numbers, **GM² = AM × HM**.
Check with 4 and 9: AM = 6.5, GM = 6, HM = 72/13 ≈ 5.54, and 6.5 × 5.54 = 36 = 6² ✓.

---

## 5. Which average to use? ★★★

| Measure | Best when | Weakness |
|---|---|---|
| Mean | Symmetric data, no outliers; further maths (SD) needs it | Pulled by extreme values |
| Median | Skewed data or outliers (income, loans); open-ended classes | Ignores the actual size of the values |
| Mode | Categories; "most common" (most-sold card type) | May not exist, or may not be unique |
| GM | Growth rates, ratios, index numbers | Not for zero or negative values |
| HM | Speeds and rates | Not for zero values |

**Scenario:** the salaries in a branch are Tk 25k, 27k, 28k, 30k and 3,00,000 (the manager). Mean = Tk 82k, which describes nobody. Median = Tk 28k, which describes a typical employee. **Report the median.**

---

## 6. Quartiles, deciles and percentiles ★★

### What happens

The median splits ordered data into **2** equal parts. In the same way:
- **quartiles** split it into 4 (Q1, Q2 = median, Q3);
- **deciles** into 10 (D1 … D9);
- **percentiles** into 100 (P1 … P99).

"Scoring at the 90th percentile" means doing better than 90% of the candidates.

**Ungrouped:** Q1 = the ((n + 1)/4)th value; Q3 = the (3(n + 1)/4)th value.
For 4, 7, 7, 9, 10, 12, 14 (n = 7): Q1 = 2nd value = **7**; Q3 = 6th value = **12**.

**Grouped:** the **same pattern as the median**, with only the position changed:

| Measure | Position | Formula |
|---|---|---|
| Qk | kN/4 | L + ((kN/4 − F) ÷ f) × h |
| Dk | kN/10 | L + ((kN/10 − F) ÷ f) × h |
| Pk | kN/100 | L + ((kN/100 − F) ÷ f) × h |

**Table A (N = 40):**
- **Q1:** position 10 falls in 10–20 (F = 5, f = 8), so Q1 = 10 + ((10 − 5)/8) × 10 = **16.25**.
- **Q3:** position 30 falls in 30–40 (F = 25, f = 10), so Q3 = 30 + ((30 − 25)/10) × 10 = **35**.
- **D7:** position 28 falls in 30–40, so D7 = 30 + ((28 − 25)/10) × 10 = **33**.
- **P90:** position 36 falls in 40–50 (F = 35, f = 5), so P90 = 40 + ((36 − 35)/5) × 10 = **42**. 90% of customers waited less than 42 minutes.

**Table B (N = 50):** Q1 = 40.5 + ((12.5 − 6)/10) × 10 = **47.0**; Q3 = 60.5 + ((37.5 − 31)/11) × 10 = **66.41**.

### Key points

- Q2 = D5 = P50 = median.
- One formula pattern: change only the position (kN/4, kN/10, kN/100).

---

## 7. Practice ★★★

1. Find the mean, median and mode of 12, 15, 11, 15, 18, 20, 15, 14.
2. Classes 0–20, 20–40, 40–60, 60–80, 80–100 have frequencies 4, 10, 16, 6, 4. Find the mean, median and mode.
3. Classes 21–30, 31–40, 41–50, 51–60 have frequencies 5, 12, 8, 5. Find the mean by the short-cut method, then the median and mode.
4. A train goes 120 km at 40 km/h and returns at 60 km/h. Find the average speed.

<details>
<summary>Answers</summary>

1. Ordered: 11, 12, 14, 15, 15, 15, 18, 20.
   - Mean = 120/8 = **15**.
   - Median = (15 + 15)/2 = **15**.
   - Mode = **15**.
2. N = 40, mid-values 10, 30, 50, 70, 90.
   - Σfx = 40 + 300 + 800 + 420 + 360 = 1920, so mean = **48**.
   - Median: N/2 = 20 → class 40–60, F = 14, f = 16 → 40 + (6/16) × 20 = **47.5**.
   - Mode: Δ₁ = 6, Δ₂ = 10 → 40 + (6/16) × 20 = **47.5**.
3. N = 30, mid-values 25.5, 35.5, 45.5, 55.5.
   - Mean: a = 35.5, u = −1, 0, 1, 2 → Σfu = −5 + 0 + 8 + 10 = 13 → mean = 35.5 + (13/30) × 10 = **39.83**.
   - Median: N/2 = 15 → class 31–40, L = 30.5, F = 5, f = 12 → 30.5 + (10/12) × 10 = **38.83**.
   - Mode: Δ₁ = 7, Δ₂ = 4 → 30.5 + (7/11) × 10 = **36.86**.
4. HM = 2 × 40 × 60 ÷ 100 = **48 km/h**.

</details>

---

## Quick revision

| Measure | Formula |
|---|---|
| Mean (grouped) | Σfx ÷ N |
| Mean (short-cut) | a + (Σfu ÷ N) × h, with u = (x − a)/h |
| Median (grouped) | L + ((N/2 − F) ÷ f) × h |
| Mode (grouped) | L + (Δ₁ ÷ (Δ₁ + Δ₂)) × h |
| Quartile / decile / percentile | Same as the median, with kN/4, kN/10, kN/100 |
| Empirical | Mean − Mode ≈ 3(Mean − Median) |
| GM, HM | (Πx)^(1/n); n ÷ Σ(1/x) |
| Order | AM ≥ GM ≥ HM; GM² = AM × HM (two numbers) |
