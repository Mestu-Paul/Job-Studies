# Calculus for the Written Exam: Limits, Derivatives, Integrals

The Bangladesh Bank AD (ICT) 2025 paper had a **definite integral** in the general math part. This note collects every pattern you are likely to meet, so you see each one once before the exam. Each pattern gives:
- the idea,
- the formula,
- a worked example with the steps an examiner wants to see,
- and a **Trap** line.

All answers were checked numerically by script.

**How to write a math answer:** write the formula or rule first, then substitute, then simplify, then box the answer. Method marks come even if the last number slips.

---

## 1. Limits ★★

### 1.1 Direct substitution

If putting the value in gives a normal number, that number is the limit.

**Example.** lim(x→2) (x² + 3x − 1) = 4 + 6 − 1 = **9**.

### 1.2 The 0/0 form: factor and cancel

If substitution gives 0/0, factor the top and bottom, cancel the common factor, then substitute.

**Example 1.** lim(x→3) (x² − 9)/(x − 3)
= lim(x→3) (x − 3)(x + 3)/(x − 3)
= lim(x→3) (x + 3) = **6**.

**Example 2.** lim(x→2) (x² − 5x + 6)/(x² − 4)
= lim (x − 2)(x − 3) / ((x − 2)(x + 2))
= (2 − 3)/(2 + 2) = **−1/4**.

**Trap:** you may cancel (x − a) only because x → a means x ≠ a. Never write "0/0 = 1".

### 1.3 Square roots: rationalise

Multiply the top and bottom by the conjugate.

**Example.** lim(x→0) (√(x + 9) − 3)/x
= lim (√(x+9) − 3)(√(x+9) + 3) / (x(√(x+9) + 3))
= lim (x + 9 − 9) / (x(√(x+9) + 3))
= lim 1/(√(x+9) + 3) = 1/(3 + 3) = **1/6**.

### 1.4 Trigonometric limits

Standard results (x in **radians**):
- lim(x→0) sin x / x = 1
- lim(x→0) tan x / x = 1
- lim(x→0) (1 − cos x)/x² = 1/2

**Example 1.** lim(x→0) sin 5x / x = lim 5 · (sin 5x)/(5x) = 5 · 1 = **5**.

**Example 2.** lim(x→0) sin 3x / sin 7x = lim [(sin 3x)/(3x) · 3x] / [(sin 7x)/(7x) · 7x] = **3/7**.

**Trap:** the rule needs the same expression inside sin and in the denominator. So sin 5x / x needs the × 5 / 5 step.

### 1.5 The number e

- lim(n→∞) (1 + 1/n)ⁿ = e ≈ 2.718
- lim(n→∞) (1 + k/n)ⁿ = eᵏ
- lim(x→0) (1 + kx)^(1/x) = eᵏ

**Example.**
- lim(n→∞) (1 + 3/n)ⁿ = **e³**
- lim(x→0) (1 + 2x)^(1/x) = **e²**

### 1.6 Limits at infinity and L'Hôpital's rule

For a ratio of polynomials as x → ∞, divide by the highest power of x:
- same degree: the limit is the ratio of the leading coefficients;
- top degree lower: the limit is 0;
- top degree higher: the limit is ∞.

**Example.** lim(x→∞) (3x² + 2)/(5x² − x) = **3/5**.

**L'Hôpital:** if the form is 0/0 or ∞/∞, then lim f/g = lim f′/g′. Repeat if needed.

**Example.** lim(x→0) (eˣ − 1 − x)/x². This is 0/0.
- Differentiate once: lim (eˣ − 1)/(2x). Still 0/0.
- Again: lim eˣ/2 = **1/2**.

**Trap:** differentiate the top and bottom **separately**, not by the quotient rule.

---

## 2. Differentiation rules ★★★

| Function | Derivative |
|---|---|
| xⁿ | n xⁿ⁻¹ |
| constant c | 0 |
| eˣ | eˣ |
| aˣ | aˣ ln a |
| ln x | 1/x |
| sin x | cos x |
| cos x | −sin x |
| tan x | sec² x |
| √x | 1/(2√x) |
| 1/x | −1/x² |

| Rule | Formula |
|---|---|
| Sum | (u + v)′ = u′ + v′ |
| Product | (uv)′ = u′v + uv′ |
| Quotient | (u/v)′ = (u′v − uv′)/v² |
| Chain | d/dx f(g(x)) = f′(g(x)) · g′(x) |

**Worked examples**

