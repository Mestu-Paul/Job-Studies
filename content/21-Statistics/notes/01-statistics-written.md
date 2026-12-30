# Statistics for Written Exams: Theory, Formulas and Worked Examples

This note covers the fundamentals of statistics asked in bank written exams (the Bangladesh Bank AD 2026 written has 10 marks for statistics). Each section explains the idea, gives the formula, and works one example step by step. It is laid out for reading on a phone.

**How to answer a statistics question:** write the formula, put in the values, show the table, then give the answer with one line of meaning. Formula and method earn marks even if the final number is wrong.

---

## 1. Basic terms

### What happens

Statistics is the study of collecting, organising, summarising and interpreting data in order to make decisions.

- **Population:** the whole group you want to study, such as all account holders of a bank.
- **Sample:** a part of the population you actually measure, such as 500 selected account holders.
- **Parameter:** a value describing the population (population mean μ). **Statistic:** a value computed from a sample (sample mean x̄).
- **Variable:** a characteristic that changes from item to item (age, balance, branch).

### Types of data

| Type | Meaning | Example |
|---|---|---|
| Qualitative (categorical) | Labels, not numbers | Gender, branch name, account type |
| Quantitative, discrete | Counted, whole numbers | Number of transactions a day |
| Quantitative, continuous | Measured, can take any value | Loan amount, waiting time |
| Primary | Collected first-hand by you | A customer survey |
| Secondary | Already collected by someone else | Bangladesh Bank annual report |

**Scales of measurement:** nominal (names only), ordinal (order matters: low, medium, high), interval (differences matter, no true zero: temperature °C), ratio (true zero: income, weight).

### Key points

- Sample → statistic; population → parameter.
- Discrete is counted; continuous is measured.
- Nominal < ordinal < interval < ratio, in the amount of information each gives.

---

## 2. Frequency distribution

### What happens

Raw data is a long, messy list. A **frequency distribution** groups it into **classes** and counts how many values fall in each.

| Term | Meaning |
|---|---|
| Class interval | A range, such as 10–20 |
| Class width (h) | Upper limit − lower limit (here 10) |
| Frequency (f) | How many values fall in the class |
| Mid-value (x) | (Lower + upper) / 2 |
| Cumulative frequency (cf) | Running total of frequencies |
| Relative frequency | f / N |

Graphs: **histogram** (bars touching, for continuous classes), **frequency polygon** (joins mid-points), **ogive** (cumulative frequency curve; used to find the median and quartiles graphically), **bar chart** and **pie chart** (for categories).

**Number of classes:** Sturges' rule, k = 1 + 3.322 log₁₀ N.

### The example table used in this note

Daily waiting time (minutes) of 40 customers at a bank branch:

| Class | f | Mid x | fx | cf |
|---|---|---|---|---|
| 0–10 | 5 | 5 | 25 | 5 |
| 10–20 | 8 | 15 | 120 | 13 |
| 20–30 | 12 | 25 | 300 | 25 |
| 30–40 | 10 | 35 | 350 | 35 |
| 40–50 | 5 | 45 | 225 | 40 |
| **Total** | **N = 40** | | **Σfx = 1020** | |

---

## 3. Measures of central tendency

These answer "what is a typical value?".

### 3.1 Arithmetic mean

**Ungrouped:** x̄ = Σx / n

Example: 4, 7, 7, 9, 10, 12, 14 → Σx = 63, n = 7, so x̄ = 63 / 7 = **9**.

**Grouped:** x̄ = Σfx / N

From the table: x̄ = 1020 / 40 = **25.5 minutes**.

**Assumed-mean (shortcut) method:** x̄ = A + (Σfd / N) × h, where d = (x − A) / h. Use it when numbers are large. Taking A = 25 gives d = −2, −1, 0, 1, 2 and Σfd = −10 − 8 + 0 + 10 + 10 = 2. So x̄ = 25 + (2/40) × 10 = **25.5**. The same answer.

**Weighted mean:** x̄w = Σwx / Σw. Example: a student gets 80 in a 3-credit course and 60 in a 1-credit course: (80×3 + 60×1) / 4 = **75**.

**Properties:** the sum of deviations from the mean is zero, Σ(x − x̄) = 0. The mean is affected by extreme values (outliers).

