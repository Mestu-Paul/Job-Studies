# 7. Sampling, Hypothesis Testing, Index Numbers and Time Series

Chapter 7 of the statistics course ([chapter map](../README.md)). These topics appear less often in a 10-mark statistics section. Learn the definitions, one table and one small calculation for each. Index numbers are the one with an easy numeric question (a price index), so they get ★★.

---

## 1. Sampling methods ★

### What happens

A bank cannot interview all 2 lakh customers, so it studies a **sample**. How the sample is chosen decides whether the results can be trusted.

| Method | How | Bank example | Note |
|---|---|---|---|
| **Simple random** | Every unit has an equal chance (a lottery, random numbers) | Pick 500 account numbers at random | The basis of the theory |
| **Systematic** | Every k-th unit after a random start; k = N/n | Every 50th transaction for audit | Easy; beware hidden cycles |
| **Stratified** | Split into groups (strata) that are alike inside; sample each | Urban and rural branches sampled separately | More precise when the groups differ |
| **Cluster** | Pick whole groups at random; study everyone in them | Pick 5 branches, survey all their customers | Cheap; less precise |
| **Multi-stage** | Sample in stages | Districts → branches → customers | Used in national surveys |
| **Convenience** (non-random) | Whoever is easy to reach | Customers in the branch today | Quick, but biased |
| **Quota / judgement** (non-random) | Fill quotas, or an expert chooses | 50 men, 50 women | Not valid for inference |

**Random (probability) sampling** lets you measure the error. **Non-random** sampling does not.

---

## 2. Sampling and non-sampling errors ★

| | Sampling error | Non-sampling error |
|---|---|---|
| Cause | Studying a part instead of the whole | Mistakes in collecting or processing: wrong answers, non-response, data-entry errors, a biased questionnaire |
| Present in a census? | No | **Yes** |
| Reduced by | A larger sample, better design | Training, a careful questionnaire, checking |

**Standard error of the mean:** SE = σ ÷ √n. Four times the sample size halves the error.

---

## 3. Hypothesis testing: the idea ★

### What happens

A claim: "the average savings balance is Tk 50,000". You sample 100 accounts and find x̄ = Tk 52,000, with σ = Tk 8,000 known. Is the claim wrong, or is this just sampling luck?

1. **H₀** (null): μ = 50,000 (no difference). **H₁** (alternative): μ ≠ 50,000.
2. Significance level α = 5%, so the two-tailed critical value is 1.96.
3. Test statistic: z = (x̄ − μ) ÷ (σ/√n) = 2,000 ÷ (8,000/10) = **2.5**.
4. |z| = 2.5 > 1.96, so **reject H₀**. The average balance differs from Tk 50,000.

| | H₀ true | H₀ false |
|---|---|---|
| Reject H₀ | **Type I error** (α): a false alarm | Correct |
| Accept H₀ | Correct | **Type II error** (β): a missed effect |

**Bank example:** H₀ = "this transaction is genuine".
- Blocking a genuine customer is a **Type I** error.
- Letting fraud through is a **Type II** error.

---

## 4. Index numbers ★★

### What happens

An **index number** measures the **relative change** of a group of items over time, against a **base period** set to 100. The consumer price index (CPI) and inflation are index numbers: "CPI = 120" means prices are 20% above the base year.

**Data:** three items in a household basket (price p in Tk, quantity q):

| Item | p₀ (base) | q₀ | p₁ (current) | q₁ |
|---|---|---|---|---|
| Rice (kg) | 40 | 10 | 50 | 8 |
| Lentils (kg) | 60 | 5 | 66 | 6 |
| Oil (litre) | 120 | 2 | 150 | 2 |

**Simple (unweighted) indices:**
- **Price relative** of each item = p₁/p₀ × 100: rice 125, lentils 110, oil 125.
- **Simple average of relatives** = (125 + 110 + 125)/3 = **120**.
- **Simple aggregative** = Σp₁/Σp₀ × 100 = 266/220 × 100 = **120.91**.

**Weighted aggregative indices.** Quantities are the weights, so important items count more.

| Index | Formula | Weights | Calculation | Value |
|---|---|---|---|---|
| **Laspeyres** | Σp₁q₀ ÷ Σp₀q₀ × 100 | Base-year quantities | 1130 ÷ 940 × 100 | **120.21** |
| **Paasche** | Σp₁q₁ ÷ Σp₀q₁ × 100 | Current-year quantities | 1096 ÷ 920 × 100 | **119.13** |
| **Fisher's ideal** | √(Laspeyres × Paasche) | Both | √(120.21 × 119.13) | **119.67** |

Working columns: p₁q₀ = 500, 330, 300 (sum 1130); p₀q₀ = 400, 300, 240 (940); p₁q₁ = 400, 396, 300 (1096); p₀q₁ = 320, 360, 240 (920).

**Meaning:** the cost of the basket rose by about **20%**.
- Laspeyres usually comes out a little **higher**: it ignores that people buy less of what became dear, like rice here.
- Fisher is called **"ideal"** because it satisfies the time-reversal and factor-reversal tests.

**Uses:** measuring inflation (CPI), adjusting salaries (dearness allowance), deflating GDP to real terms, and share price indices (DSEX).

---

## 5. Time series components ★

A **time series** is data recorded over time: monthly deposits or daily transactions. Its movement is split into four components:

| Component | Meaning | Bank example |
|---|---|---|
| **Secular trend (T)** | The long-term direction | Mobile banking use rising year after year |
| **Seasonal (S)** | Regular pattern within a year | Withdrawals peak before the two Eids and on salary days |
| **Cyclical (C)** | Multi-year boom and bust | Loan demand over the business cycle |
| **Irregular (I)** | Random, unpredictable | A flood or a strike closes branches |

**Models:** additive, Y = T + S + C + I; multiplicative, Y = T × S × C × I.
**Measuring the trend:** the freehand method, semi-averages, **moving averages**, and least squares (a regression line on time).

---

## Quick revision

| Item | One line |
|---|---|
| Stratified vs cluster | Sample **within** every group vs pick **whole** groups |
| Sampling error | Comes from studying a part; shrinks as n grows (SE = σ/√n) |
| Type I / Type II | Reject a true H₀ / accept a false H₀ |
| z test | z = (x̄ − μ)/(σ/√n); reject if \|z\| > 1.96 at 5% |
| Laspeyres / Paasche | Base quantities / current quantities as weights |
| Fisher | √(L × P), the "ideal" index |
| Time series | Trend, seasonal, cyclical, irregular |