| y | dy/dx | Rule |
|---|---|---|
| (2x + 1)⁵ | 5(2x + 1)⁴ · 2 = **10(2x + 1)⁴** | Chain |
| x² eˣ | 2x eˣ + x² eˣ = **eˣ(x² + 2x)** | Product |
| ln(x² + 1) | **2x/(x² + 1)** | Chain, with ln |
| (x + 1)/(x − 1) | [(1)(x − 1) − (x + 1)(1)]/(x − 1)² = **−2/(x − 1)²** | Quotient |
| sin(3x²) | **6x cos(3x²)** | Chain |

**Implicit differentiation.** Differentiate both sides with respect to x, writing dy/dx each time you differentiate y.

*Example:* x² + y² = 25.
- 2x + 2y (dy/dx) = 0, so dy/dx = −x/y.
- At (3, 4) the slope is **−3/4**.

**Second derivative.** Differentiate twice.
- y = x³ − 6x²: y′ = 3x² − 12x, y″ = 6x − 12.
- Use y″ to test max/min (section 3.2).

**Trap:** in the chain rule people forget the inner derivative. d/dx (2x + 1)⁵ is **not** 5(2x + 1)⁴.

---

## 3. Applications of derivatives ★★★

### 3.1 Slope and tangent line

The slope of the tangent at x = a is m = f′(a). The line is y − y₁ = m(x − x₁).

**Example.** Find the tangent to y = x³ − 2x + 1 at x = 1.
- y(1) = 1 − 2 + 1 = 0, so the point is (1, 0).
- y′ = 3x² − 2, so m = 3 − 2 = 1.
- Tangent: y − 0 = 1(x − 1), which gives **y = x − 1**.

### 3.2 Maximum and minimum

**Steps:**
1. Set f′(x) = 0 and solve for the critical points.
2. Check f″(x): if it is **negative**, the point is a **maximum**; if **positive**, a **minimum**.
3. Put the value back in to get the max or min value.

**Example 1 (profit).** A branch's monthly profit (in thousand Tk) for x hundred accounts opened is P(x) = −2x² + 120x − 1000. Find the x that maximises profit, and the maximum profit.
- P′(x) = −4x + 120 = 0 gives **x = 30**.
- P″(x) = −4 < 0, so this is a maximum.
- P(30) = −2(900) + 3600 − 1000 = **800** thousand Tk.

**Example 2 (area).** 200 m of fencing encloses a rectangle against a straight wall (the wall side needs no fence). Find the largest area.
- Let the two sides perpendicular to the wall be x each; the side parallel to the wall is 200 − 2x.
- A(x) = x(200 − 2x) = 200x − 2x².
- A′ = 200 − 4x = 0 gives x = 50. A″ = −4 < 0, so this is a maximum.
- Area = 50 × 100 = **5000 m²**.

**Trap:** always state the second-derivative check. Without it, the examiner cannot tell whether you found a max or a min.

### 3.3 Rate of change

Use dA/dt = (dA/dr)(dr/dt).

**Example.** A circle's radius grows at 2 cm/s. How fast does the area grow when r = 5 cm?
- A = πr², so dA/dt = 2πr (dr/dt) = 2π(5)(2) = **20π cm²/s** ≈ 62.8 cm²/s.

---

## 4. Integration: standard forms ★★★

Integration is the reverse of differentiation. Add **+ C** to every indefinite integral.

| ∫ f(x) dx | Result |
|---|---|
| xⁿ (n ≠ −1) | xⁿ⁺¹/(n + 1) |
| 1/x | ln\|x\| |
| eˣ | eˣ |
| e^(ax) | e^(ax)/a |
| aˣ | aˣ/ln a |
| sin x | −cos x |
| cos x | sin x |
| sec² x | tan x |
| 1/(1 + x²) | tan⁻¹ x |
| 1/√(1 − x²) | sin⁻¹ x |
| 1/(x² − a²) | (1/2a) ln\|(x − a)/(x + a)\| |

**Trap:** ∫ 1/x dx = ln|x|, **not** x⁰/0.

---

## 5. Integration techniques ★★★

### 5.1 Substitution

Look for a function **and its derivative** together. Let u be the inside function.

**Example 1.** ∫ 2x(x² + 1)⁴ dx.
- Let u = x² + 1, so du = 2x dx.
- ∫ u⁴ du = u⁵/5 + C = **(x² + 1)⁵/5 + C**.

**Example 2.** ∫ x/(x² + 4) dx.
- Let u = x² + 4, so du = 2x dx and x dx = du/2.
- (1/2) ∫ du/u = **(1/2) ln(x² + 4) + C**.