### 3.2 Median

The middle value after arranging the data in order. Half the values are below it and half above.

**Ungrouped:** arrange in order. If n is odd, median = the ((n+1)/2)th value. If n is even, it is the average of the (n/2)th and (n/2 + 1)th values.

Example: 4, 7, 7, 9, 10, 12, 14 → n = 7, the 4th value is **9**.
For 3, 5, 8, 10: median = (5 + 8) / 2 = **6.5**.

**Grouped:** Median = L + ((N/2 − cf) / f) × h

- L = lower limit of the median class
- cf = cumulative frequency of the class **before** the median class
- f = frequency of the median class
- h = class width

From the table: N/2 = 20. The cumulative frequencies are 5, 13, 25..., so the 20th value is in **20–30**.
L = 20, cf = 13, f = 12, h = 10.
Median = 20 + ((20 − 13) / 12) × 10 = 20 + 5.83 = **25.83 minutes**.

The median is **not affected by outliers**. Use it for income and house prices.

### 3.3 Mode

The most frequent value.

**Ungrouped:** 4, 7, 7, 9, 10, 12, 14 → mode = **7**. A data set can have no mode, one mode, or several (bimodal).

**Grouped:** Mode = L + (f₁ − f₀) / ((f₁ − f₀) + (f₁ − f₂)) × h

- modal class = the class with the highest frequency
- f₁ = its frequency; f₀ = frequency before it; f₂ = frequency after it

From the table: modal class 20–30, f₁ = 12, f₀ = 8, f₂ = 10.
Mode = 20 + (12 − 8) / ((12 − 8) + (12 − 10)) × 10 = 20 + (4/6) × 10 = **26.67 minutes**.

**Empirical relation** (for moderately skewed data): Mode ≈ 3 Median − 2 Mean.

### 3.4 Geometric mean and harmonic mean

**Geometric mean (GM):** GM = (x₁ × x₂ × ... × xₙ)^(1/n). Use it for **growth rates and ratios**.
Example: GM of 2 and 8 = √16 = **4**.
Bank use: deposits grew 10%, then 20%. The average growth factor is √(1.10 × 1.20) = 1.149, so the average growth is about 14.9% a year, not 15%.

**Harmonic mean (HM):** HM = n / Σ(1/x). For two values, HM = 2ab / (a + b). Use it for **average speed and rates**.
Example: a car goes to Gazipur at 60 km/h and returns at 40 km/h. Average speed = 2 × 60 × 40 / (60 + 40) = **48 km/h**, not 50.

**Relation:** for positive values, AM ≥ GM ≥ HM. For two numbers, GM² = AM × HM.

### Key points

| Measure | Best when | Weakness |
|---|---|---|
| Mean | Data is symmetric, no outliers | Pulled by extreme values |
| Median | Skewed data or outliers (income, loans) | Ignores the actual size of values |
| Mode | Categories; "most common" (most-sold card type) | May not exist or may not be unique |
| GM | Growth rates, ratios | Not for zero or negative values |
| HM | Rates and speeds | Not for zero values |

---

## 4. Measures of dispersion

These answer "how spread out are the values?". Two branches can have the same average waiting time, but one can be far less predictable.

### 4.1 Range

Range = Largest − Smallest. Example: 14 − 4 = **10**.
Coefficient of range = (L − S) / (L + S) = 10 / 18 = 0.56.
Simple, but it uses only two values.

### 4.2 Quartiles and interquartile range

Quartiles split ordered data into four equal parts. Q2 is the median.

**Ungrouped:** Q1 = the ((n+1)/4)th value; Q3 = the (3(n+1)/4)th value.
For 4, 7, 7, 9, 10, 12, 14: Q1 = 2nd value = **7**; Q3 = 6th value = **12**.

**Grouped:** Qk = L + ((kN/4 − cf) / f) × h, the same pattern as the median.
From the table, Q1: N/4 = 10, which falls in 10–20 (cf before = 5, f = 8): Q1 = 10 + ((10 − 5)/8) × 10 = **16.25**.
Q3: 3N/4 = 30, in 30–40 (cf before = 25, f = 10): Q3 = 30 + ((30 − 25)/10) × 10 = **35**.

