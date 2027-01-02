# 5. Correlation and Regression

Chapter 5 of the statistics course ([chapter map](../README.md)). It answers two questions about **two** variables:
- **Correlation:** do they move together, and how strongly?
- **Regression:** if I know one, what is my best guess for the other?

A typical question gives 5–8 pairs and asks for r and the regression line. The table method below makes it mechanical.

---

## 1. Scatter diagram ★★

### What happens

Plot each pair (x, y) as a dot. The cloud of dots shows the relationship before any formula.

```
 Positive             Negative             None
 y |        •         y | •                y |  •    •
   |      • •           |  • •               |     •   •
   |   • •              |     • •            | •   •
   | •                  |        • •         |    •   •
   +---------- x        +---------- x        +---------- x
 ad spend vs         interest rate vs      customer age vs
 new accounts        loan demand           PIN digit sum
```

---

## 2. Karl Pearson's correlation coefficient r ★★

### What happens

**r = (nΣxy − ΣxΣy) ÷ √[(nΣx² − (Σx)²)(nΣy² − (Σy)²)]**

| Value of r | Meaning |
|---|---|
| +1 | Perfect positive: all points on a rising line |
| 0.7 to 1 | Strong positive |
| 0.4 to 0.7 | Moderate |
| 0 to 0.4 | Weak |
| 0 | No **linear** relation (there may still be a curved one) |
| −1 | Perfect negative |

**r always lies between −1 and +1.** An answer of 1.3 means an arithmetic mistake.

**Worked example.** Advertising spend x (lakh Tk) and new accounts y (hundreds) over 5 months:

| x | y | xy | x² | y² |
|---|---|---|---|---|
| 1 | 2 | 2 | 1 | 4 |
| 2 | 4 | 8 | 4 | 16 |
| 3 | 5 | 15 | 9 | 25 |
| 4 | 4 | 16 | 16 | 16 |
| 5 | 5 | 25 | 25 | 25 |
| **15** | **20** | **66** | **55** | **86** |

n = 5.
- nΣxy − ΣxΣy = 330 − 300 = **30**
- nΣx² − (Σx)² = 275 − 225 = **50**
- nΣy² − (Σy)² = 430 − 400 = **30**

r = 30 ÷ √(50 × 30) = 30 ÷ 38.73 = **0.77**: a **strong positive** correlation.

**Properties:**
- r has no unit.
- r(x, y) = r(y, x).
- r does not change if you add a constant to x or y, or multiply by a positive constant. So you may shift and scale the data first to make the numbers small.
- **Correlation is not causation.** Ice-cream sales and drowning both rise in summer, but neither causes the other.

### Key points

- Five columns: x, y, xy, x², y². Then three brackets, then r.
- |r| ≤ 1; the sign is the direction and the size is the strength.

---

## 3. Spearman's rank correlation ★★

### What happens

Use it when the data are **ranks** (ordinal), such as two judges ranking candidates, or when you only trust the order, not the exact values.

**rₛ = 1 − 6Σd² ÷ (n(n² − 1))**, where d = the difference between the two ranks of each item.

**Example.** Two managers rank 6 branches for service quality:

| Branch | Manager 1 | Manager 2 | d | d² |
|---|---|---|---|---|
| A | 1 | 2 | −1 | 1 |
| B | 2 | 1 | 1 | 1 |
| C | 3 | 4 | −1 | 1 |
| D | 4 | 3 | 1 | 1 |
| E | 5 | 6 | −1 | 1 |
| F | 6 | 5 | 1 | 1 |
| | | | | **Σd² = 6** |

rₛ = 1 − (6 × 6) ÷ (6 × 35) = 1 − 36/210 = **0.83**: the managers broadly agree.

**Tied values** get the average of the ranks they occupy. Two values sharing 2nd and 3rd place both get 2.5.

**Check:** Σd must be 0.

---

## 4. Regression lines ★★

### What happens

Correlation says "they move together". **Regression** draws the **best-fit straight line**, so you can predict. "Best fit" means the **least squares** line: the sum of the squared vertical errors is as small as possible.

**Regression of y on x** (predict y from x): ŷ = a + bx
- b = b_yx = (nΣxy − ΣxΣy) ÷ (nΣx² − (Σx)²): the slope, or **regression coefficient**
- a = ȳ − b x̄

