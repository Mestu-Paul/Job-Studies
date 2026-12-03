# Math & Aptitude — Notes

## What recent exams ask

- Percentages: salary split into spending heads, remainder given → find total; successive changes; price rise vs consumption.
- Profit and loss, marked price and discount.
- Simple and compound interest (yearly and half-yearly), CI − SI difference, a sum split and invested at two rates.
- Ratio and proportion, partnership, dividing an amount in a ratio.
- Ages ("how many years ago was the father 3 times the son").
- Work and time, pipes and cisterns with a leaking or emptying pipe.
- Time, speed, distance: trains crossing poles/platforms/each other, boats and streams, average speed.
- Net displacement after walking in several directions (Pythagoras).
- Averages, mixtures and alligation, number series.
- Simple algebra (evaluate 2x² + 3y², identities, linear and quadratic equations).
- Simple derivatives and definite integrals.
- Permutations and combinations (arrangements, handshakes, committees), probability (dice, cards, balls, coins).
- Puzzles (minimum weighings to find a heavier ball), logical reasoning (syllogisms, coding-decoding, direction sense, clocks, calendars).

---

## 1. Percentages

| Situation | Shortcut |
|---|---|
| x% of y | x × y / 100 (x% of y = y% of x) |
| Spends a%, b%, c% of salary, saves S | Salary = S / (1 − (a+b+c)/100) |
| Spends a% of salary, then b% of the **remainder** | Left = salary × (1 − a/100)(1 − b/100) |
| Successive changes a% then b% | Net = a + b + ab/100 (use negatives for decreases) |
| +x% then −x% | Always a net **loss** of x²/100 % |
| Price up r% → cut consumption to keep spend same | r / (100 + r) × 100 % |
| Price down r% → consumption can rise by | r / (100 − r) × 100 % |
| A is x% more than B → B is less than A by | x / (100 + x) × 100 % |

## 2. Profit, loss, discount

| Item | Formula |
|---|---|
| Profit % | (SP − CP) / **CP** × 100 |
| SP for gain g% | CP × (100 + g)/100 |
| CP from SP at loss l% | SP × 100 / (100 − l) |
| Discount % | Discount / **Marked price** × 100 |
| SP after discount | MP × (100 − d)/100 |
| Two items sold at same SP, one at x% gain, other at x% loss | Overall loss of x²/100 % |

Trap: profit % is on cost price; discount % is on marked price.

## 3. Interest

| Item | Formula |
|---|---|
| Simple interest | SI = P × R × T / 100 |
| Amount (CI) | A = P(1 + R/100)ⁿ |
| Half-yearly | Rate R/2, periods 2n |
| Quarterly | Rate R/4, periods 4n |
| CI − SI for 2 years | P(R/100)² |
| CI − SI for 3 years | P(R/100)²(3 + R/100) |
| Sum doubles by SI in T years | R = 100 / T |
| Sum becomes k times by SI | R × T = 100(k − 1) |

- Sum P split into x at r₁% and (P − x) at r₂%, total yearly SI = I → solve x·r₁ + (P − x)·r₂ = 100·I.
- 10% for 2 years CI on 1000 = 210 (multiplier 1.21). 10% half-yearly for 1 year = 5% twice → 1.1025.

## 4. Ratio, proportion, partnership

- A:B = a:b and B:C = c:d → A:B:C = ac : bc : bd.
- Divide N in ratio a:b:c → each share = N × part / (a+b+c).
- Partnership profit share ∝ capital × time.
- Mean proportional of a and b = √(ab). Third proportional to a, b = b²/a.

## 5. Ages

- Set present ages as variables; "n years ago" subtract n from **both**; "after n years" add to both.
- Difference in ages never changes.
- Example: father 40, son 12; years ago when father was 5× son: 40 − x = 5(12 − x) → x = 5.

## 6. Averages, mixtures

| Item | Formula |
|---|---|
| Average | Sum / count |
| Removed item | Old total − new total |
| First n natural numbers | Sum n(n+1)/2, average (n+1)/2 |
| Average speed, equal distances | 2xy / (x + y) |
| Alligation (cheaper : dearer) | (dearer − mean) : (mean − cheaper) |
| Add water to change ratio | Keep the unchanged quantity fixed, solve for the other |

## 7. Work and time, pipes

- A alone a days, B alone b days → together ab / (a + b) days.
- Work per day = 1 / days. Add for helpers/filling pipes, subtract for leaks/emptying pipes.
- Pipe fills in a h, with leak takes b h → leak alone empties in ab / (b − a) h.
- M₁D₁H₁ / W₁ = M₂D₂H₂ / W₂.