### 5.2 Integration by parts

∫ u dv = uv − ∫ v du.

Choose u by **LIATE**, taking whichever comes first: Log, Inverse trig, Algebraic, Trig, Exponential.

**Example 1.** ∫ x eˣ dx.
- u = x (algebraic), dv = eˣ dx, so du = dx and v = eˣ.
- = x eˣ − ∫ eˣ dx = **eˣ(x − 1) + C**.

**Example 2.** ∫ x ln x dx.
- u = ln x (log comes first), dv = x dx, so du = dx/x and v = x²/2.
- = (x²/2) ln x − ∫ (x²/2)(1/x) dx
- = **(x²/2) ln x − x²/4 + C**.

**Trap:** with ln x always take u = ln x. You cannot integrate ln x easily as dv.

### 5.3 Partial fractions

Split a fraction whose denominator factors.

**Example.** ∫ dx / ((x − 1)(x + 2)).
- Write 1/((x − 1)(x + 2)) = A/(x − 1) + B/(x + 2), so 1 = A(x + 2) + B(x − 1).
- Put x = 1: 1 = 3A, so A = 1/3. Put x = −2: 1 = −3B, so B = −1/3.
- ∫ = (1/3) ln|x − 1| − (1/3) ln|x + 2| + C = **(1/3) ln|(x − 1)/(x + 2)| + C**.

### 5.4 Trigonometric powers

Use the double-angle identities: sin² x = (1 − cos 2x)/2 and cos² x = (1 + cos 2x)/2.

**Example.** ∫ sin² x dx = ∫ (1 − cos 2x)/2 dx = **x/2 − (sin 2x)/4 + C**.

---

## 6. Definite integrals and their properties ★★★

∫ₐᵇ f(x) dx = F(b) − F(a), where F is any antiderivative. No + C is needed.

**Useful properties**

| Property | Use |
|---|---|
| ∫ₐᵇ f = −∫ᵇₐ f | Swapping the limits changes the sign |
| ∫ₐᵇ f = ∫ₐᶜ f + ∫ᶜᵇ f | Split at a point (for \|x\| or piecewise functions) |
| ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a − x) dx | The "King's property": adds two forms to cancel the hard part |
| f odd (f(−x) = −f(x)): ∫₋ₐᵃ f = 0 | x³, sin x, x cos x |
| f even (f(−x) = f(x)): ∫₋ₐᵃ f = 2∫₀ᵃ f | x², cos x, \|x\| |

**Example, the King's property.** I = ∫₀^(π/2) sin x/(sin x + cos x) dx.
- Replace x by π/2 − x: since sin(π/2 − x) = cos x, I = ∫₀^(π/2) cos x/(cos x + sin x) dx.
- Add the two forms: 2I = ∫₀^(π/2) 1 dx = π/2, so **I = π/4**.

**Example, odd and even.**
- ∫₋₂² x³ dx = **0** (odd function).
- ∫₋₁¹ x² dx = 2 ∫₀¹ x² dx = 2 · 1/3 = **2/3**.

**Trap:** with substitution in a definite integral, **change the limits too**, or go back to x before substituting the limits.

---

## 7. Area under and between curves ★★

- The area between y = f(x) and the x-axis from a to b is ∫ₐᵇ f(x) dx, when f ≥ 0.
- The area between two curves is ∫ₐᵇ [top − bottom] dx, where a and b are the points where the curves meet.

**Example 1.** The area under y = x² from 0 to 3 is [x³/3]₀³ = **9** square units.

**Example 2.** The area between y = 4 − x² and the x-axis.
- The curve meets the axis at 4 − x² = 0, so x = ±2.
- ∫₋₂² (4 − x²) dx = [4x − x³/3]₋₂² = (8 − 8/3) − (−8 + 8/3) = **32/3** square units.

**Example 3.** The area between y = x and y = x².
- They meet at x = x², so x = 0 and x = 1. On (0, 1), x > x², so y = x is on top.
- ∫₀¹ (x − x²) dx = 1/2 − 1/3 = **1/6** square units.

**Trap:** if the curve goes below the axis, the integral of that part is negative. Split at the roots and add absolute values.

---

## 8. Drill: six exam-style definite integrals ★★★

Write every step as shown.

**D1.** ∫₁² (3x² + 2x) dx
= [x³ + x²]₁² = (8 + 4) − (1 + 1) = **10**.