Same data: b = 30/50 = **0.6**; x̄ = 3, ȳ = 4; a = 4 − 0.6 × 3 = **2.2**.
**ŷ = 2.2 + 0.6x.**
- **Prediction:** with a spend of 6 lakh Tk, ŷ = 2.2 + 3.6 = **5.8 hundred** new accounts.
- **Meaning of b:** each extra lakh Tk of advertising brings about 60 more accounts.

**Regression of x on y** (predict x from y): x̂ = a′ + b′y
- b′ = b_xy = (nΣxy − ΣxΣy) ÷ (nΣy² − (Σy)²) = 30/30 = **1**
- x̂ = x̄ + b_xy(y − ȳ) = 3 + 1 × (y − 4), so **x̂ = y − 1**.

**Why two lines?** Predicting y from x minimises the errors in y; predicting x from y minimises the errors in x. The lines are the **same only if r = ±1**.

**Other forms of the slope:** b_yx = r × σy/σx. Here σx = 1.414 and σy = 1.095, so b_yx = 0.775 × 1.095/1.414 = 0.6 ✓.

### The four facts examiners love

1. **b_yx × b_xy = r²**. Here 0.6 × 1 = 0.6, so r = √0.6 = 0.77 ✓.
2. r has the **same sign** as both regression coefficients.
3. Both lines pass through **(x̄, ȳ)**, so solving the two lines together gives the means.
4. **r²** (the coefficient of determination) = the share of the variation in y explained by x. Here r² = **0.6**, so 60% of the variation in new accounts is explained by advertising.

### Classic question: given the two lines, find the means and r

The lines are 3x + 2y = 26 and 6x + y = 31.
- **Means:** solve them together. From the second, y = 31 − 6x. Substituting, 3x + 62 − 12x = 26, so x = 4 and y = 7. Hence **x̄ = 4, ȳ = 7**.
- **Which line is which?** Try the first as y on x: y = 13 − 1.5x, so b_yx = −1.5. Then the second is x on y: x = (31 − y)/6, so b_xy = −1/6.
  - The product is 0.25 ≤ 1, so the choice is valid. (If the product came out above 1, swap the roles.)
- **r** = −√0.25 = **−0.5**, negative because both coefficients are negative.

### Key points

| Correlation | Regression |
|---|---|
| Strength and direction of the relation | Predicts one variable from the other |
| Symmetric: r(x, y) = r(y, x) | Two different lines: y on x and x on y |
| No unit; −1 to +1 | Has units; b can be any value |

**Exam line:** "Correlation measures the degree of linear association between two variables, while regression gives the equation for estimating one variable from the other; b_yx × b_xy = r²."

---

## 5. Practice ★★

1. x: 2, 4, 6, 8; y: 3, 7, 5, 9. Find r and the regression line of y on x. Predict y when x = 10.
2. Ranks by two examiners for 5 candidates: (1, 3), (2, 1), (3, 2), (4, 5), (5, 4). Find Spearman's rₛ.

<details>
<summary>Answers</summary>

1. Σx = 20, Σy = 24, Σxy = 136, Σx² = 120, Σy² = 164, n = 4.
   - nΣxy − ΣxΣy = 544 − 480 = 64.
   - nΣx² − (Σx)² = 480 − 400 = 80.
   - nΣy² − (Σy)² = 656 − 576 = 80.
   - r = 64/√(80 × 80) = **0.8**.
   - b = 64/80 = 0.8; a = 6 − 0.8 × 5 = 2, so **ŷ = 2 + 0.8x**.
   - At x = 10: ŷ = **10**.
2. d = −2, 1, 1, −1, 1, so Σd² = 4 + 1 + 1 + 1 + 1 = 8.
   - rₛ = 1 − 48/(5 × 24) = 1 − 0.4 = **0.6**.

</details>

---

## Quick revision

| Item | Formula |
|---|---|
| Pearson r | (nΣxy − ΣxΣy)/√[(nΣx² − (Σx)²)(nΣy² − (Σy)²)] |
| Spearman | 1 − 6Σd²/(n(n² − 1)) |
| y on x | ŷ = a + bx, b = (nΣxy − ΣxΣy)/(nΣx² − (Σx)²), a = ȳ − b x̄ |
| x on y | x̂ = x̄ + b_xy(y − ȳ), b_xy = (nΣxy − ΣxΣy)/(nΣy² − (Σy)²) |
| Link | b_yx × b_xy = r²; same sign; lines meet at (x̄, ȳ) |
| r² | Share of the variation in y explained by x |