- **IQR** = Q3 − Q1 = 35 − 16.25 = 18.75
- **Quartile deviation** = (Q3 − Q1) / 2 = 9.375
- Coefficient of QD = (Q3 − Q1) / (Q3 + Q1)

**Outlier rule:** a value below Q1 − 1.5 × IQR or above Q3 + 1.5 × IQR is an outlier. This is used in box plots, and in fraud detection to flag unusual transactions.

**Deciles** split the data into 10 parts and **percentiles** into 100. Same formula with kN/10 or kN/100.

### 4.3 Mean deviation

MD = Σ|x − x̄| / n, the average absolute distance from the mean.
For 4, 7, 7, 9, 10, 12, 14 (x̄ = 9): |deviations| = 5, 2, 2, 0, 1, 3, 5 → sum 18 → MD = 18/7 = **2.57**.

### 4.4 Variance and standard deviation

**Variance** = the average of the squared deviations from the mean. **Standard deviation (SD)** = √variance, in the same unit as the data.

| | Population | Sample |
|---|---|---|
| Variance | σ² = Σ(x − μ)² / N | s² = Σ(x − x̄)² / (n − 1) |
| Shortcut | σ² = Σx²/N − μ² | |

**Ungrouped example:** 4, 7, 7, 9, 10, 12, 14 (mean 9)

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

σ² = 68 / 7 = **9.71**, σ = **3.12**. (As a sample: s² = 68 / 6 = 11.33, s = 3.37.)

**Grouped:** σ² = Σf(x − x̄)² / N, or the shortcut σ² = Σfx²/N − x̄².

From the table (x̄ = 25.5):

| x | f | (x − 25.5)² | f(x − 25.5)² |
|---|---|---|---|
| 5 | 5 | 420.25 | 2101.25 |
| 15 | 8 | 110.25 | 882.00 |
| 25 | 12 | 0.25 | 3.00 |
| 35 | 10 | 90.25 | 902.50 |
| 45 | 5 | 380.25 | 1901.25 |
| | | | **5790** |

σ² = 5790 / 40 = **144.75**, σ = √144.75 = **12.03 minutes**.

**Properties:**
- SD is never negative. It is zero only if all values are equal.
- Adding a constant to every value does **not** change the SD.
- Multiplying every value by k multiplies the SD by |k| and the variance by k².

### 4.5 Coefficient of variation (CV)

CV = (SD / Mean) × 100%. It is **relative** dispersion, with no unit, so it can compare data sets with different units or very different means.

For the table: CV = 12.03 / 25.5 × 100 = **47.2%**.

**Scenario:** Branch A's average waiting time is 20 min with SD 4 (CV = 20%). Branch B's is 30 min with SD 9 (CV = 30%). Branch A's service is **more consistent**, because the lower CV means less relative variation. In finance, CV compares the risk per unit of return of two investments.

### Key points