**D2.** ∫₀¹ x eˣ dx. By parts, ∫ x eˣ dx = eˣ(x − 1).
= [eˣ(x − 1)]₀¹ = (e¹ · 0) − (e⁰ · (−1)) = 0 + 1 = **1**.

**D3.** ∫₀^(π/2) sin² x dx
= [x/2 − sin 2x/4]₀^(π/2) = (π/4 − 0) − (0 − 0) = **π/4** ≈ 0.785.

**D4.** ∫₀¹ x/(x² + 1) dx. Substitute u = x² + 1: when x = 0, u = 1; when x = 1, u = 2.
= (1/2) ∫₁² du/u = (1/2)[ln u]₁² = **(1/2) ln 2** ≈ 0.347.

**D5.** ∫₁ᵉ ln x dx. By parts with u = ln x, dv = dx: ∫ ln x dx = x ln x − x.
= [x ln x − x]₁ᵉ = (e · 1 − e) − (0 − 1) = **1**.

**D6.** ∫₀³ x√(x + 1) dx. Let u = x + 1, so x = u − 1 and dx = du; the limits become 1 to 4.
= ∫₁⁴ (u − 1) u^(1/2) du = ∫₁⁴ (u^(3/2) − u^(1/2)) du
= [(2/5) u^(5/2) − (2/3) u^(3/2)]₁⁴
= (2/5 · 32 − 2/3 · 8) − (2/5 − 2/3)
= (64/5 − 16/3) + 4/15
= 112/15 + 4/15 = **116/15** ≈ 7.733.

---

## 9. Practice ★★★

1. lim(x→4) (x² − 16)/(x − 4)
2. lim(x→0) sin 4x / tan 2x
3. lim(x→0) (√(1 + x) − 1)/x
4. d/dx [x³ ln x]
5. d/dx [e^(2x) sin x]
6. The tangent to y = x² + 3x at x = 1
7. Two positive numbers add to 20. Find them so that their product is the largest.
8. ∫₀² (x³ − x) dx
9. ∫₀¹ 2x e^(x²) dx
10. The area between y = x² and y = 2x

<details><summary>Answers</summary>

1. Factor: (x − 4)(x + 4)/(x − 4) = x + 4, giving **8**.
2. (sin 4x/4x · 4x) / (tan 2x/2x · 2x) = 4/2 = **2**.
3. Rationalise: 1/(√(1 + x) + 1), giving **1/2**.
4. Product rule: **3x² ln x + x²**.
5. Product and chain: **e^(2x)(2 sin x + cos x)**.
6. y(1) = 4 and slope = 2(1) + 3 = 5, so y − 4 = 5(x − 1), giving **y = 5x − 1**.
7. P = x(20 − x), P′ = 20 − 2x = 0, so x = 10, and P″ = −2 < 0 confirms a maximum. The numbers are **10 and 10**, with product 100.
8. [x⁴/4 − x²/2]₀² = 4 − 2 = **2**.
9. Let u = x², du = 2x dx; the limits become 0 to 1. So ∫₀¹ eᵘ du = **e − 1** ≈ 1.718.
10. They meet at x² = 2x, so x = 0 and x = 2. Then ∫₀² (2x − x²) dx = 4 − 8/3 = **4/3**.

</details>

---

## Formula sheet

| Topic | Formula |
|---|---|
| Trig limits | sin x/x → 1, tan x/x → 1, (1 − cos x)/x² → 1/2 (x → 0) |
| e limits | (1 + k/n)ⁿ → eᵏ; (1 + kx)^(1/x) → eᵏ |
| L'Hôpital | 0/0 or ∞/∞: lim f/g = lim f′/g′ |
| Product / quotient | (uv)′ = u′v + uv′; (u/v)′ = (u′v − uv′)/v² |
| Chain | d/dx f(g(x)) = f′(g(x)) g′(x) |
| Tangent | y − y₁ = f′(x₁)(x − x₁) |
| Max / min | f′ = 0; f″ < 0 means max, f″ > 0 means min |
| Power integral | ∫ xⁿ dx = xⁿ⁺¹/(n + 1) + C, n ≠ −1 |
| By parts | ∫ u dv = uv − ∫ v du (LIATE) |
| sin², cos² | (1 ∓ cos 2x)/2 |
| King's property | ∫₀ᵃ f(x) dx = ∫₀ᵃ f(a − x) dx |
| Odd / even | ∫₋ₐᵃ odd = 0; ∫₋ₐᵃ even = 2∫₀ᵃ |
| Area between curves | ∫ₐᵇ (top − bottom) dx |