## 8. Time, speed, distance

| Item | Formula |
|---|---|
| km/h → m/s | × 5/18 (36 km/h = 10 m/s, 54 = 15, 72 = 20, 90 = 25) |
| m/s → km/h | × 18/5 |
| Train passes pole/person | Time = train length / speed |
| Train passes platform/bridge | (train + platform length) / speed |
| Two trains, opposite directions | Relative speed = sum; distance = sum of lengths |
| Two trains, same direction | Relative speed = difference |
| Boat: still water speed u, stream v | Down = u + v, up = u − v; u = (down + up)/2, v = (down − up)/2 |

Displacement: walk north/south and east/west separately, net each axis, then √(x² + y²). 3-4-5, 6-8-10, 5-12-13, 8-15-17 triples save time.

## 9. Algebra

| Identity | |
|---|---|
| (a + b)² | a² + 2ab + b² |
| (a − b)² | a² − 2ab + b² |
| (a + b)² − (a − b)² | 4ab |
| a² − b² | (a + b)(a − b) |
| x + 1/x = k | x² + 1/x² = k² − 2 |
| ax² + bx + c = 0 | sum of roots −b/a, product c/a; x = [−b ± √(b² − 4ac)] / 2a |

## 10. Calculus (only the basics)

| Function | Derivative | Integral |
|---|---|---|
| xⁿ | n xⁿ⁻¹ | xⁿ⁺¹/(n+1) + C (n ≠ −1) |
| 1/x | −1/x² | ln\|x\| + C |
| eˣ | eˣ | eˣ + C |
| sin x | cos x | −cos x + C |
| cos x | −sin x | sin x + C |
| constant k | 0 | kx + C |

- Definite integral: ∫ₐᵇ f(x) dx = F(b) − F(a).
- Example: ∫₀¹ (6x² + 2x) dx = [2x³ + x²]₀¹ = 3.
- Slope at a point = derivative evaluated at that x.

## 11. Number series — check in this order

1. Differences (and differences of differences).
2. Ratios (×2, ×3, ×2+1 …).
3. Squares/cubes ± k, n(n+1), primes.
4. Two interleaved series (odd and even positions).

## 12. Permutations, combinations, probability

| Item | Formula |
|---|---|
| Arrange n distinct | n! |
| Arrange n with repeats p, q … | n! / (p! q! …) |
| nPr | n! / (n − r)! (order matters) |
| nCr | n! / (r!(n − r)!) (order does not matter) |
| Handshakes among n | nC2 = n(n − 1)/2 |
| Diagonals of n-gon | n(n − 3)/2 |
| Circular arrangement of n | (n − 1)! |
| P(A or B) | P(A) + P(B) − P(A and B) |
| P(at least one) | 1 − P(none) |

- Two dice: 36 outcomes; sum 7 occurs 6 ways (most likely sum).
- Cards: 52, 4 suits × 13, 12 face cards (J, Q, K), 4 aces.
- Without replacement: multiply conditional fractions (5/8 × 4/7 …).

## 13. Puzzles and reasoning

| Topic | Remember |
|---|---|
| Heavier ball, balance scale | Minimum weighings = smallest k with 3ᵏ ≥ n (8 or 9 balls → 2; 27 → 3) |
| Clock angle | θ = \|30H − 5.5M\| (take 360 − θ if > 180) |
| Hands overlap | 11 times in 12 hours, 22 in a day |
| Calendar | Ordinary year = 52 weeks + 1 odd day; leap year = 2 odd days |
| Same year | Non-leap year: 1 Jan and 31 Dec fall on the same weekday |
| Leap year | Divisible by 4; century years only if divisible by 400 (1900 no, 2000 yes) |
| Direction | Right turn: N→E→S→W→N; left turn: N→W→S→E→N |
| Coding-decoding | Look for letter shift (+1, −1), reverse order, position numbers (A=1 … Z=26) |

### Syllogisms

| Statements | Valid conclusion |
|---|---|
| All A are B; all B are C | All A are C |
| All A are B; no B is C | No A is C |
| Some A are B | Some B are A (converse holds) |
| All A are B | Some B are A (not "all B are A") |
| All A are B; some B are C | Nothing definite about A and C |
| No A is B | No B is A |

Trap: "some" + "all" in the wrong order gives no conclusion between the end terms.