- Range is quick but crude. IQR ignores the extreme 25% at each end, so it resists outliers.
- SD is the most used measure. Variance = SD².
- Use (n − 1) for a sample (Bessel's correction).
- Lower CV = more consistent / less risky.

---

## 5. Skewness and kurtosis

### What happens

**Skewness** measures how lopsided a distribution is.

| Shape | Tail | Order of measures | Example |
|---|---|---|---|
| Symmetric | None | Mean = Median = Mode | Heights |
| Positive (right) skew | Long tail on the right | Mode < Median < Mean | Income, loan sizes: a few very large values |
| Negative (left) skew | Long tail on the left | Mean < Median < Mode | Marks in an easy exam |

**Karl Pearson's coefficient:** Sk = (Mean − Mode) / SD, or Sk = 3(Mean − Median) / SD.
For the table: Sk = 3(25.5 − 25.83) / 12.03 = **−0.08**: almost symmetric, a very slight left skew.

**Bowley's coefficient** (from quartiles): Sk = (Q3 + Q1 − 2Q2) / (Q3 − Q1).

**Kurtosis** measures how peaked the distribution is and how heavy its tails are. Mesokurtic = like the normal curve (kurtosis 3); leptokurtic = taller peak, heavier tails (>3); platykurtic = flatter (<3). Heavy tails matter in banking because they mean extreme losses happen more often than the normal curve predicts.

---

## 6. Correlation and regression

### 6.1 Correlation

**Correlation** measures the strength and direction of a **linear** relationship between two variables.

Karl Pearson's coefficient:

r = (nΣxy − ΣxΣy) / √[(nΣx² − (Σx)²)(nΣy² − (Σy)²)]

- r lies between −1 and +1.
- +1: perfect positive; −1: perfect negative; 0: no linear relation.
- Rough guide: |r| ≥ 0.7 strong, 0.4–0.7 moderate, below 0.4 weak.

**Example:** advertising spend x (lakh Tk) and new accounts y (hundreds) for 5 months:

| x | y | xy | x² | y² |
|---|---|---|---|---|
| 1 | 2 | 2 | 1 | 4 |
| 2 | 4 | 8 | 4 | 16 |
| 3 | 5 | 15 | 9 | 25 |
| 4 | 4 | 16 | 16 | 16 |
| 5 | 5 | 25 | 25 | 25 |
| **15** | **20** | **66** | **55** | **86** |

nΣxy − ΣxΣy = 5×66 − 15×20 = 330 − 300 = 30
nΣx² − (Σx)² = 275 − 225 = 50
nΣy² − (Σy)² = 430 − 400 = 30

r = 30 / √(50 × 30) = 30 / 38.73 = **0.77**: a strong positive correlation.

**Spearman's rank correlation:** rₛ = 1 − 6Σd² / (n(n² − 1)), where d = the difference in ranks. Use it for ranked or ordinal data.

**Remember:** correlation does not prove causation.

### 6.2 Regression

**Regression** finds the line that **predicts** y from x: ŷ = a + bx.

- b = (nΣxy − ΣxΣy) / (nΣx² − (Σx)²) (the slope, or regression coefficient)
- a = ȳ − b x̄ (the intercept)

Same example: b = 30 / 50 = **0.6**. x̄ = 3, ȳ = 4, so a = 4 − 0.6 × 3 = **2.2**.
Regression line: **ŷ = 2.2 + 0.6x**.
Prediction: with 6 lakh Tk spend, ŷ = 2.2 + 3.6 = **5.8 hundred** new accounts.
Meaning of b: each extra lakh Tk of advertising adds about 60 new accounts.

**Links between correlation and regression:**
- r² = b(y on x) × b(x on y). Each regression coefficient has the same sign as r.
- The two regression lines cross at (x̄, ȳ).
- **r²** (coefficient of determination) = the share of variation in y explained by x. Here 0.77² ≈ 0.6, so 60%.

### Key points

| Correlation | Regression |
|---|---|
| Measures the strength of a relationship | Predicts one variable from another |
| Symmetric: r(x, y) = r(y, x) | Not symmetric: y on x ≠ x on y |
| No unit, between −1 and +1 | Has units; b can be any value |

---

## 7. Probability

### 7.1 Basic rules

P(A) = favourable outcomes / total outcomes, where 0 ≤ P(A) ≤ 1.

| Rule | Formula |
|---|---|
| Complement | P(not A) = 1 − P(A) |
| Addition (any events) | P(A ∪ B) = P(A) + P(B) − P(A ∩ B) |
| Mutually exclusive | P(A ∩ B) = 0, so P(A ∪ B) = P(A) + P(B) |
| Independent | P(A ∩ B) = P(A) × P(B) |
| Conditional | P(A \| B) = P(A ∩ B) / P(B) |

**Terms:**
- **Mutually exclusive:** cannot happen together (a card is both a king and a queen).
- **Independent:** one does not change the other's chance (two separate coin tosses).
- **Exhaustive:** together they cover every outcome.

**Examples:**
- Two dice: P(sum = 7) = 6/36 = **1/6** (pairs 1-6, 2-5, 3-4, 4-3, 5-2, 6-1).
- A card from 52: P(king or heart) = 4/52 + 13/52 − 1/52 = **16/52 = 4/13**.
- A bag has 5 red and 3 blue balls; draw 2 **without replacement**: P(both red) = 5/8 × 4/7 = **20/56 = 5/14**.

### 7.2 Bayes' theorem

P(A | B) = P(B | A) × P(A) / P(B), where P(B) = P(B | A)P(A) + P(B | not A)P(not A).

**Bank scenario:** 1% of transactions are fraud. The fraud system flags 95% of fraud transactions, but also wrongly flags 5% of genuine ones. A transaction is flagged. What is the probability it is really fraud?

- P(F) = 0.01, P(flag | F) = 0.95, P(flag | genuine) = 0.05
- P(flag) = 0.95 × 0.01 + 0.05 × 0.99 = 0.0095 + 0.0495 = 0.059
- P(F | flag) = 0.0095 / 0.059 = **0.161, about 16%**

Meaning: because fraud is rare, most flags are false alarms. This is why banks review flagged transactions before blocking customers.

### 7.3 Counting (for probability)

- **Permutation** (order matters): ⁿPᵣ = n! / (n − r)!
- **Combination** (order does not matter): ⁿCᵣ = n! / (r!(n − r)!)
- Example: a 4-digit PIN from digits 0–9 with repetition has 10⁴ = 10,000 possibilities. With no repeated digit: ¹⁰P₄ = 5,040.

---

## 8. Probability distributions

### 8.1 Binomial distribution

Use it when there are **n independent trials**, each with **two outcomes** (success / failure) and the **same probability p**.

P(X = r) = ⁿCᵣ pʳ (1 − p)ⁿ⁻ʳ. Mean = np. Variance = np(1 − p).

**Example** (asked in an AP 2019 paper in this form): 10 random bits are generated, each 0 or 1 with probability 1/2.
- P(exactly 5 ones) = ¹⁰C₅ × (1/2)¹⁰ = 252 / 1024 = **0.246**
- P(at least one 1) = 1 − P(all zeros) = 1 − 1/1024 = **0.999**
- Mean number of ones = 10 × 0.5 = 5; variance = 2.5.

### 8.2 Poisson distribution

Use it for the **number of events in a fixed interval** when events are rare and independent, such as ATM breakdowns a day or calls to a hotline per minute.

P(X = r) = e^(−λ) λʳ / r!. Mean = variance = λ.

**Example:** an ATM network has on average 3 failures a day (λ = 3).
- P(no failure) = e⁻³ = **0.0498**
- P(exactly 1) = 3e⁻³ = **0.149**
- P(2 or more) = 1 − 0.0498 − 0.149 = **0.801**

The Poisson distribution approximates the binomial when n is large and p is small (λ = np).

### 8.3 Normal distribution

A symmetric, bell-shaped curve. Mean = median = mode. It is fully described by μ and σ.

**Empirical rule (68–95–99.7):** about 68% of values lie within μ ± 1σ, 95% within μ ± 2σ, and 99.7% within μ ± 3σ.

**Z-score:** z = (x − μ) / σ, the number of SDs a value is from the mean.

**Example:** daily ATM withdrawals at a branch average Tk 50 lakh, SD Tk 10 lakh. How likely is a day under Tk 70 lakh?
z = (70 − 50) / 10 = 2 → P(Z < 2) = **0.9772**. So about 2.3% of days exceed Tk 70 lakh, and the branch should plan cash for that.

Remember these z values: P(Z < 1) = 0.8413, P(Z < 1.96) = 0.975, P(Z < 2) = 0.9772, P(Z < 3) = 0.9987.

| Distribution | Type | Use | Mean | Variance |
|---|---|---|---|---|
| Binomial | Discrete | Successes in n trials | np | np(1 − p) |
| Poisson | Discrete | Rare events per interval | λ | λ |
| Normal | Continuous | Measurements around an average | μ | σ² |

---

## 9. Sampling and hypothesis testing (basics)

### Sampling methods

| Method | How | Example |
|---|---|---|
| Simple random | Every unit has an equal chance | A lottery of account numbers |
| Systematic | Every k-th unit | Every 50th transaction for audit |
| Stratified | Divide into groups, sample from each | Sample from urban and rural branches separately |
| Cluster | Pick whole groups at random | Pick 5 branches and survey all their customers |
| Convenience (non-random) | Whoever is easy to reach | Customers in the branch today |

**Sampling error** = the difference between the sample statistic and the population parameter. A bigger sample gives a smaller error. **Standard error of the mean** = σ / √n.

### Hypothesis testing

1. **H₀** (null): no effect or no difference. **H₁** (alternative): there is an effect.
2. Choose the significance level α (usually 5%).
3. Compute the test statistic, for example z = (x̄ − μ) / (σ/√n).
4. If |z| > 1.96 (two-tailed, 5%), or the p-value < α, **reject H₀**.

**Errors:** Type I = rejecting a true H₀ (a false alarm). Type II = accepting a false H₀ (missing a real effect).
Bank example: H₀ = "the transaction is genuine". Blocking a genuine customer is a Type I error; letting fraud pass is a Type II error.

---

## Formula sheet

| Measure | Formula |
|---|---|
| Mean (grouped) | Σfx / N |
| Median (grouped) | L + ((N/2 − cf)/f) × h |
| Mode (grouped) | L + (f₁ − f₀)/((f₁ − f₀) + (f₁ − f₂)) × h |
| Quartile k | L + ((kN/4 − cf)/f) × h |
| GM | (x₁x₂...xₙ)^(1/n) |
| HM | n / Σ(1/x) |
| Variance | Σf(x − x̄)²/N or Σfx²/N − x̄² |
| CV | SD / Mean × 100 |
| Pearson skewness | (Mean − Mode)/SD or 3(Mean − Median)/SD |
| Correlation r | (nΣxy − ΣxΣy) / √[(nΣx² − (Σx)²)(nΣy² − (Σy)²)] |
| Regression slope b | (nΣxy − ΣxΣy) / (nΣx² − (Σx)²) |
| Intercept a | ȳ − b x̄ |
| Bayes | P(A\|B) = P(B\|A)P(A) / P(B) |
| Binomial | ⁿCᵣ pʳ qⁿ⁻ʳ |
| Poisson | e^(−λ) λʳ / r! |
| Z-score | (x − μ) / σ |

## Practice problems (answers at the end)

1. Find the mean, median and mode of 12, 15, 11, 15, 18, 20, 15, 14.
2. Find the mean and SD of 2, 4, 6, 8, 10 (population).
3. Classes 0–20, 20–40, 40–60, 60–80, 80–100 have frequencies 4, 10, 16, 6, 4. Find the mean, median and mode.
4. Two investments: A has mean return 12% with SD 3%; B has mean 18% with SD 6%. Which is more consistent?
5. A train goes 120 km at 40 km/h and returns at 60 km/h. Find the average speed.
6. A coin is tossed 6 times. Find P(exactly 4 heads).
7. A hotline receives on average 2 calls a minute. Find P(no call in a minute).
8. x: 2, 4, 6, 8; y: 3, 7, 5, 9. Find r and the regression line of y on x.

<details>
<summary>Answers</summary>

1. Ordered: 11, 12, 14, 15, 15, 15, 18, 20. Mean = 120/8 = 15. Median = (15 + 15)/2 = 15. Mode = 15.
2. Mean = 6. Squared deviations: 16, 4, 0, 4, 16 → 40. Variance = 8, SD = 2.83.
3. N = 40, mid-values 10, 30, 50, 70, 90. Σfx = 40 + 300 + 800 + 420 + 360 = 1920 → mean = 48. Median: N/2 = 20 → class 40–60, cf before 14, f 16 → 40 + (6/16) × 20 = 47.5. Mode: 40 + (16 − 10)/((16 − 10) + (16 − 6)) × 20 = 40 + (6/16) × 20 = 47.5.
4. CV(A) = 3/12 = 25%; CV(B) = 6/18 = 33.3%. **A** is more consistent.
5. HM = 2 × 40 × 60 / 100 = **48 km/h**.
6. ⁶C₄ (1/2)⁶ = 15/64 = **0.234**.
7. e⁻² = **0.135**.
8. Σx = 20, Σy = 24, Σxy = 6 + 28 + 30 + 72 = 136, Σx² = 120, Σy² = 164, n = 4. nΣxy − ΣxΣy = 544 − 480 = 64; nΣx² − (Σx)² = 480 − 400 = 80; nΣy² − (Σy)² = 656 − 576 = 80. r = 64/80 = **0.8**. b = 64/80 = 0.8; a = 6 − 0.8 × 5 = 2 → **ŷ = 2 + 0.8x**.

</details>
