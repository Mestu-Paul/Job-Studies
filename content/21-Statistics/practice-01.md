# Statistics: mixed practice 01

Ten exam-style problems covering all the chapters, roughly in order of how likely they are. Try each on paper (formula → table → values → answer with one line of meaning), then open the answer. All numbers are original and checked by script.

---

**P1 (chapter 3, ★★★).** The ages of 30 bank staff:

| Age | 10–19 | 20–29 | 30–39 | 40–49 | 50–59 |
|---|---|---|---|---|---|
| f | 3 | 7 | 12 | 5 | 3 |

Find the mean by the short-cut method, then the median and the mode.

<details><summary>Answer</summary>

- Boundaries: 9.5–19.5, 19.5–29.5, …; mid-values 14.5, 24.5, 34.5, 44.5, 54.5; h = 10.
- **Mean:** a = 34.5, u = −2, −1, 0, 1, 2.
  - Σfu = −6 − 7 + 0 + 5 + 6 = −2.
  - Mean = 34.5 + (−2/30) × 10 = **33.83 years**.
- **Median:** N/2 = 15; the cf goes 3, 10, 22, so the median class is 30–39 (L = 29.5, F = 10, f = 12).
  - Median = 29.5 + (5/12) × 10 = **33.67**.
- **Mode:** modal class 30–39, Δ₁ = 12 − 7 = 5, Δ₂ = 12 − 5 = 7.
  - Mode = 29.5 + (5/12) × 10 = **33.67**.

</details>

**P2 (chapter 4, ★★★).** For the table in P1, find the SD by the short-cut method, and the quartile deviation.

<details><summary>Answer</summary>

- **SD:** Σfu² = 12 + 7 + 0 + 5 + 12 = 36.
  - σ = 10 × √(36/30 − (−2/30)²) = 10 × √(1.2 − 0.00444) = **10.93 years**.
- **Q1:** N/4 = 7.5, which falls in 20–29 (L = 19.5, F = 3, f = 7).
  - Q1 = 19.5 + (4.5/7) × 10 = **25.93**.
- **Q3:** 3N/4 = 22.5, which falls in 30–39 (L = 29.5, F = 10, f = 12).
  - Q3 = 29.5 + (12.5/12) × 10 = **39.92**.
- **QD** = (39.92 − 25.93)/2 = **6.99**.

</details>

**P3 (chapter 4, ★★★).** Daily transactions over 5 days: branch A 120, 130, 125, 135, 140; branch B 100, 160, 90, 170, 130. Which branch is more consistent?

<details><summary>Answer</summary>

- Both means = 130.
- A: SD = 7.07, CV = **5.4%**.
- B: SD = 31.62, CV = **24.3%**.
- A has the lower CV, so **branch A is more consistent**.

</details>

**P4 (chapter 2, ★★★).** A branch's deposits: savings 45%, fixed 30%, current 15%, others 10%. Find the pie-chart angles.

<details><summary>Answer</summary>

- Savings 0.45 × 360 = **162°**
- Fixed **108°**
- Current **54°**
- Others **36°**
- Total 360° ✓

</details>

**P5 (chapter 5, ★★).** x: 1, 2, 3, 4, 5; y: 3, 5, 4, 7, 6. Find r, and the regression line of y on x.

<details><summary>Answer</summary>

- Σx = 15, Σy = 25, Σxy = 83, Σx² = 55, Σy² = 135.
- nΣxy − ΣxΣy = 415 − 375 = 40.
- nΣx² − (Σx)² = 50; nΣy² − (Σy)² = 50.
- r = 40/√(50 × 50) = **0.8**.
- b = 40/50 = 0.8; a = 5 − 0.8 × 3 = 2.6, so **ŷ = 2.6 + 0.8x**.

</details>

**P6 (chapter 5, ★★).** The two regression lines are 4x − 5y + 20 = 0 and 20x − 9y − 28 = 0. Find x̄, ȳ and r.

<details><summary>Answer</summary>

- **Means:** solve the lines together. From the first, y = (4x + 20)/5. Then 20x − 9(4x + 20)/5 = 28, so 64x = 320. Hence **x̄ = 5, ȳ = 8**.
- **Coefficients:** take the first as y on x: y = 0.8x + 4, so b_yx = 0.8. Take the second as x on y: x = 0.45y + 1.4, so b_xy = 0.45.
  - The product is 0.36 ≤ 1, so the choice is valid.
- **r** = +√0.36 = **0.6**, positive because both coefficients are positive.

</details>

**P7 (chapter 6, ★★★).** 8% of cheques contain an error. In a batch of 10 cheques, find P(no error) and P(at most one error).

<details><summary>Answer</summary>

- P(0) = 0.92¹⁰ = **0.434**.
- P(1) = 10 × 0.08 × 0.92⁹ = 0.378.
- P(≤ 1) = **0.812**.

</details>

**P8 (chapter 6, ★★).** A call centre receives 1.5 complaints an hour on average. Find P(at least 2 complaints in an hour).

<details><summary>Answer</summary>

- 1 − e^(−1.5) − 1.5e^(−1.5) = 1 − 0.223 − 0.335 = **0.442**.

</details>

**P9 (chapter 6, ★★).** Loan processing time is normal with mean 6 days and SD 1.5 days. Find P(more than 9 days) and P(between 4.5 and 7.5 days).

<details><summary>Answer</summary>

- z = (9 − 6)/1.5 = 2, so P = 1 − 0.9772 = **0.0228**.
- 4.5 to 7.5 is μ ± σ, so **0.6827**.

</details>

**P10 (chapter 6, ★★).** Branch A handles 60% of loan files with a 2% error rate; branch B handles 40% with a 5% error rate. A file with an error is found. What is the probability it came from branch B?

<details><summary>Answer</summary>

- P(error) = 0.6 × 0.02 + 0.4 × 0.05 = 0.012 + 0.020 = 0.032.
- P(B | error) = 0.020/0.032 = **0.625**.
- Even though B handles fewer files, it is the more likely source.

</details>
