# Fundamentals of Statistics

The Bangladesh Bank AD (ICT) written paper has **10 marks** for "fundamentals of statistics", about **15 minutes** in the exam. Expect one question with parts, in the style of the Class 7–10 (SSC) textbook first: a frequency table, then the mean, median and mode, and perhaps the SD, CV or a graph. After that come first-course topics: correlation, regression and probability. Bangladesh Bank once asked a probability question on 10 random bits (binomial).

**How to answer:** formula → table with the working columns → values → answer with its unit → one line of meaning. The method earns marks even if the arithmetic slips.

Marks: **★★★** most likely · **★★** likely · **★** only if time.

## Chapters

| # | Chapter | What it covers | Priority |
|---|---|---|---|
| 1 | [Introduction and data](notes/01-introduction-and-data.md) | Population/sample, parameter/statistic, variable types, scales, primary/secondary data | ★★ |
| 2 | [Organising and presenting data](notes/02-organising-and-presenting-data.md) | Raw data → frequency table, class boundaries, cumulative frequency, histogram, polygon, ogive, pie, stem-and-leaf | ★★★ |
| 3 | [Central tendency](notes/03-central-tendency.md) | Mean (direct and short-cut), median, mode, weighted/combined mean, GM, HM, quartiles, deciles, percentiles | ★★★ |
| 4 | [Dispersion, skewness, kurtosis](notes/04-dispersion-skewness.md) | Range, QD, MD, SD (direct and short-cut), CV and consistency, Pearson/Bowley skewness | ★★★ |
| 5 | [Correlation and regression](notes/05-correlation-regression.md) | Scatter diagram, Pearson r, Spearman rank, the two regression lines, b_yx·b_xy = r² | ★★ |
| 6 | [Probability and distributions](notes/06-probability-distributions.md) | Rules, conditional probability, Bayes, expectation, binomial, Poisson, normal | ★★ |
| 7 | [Sampling and index numbers](notes/07-sampling-and-index-numbers.md) | Sampling methods, errors, z test idea, Laspeyres/Paasche/Fisher, time series | ★ |
| – | [Mixed practice 01](practice-01.md) | 10 exam-style problems with answers | ★★★ |

## Only 1–2 hours?

1. **Chapter 2**, sections 1–2 and 4: the frequency table, boundaries and graphs (25 min).
2. **Chapter 3**, sections 1–3: mean (short-cut), median and mode with both tables (35 min).
3. **Chapter 4**, sections 4–5: SD by the short-cut method and CV (25 min).
4. **Practice** P1–P4 (25 min).

Then, if there is time: chapter 6, sections 2 and 6 (probability rules and binomial), and chapter 5, sections 2 and 4.

## Formula sheet

| Measure | Formula |
|---|---|
| Range (SSC textbook) | (max − min) + 1; number of classes = range ÷ interval, rounded up |
| Class boundaries | Lower limit − 0.5, upper limit + 0.5 (for a gap of 1) |
| Mean (grouped) | Σfx ÷ N |
| Mean (short-cut) | a + (Σfu ÷ N) × h, with u = (x − a)/h |
| Median (grouped) | L + ((N/2 − F) ÷ f) × h |
| Mode (grouped) | L + (Δ₁ ÷ (Δ₁ + Δ₂)) × h |
| Qk / Dk / Pk | Same as the median, with the position kN/4, kN/10, kN/100 |
| Empirical relation | Mean − Mode ≈ 3(Mean − Median) |
| GM, HM | (x₁…xₙ)^(1/n); n ÷ Σ(1/x); AM ≥ GM ≥ HM |
| Quartile deviation | (Q3 − Q1)/2 |
| Variance / SD | Σf(x − x̄)²/N; short-cut σ = h√(Σfu²/N − (Σfu/N)²) |
| CV | SD ÷ Mean × 100 (lower = more consistent) |
| Pearson skewness | (Mean − Mode)/SD = 3(Mean − Median)/SD |
| Pearson r | (nΣxy − ΣxΣy) ÷ √[(nΣx² − (Σx)²)(nΣy² − (Σy)²)] |
| Spearman | 1 − 6Σd² ÷ (n(n² − 1)) |
| Regression y on x | ŷ = a + bx, b = (nΣxy − ΣxΣy)/(nΣx² − (Σx)²), a = ȳ − b x̄ |
| Link | b_yx × b_xy = r²; both lines pass through (x̄, ȳ) |
| Probability | P(A ∪ B) = P(A) + P(B) − P(A ∩ B); P(A \| B) = P(A ∩ B)/P(B) |
| Bayes | P(A \| B) = P(B \| A)P(A) ÷ P(B) |
| Binomial | ⁿCᵣ pʳ qⁿ⁻ʳ; mean np, variance npq |
| Poisson | e^(−λ)λʳ/r!; mean = variance = λ |
| Normal | z = (x − μ)/σ; 68–95–99.7 |
| Index numbers | Laspeyres Σp₁q₀/Σp₀q₀ × 100; Paasche Σp₁q₁/Σp₀q₁ × 100; Fisher √(L × P) |

## Related

- Counting (permutations and combinations): [math: permutation, combination and probability](../20-Math/notes/02-permutation-combination-probability.md).
- English terms for maths questions: [math English terms](../20-Math/notes/01-math-english-terms.md).
