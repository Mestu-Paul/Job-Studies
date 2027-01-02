# Arithmetic Word Problems: Every Pattern Once

The general-math part of the Bangladesh Bank written exam is worth 20 marks, and it is mostly word problems. You know this maths. The danger is a pattern you have not seen for years. This note is a **catalogue**: for each pattern you get the idea, the shortcut, one or two worked examples written the way an examiner wants them, and the trap.

**How to write a maths answer:** write the formula or the setup first, then substitute, then give the answer with units. The method earns marks even if the final number slips.

All answers are checked by script.

---

## 1. Percentage ★★★

**Idea:** a percentage is a fraction of 100. Change by r% means multiply by (1 ± r/100). Turn every change into a **multiplier**.

**Successive change.** +a% then +b% gives a net change of **a + b + ab/100** %. Use a negative sign for a decrease.

**Example 1.** A share price rises 20%, then falls 10%. What is the net change?
- Multiplier = 1.20 × 0.90 = 1.08, so the price **rises 8%**.
- By formula: 20 − 10 + (20)(−10)/100 = 8%.

**Example 2, "% more / % less".** A's salary is 25% more than B's. By what % is B's salary less than A's?
- Let B = 100, so A = 125.
- B is 25 less than A, and 25 as a share of A is 25/125 × 100 = **20%**.

**Shortcut:** if A is r% more than B, then B is **r/(100 + r) × 100 %** less than A. If the price rises r%, consumption must fall by the same amount for spending to stay the same.

**Example 3, growth and depreciation.** A server cluster costs Tk 12 lakh and depreciates 15% a year. What is it worth after 2 years?
- Value = 12,00,000 × (0.85)² = **Tk 8,67,000**.
- A population of 50,000 growing 10% a year becomes 50,000 × 1.1² = **60,500** after 2 years.

**Trap:** +20% then −20% is **not** zero. It is 1.2 × 0.8 = 0.96, a 4% loss. The percentage in "% less than A" is always **of A**, the thing you compare with.

---

## 2. Profit and loss ★★★

**Idea:** profit % is on **cost price (CP)** unless the question says otherwise. SP = CP × (1 + profit%/100).

**Example 1.** A laptop costs Tk 48,000. It is sold at 25% profit. SP = 48,000 × 1.25 = **Tk 60,000**.

**Profit on SP vs on CP.** A 20% profit on SP means profit = 20 and SP = 100, so CP = 80. On CP that is 20/80 = **25%**.

**Marked price and discount.** Discount is always on the **marked price (MP)**. SP = MP × (1 − d/100).

**Example 2.** Cost is Tk 1,600. The shop wants a 20% profit **after** giving a 20% discount. What should the marked price be?
- SP needed = 1,600 × 1.2 = 1,920.
- MP × 0.8 = 1,920, so **MP = Tk 2,400**.

**Successive discounts.** 20% then 10% gives 0.8 × 0.9 = 0.72, a **28%** total discount, not 30%.

**False weights.** A trader uses a 900 g weight for "1 kg" and sells at cost price.
- He gives 900 g and takes the price of 1,000 g.
- Gain = 100/900 × 100 = **11.11%**.
- If he also marks up 10%, gain = (1.1 × 1000/900 − 1) × 100 = **22.22%**.

**Trap:** in false-weight problems, gain is on what is **actually given** (900), not on 1,000.

---

## 3. Simple and compound interest ★★★

**Formulas:**
- SI = P × r × t / 100; amount = P + SI.
- CI amount = P(1 + r/100)ᵗ; CI = amount − P.
- Compounded n times a year: rate per period = r/n, periods = n × t.

**Example 1.** Tk 50,000 at 8% for 3 years.
- SI = 50,000 × 8 × 3 / 100 = **Tk 12,000**.
- CI = 50,000 × 1.08³ − 50,000 = 62,985.60 − 50,000 = **Tk 12,985.60**.

**Half-yearly and quarterly.** Tk 1,00,000 for 1 year:
- at 10% half-yearly: rate 5%, 2 periods; CI = 1,00,000 × 1.05² − 1,00,000 = **Tk 10,250**;
- at 12% quarterly: rate 3%, 4 periods; CI = 1,00,000 × 1.03⁴ − 1,00,000 = **Tk 12,550.88**.

**CI − SI shortcuts.** These are very common.
- 2 years: **CI − SI = P(r/100)²**
- 3 years: **CI − SI = P(r/100)²(3 + r/100)**

**Example 2.** P = Tk 80,000 at 5%.
- 2 years: 80,000 × 0.05² = **Tk 200**.
- 3 years: 80,000 × 0.0025 × 3.05 = **Tk 610**.

**Example 3, reverse.** The 2-year CI − SI is Tk 180 at 6%. Find P: P = 180 / 0.06² = **Tk 50,000**.

**Finding the rate.** Tk 30,000 grows to Tk 39,000 in 4 years at simple interest. SI = 9,000, so r = 9,000 × 100 / (30,000 × 4) = **7.5%**.

**Doubling:**
- At **SI**, money doubles when r × t = 100. Doubling in 8 years means r = **12.5%**.
- At **CI**, the rule of 72 applies: years ≈ 72/r. At 9%, that is about 8 years (exactly 8.04).
- If CI doubles money in 5 years, it becomes 4× in 10 years and **8× in 15 years**.

**Effective annual rate (EAR).** 12% a year compounded monthly: (1.01)¹² − 1 = **12.68%**. Compounded quarterly: 12.55%.

**EMI.** Banks use this on loans. **EMI = P × i × (1 + i)ⁿ / ((1 + i)ⁿ − 1)**, where i = monthly rate and n = months.

**Example 4.** A loan of Tk 5,00,000 at 12% a year for 24 months.
- i = 0.01, n = 24.
- EMI = 5,00,000 × 0.01 × 1.01²⁴ / (1.01²⁴ − 1) ≈ **Tk 23,537**.
- Total paid ≈ 23,537 × 24 ≈ Tk 5,64,882, so the interest ≈ **Tk 64,882**.

**Trap:**
- With half-yearly compounding, **halve the rate and double the periods**.
- "Amount" includes the principal; "interest" does not.

---

## 4. Ratio, partnership, mixtures ★★★

**Dividing in a ratio.** Divide Tk 72,000 in the ratio 2 : 3 : 4.
- The parts add up to 9, so one part = 8,000.
- The shares are **16,000, 24,000 and 32,000**.

**Compound ratio.** Multiply the terms. The compound of 2:3, 4:5 and 5:6 is (2×4×5) : (3×5×6) = 40 : 90 = **4 : 9**.

**Partnership.** Profit is shared in the ratio **capital × time**.

**Example 1.** A invests Tk 60,000 for 12 months. B invests Tk 90,000 for 10 months. The profit is Tk 36,000.
- A : B = 7,20,000 : 9,00,000 = 4 : 5.
- A gets 36,000 × 4/9 = **Tk 16,000**, and B gets **Tk 20,000**.

**Example 2.** A invests Tk 40,000 for the whole year. B joins **after 5 months** with Tk 60,000. The year's profit is Tk 45,000.
- A = 40,000 × 12 = 4,80,000. B = 60,000 × 7 = 4,20,000. The ratio is 8 : 7.
- A gets **Tk 24,000**, and B gets **Tk 21,000**.

**Alligation** (mixing two prices to reach a mean price):

```
   cheap 60            dear 75
            \        /
              mean 66
            /        \
   75 − 66 = 9      66 − 60 = 6
```

So cheap : dear = 9 : 6 = **3 : 2**. Rice at Tk 60/kg and Tk 75/kg mixed 3 : 2 gives Tk 66/kg.

**Replacement.** From 40 L of milk, 8 L is taken out and replaced with water, three times. Milk left = 40 × (1 − 8/40)³ = 40 × 0.8³ = **20.48 L**.

**Adding to change a ratio.** 20 L of a mix has milk : water = 3 : 1, so milk is 15 L and water is 5 L. For a 3 : 2 ratio, water must be 10 L, so **add 5 L** of water. The milk does not change, so fix the milk and scale the water.

**Trap:**
- In partnership, a late joiner's months are **12 − months late**.
- In alligation, the differences are written **crosswise**.

---

## 5. Averages ★★

**Weighted average.** 30 officers average 60 marks and 20 average 75. Overall = (30×60 + 20×75)/50 = **66**.

**A new member joins.** 10 staff average Tk 25,000. A manager joins and the average rises by Tk 1,500.
- The new total is 11 × 26,500 = 2,91,500.
- The manager earns 2,91,500 − 2,50,000 = **Tk 41,500**.
- Shortcut: 25,000 + 11 × 1,500 = 41,500.

**Replacement.** In a group of 8, a 65 kg person is replaced and the average rises 2.5 kg. The new person weighs 65 + 8 × 2.5 = **85 kg**.

**Wrong entry corrected.** The average of 40 numbers is 52, but 64 was read as 46. The correct average = 52 + (64 − 46)/40 = **52.45**.

**Trap:** when a member joins, the rise applies to the **new** count (11), not the old one (10).

---

## 6. Ages ★★

**Method:** let the present ages be unknowns. "n years ago" means subtract n from **everyone**.

**Example 1.** A father is 4 times his son's age. In 20 years he will be twice the son's age.
- 4s + 20 = 2(s + 20), so 2s = 20 and s = 10.
- **Son 10, father 40.** Check: in 20 years, 60 = 2 × 30.

**Example 2.** Two ages are in the ratio 5 : 7. Six years ago the ratio was 3 : 5.
- (5x − 6)/(7x − 6) = 3/5, so 25x − 30 = 21x − 18 and x = 3.
- **Ages 15 and 21.**

**Trap:** the **difference** between two people's ages never changes. Use that to check your answer.

---

## 7. Time and work; pipes and cisterns ★★★

**Idea:** work per day = 1/days. Add the rates of people working together. The **LCM method** avoids fractions: take the total work as the LCM of the days.

**Example 1.** A finishes a job in 12 days and B in 18 days. Together?
- LCM = 36 units. A does 3 units a day and B does 2, so together 5 units a day.
- 36/5 = **7.2 days**.

**Example 2.** A takes 12, B 15 and C 20 days.
- LCM = 60. Rates are 5 + 4 + 3 = 12 units a day.
- Together: **5 days**.

**Leaving midway.** A takes 20 days and B 30 days. They work together for 6 days, then A leaves.
- Done in 6 days = 6 × (1/20 + 1/30) = 1/2.
- B finishes the other half in 0.5 × 30 = 15 days. **Total = 21 days.**

**Efficiency.** A is 50% more efficient than B, and B alone takes 30 days.
- A takes 30/1.5 = 20 days.
- Together: 1/(1/20 + 1/30) = **12 days**.

**Pipes.** A filling pipe counts as **+**, a draining pipe or leak as **−**.
- A fills a tank in 10 h, B fills it in 15 h, and C empties it in 12 h. All open: 1/(1/10 + 1/15 − 1/12) = **12 hours**.
- A pipe fills a tank in 6 h, but with a leak it takes 8 h. The leak alone empties the full tank in 1/(1/6 − 1/8) = **24 hours**.

**Trap:** "more efficient by 50%" means **1.5 times the rate**, so the time is divided by 1.5. It does not mean 50% less time.

---

## 8. Speed, distance, time ★★★

**Basics:** distance = speed × time. To convert km/h to m/s, multiply by **5/18**; for m/s to km/h, multiply by 18/5.

**Average speed for equal distances** is the harmonic mean, **2ab/(a + b)**, not (a + b)/2.
- Dhaka to Cumilla at 60 km/h and back at 40 km/h: average = 2×60×40/100 = **48 km/h**.

**Trains.** The distance covered = the train's length plus whatever it crosses.
- A 180 m train at 54 km/h (= 15 m/s) passes a pole in 180/15 = **12 s**.
- It crosses a 270 m platform in (180 + 270)/15 = **30 s**.
- Two trains, 150 m and 200 m, at 60 and 48 km/h:
  - in opposite directions, relative speed = 108 km/h = 30 m/s, so they cross in 350/30 = **11.67 s**;
  - in the same direction, relative speed = 12 km/h = 10/3 m/s, so 350 ÷ (10/3) = **105 s**.
- A 240 m train passes a man walking at 6 km/h in the same direction in 18 s.
  - Relative speed = 240/18 m/s = 48 km/h.
  - Train speed = 48 + 6 = **54 km/h**.

**Boats.** Downstream = b + s, upstream = b − s. So b = (down + up)/2 and s = (down − up)/2.
- A boat goes 36 km upstream in 6 h (6 km/h) and 36 km downstream in 4 h (9 km/h).
- **Boat 7.5 km/h, stream 1.5 km/h.**

**Relative speed (chase).** A thief is 200 m ahead, running at 8 km/h. Police follow at 10 km/h.
- The gap closes at 2 km/h = 5/9 m/s.
- Time = 200 ÷ 5/9 = **360 s = 6 min**.

**Races.** In a 1 km race, A beats B by 100 m, or by 20 s.
- B covers the last 100 m in 20 s, so B runs at 5 m/s.
- B's time for 1 km = 200 s, so **A's time = 180 s**.

**Trap:**
- Convert the units **before** dividing.
- In train problems, forget the train's own length and the answer is wrong.

---

## 9. Clocks and calendars ★

**Clock angle** = |30H − 5.5M|. If the result is over 180°, subtract it from 360°.
- 3:40 → |90 − 220| = **130°**.
- 7:30 → |210 − 165| = **45°**.
- 4:20 → |120 − 110| = **10°**.

**Hands together between H and H+1:** at 60H/11 minutes past H. Between 4 and 5, that is 240/11 = **21 9/11 minutes past 4**.

**Calendar, odd days:**
- An ordinary year has 365 days = 52 weeks + **1** odd day. A leap year has **2**.
- So a date moves forward one weekday each year, or two across a 29 February.
- 15 January 2026 was a Thursday, so 15 January 2027 is a **Friday** (exam day).

**Leap years:** divisible by 4. A century year must be divisible by 400, so 1900 was not a leap year and 2000 was.

---

## 10. HCF and LCM word problems ★★

**The rule:**
- "Together again", "smallest number" or "at the same time" → **LCM**.
- "Largest size", "greatest number that divides" → **HCF**.

**Example 1.** Three alarms ring every 6, 8 and 12 minutes. They first ring together at 9:00.
- LCM = 24, so they ring together again at **9:24**.
- In 2 hours they ring together 120/24 + 1 = **6 times**, counting 9:00.

**Example 2.** A server room floor is 6.24 m × 4.80 m. What is the largest square tile, and how many are needed?
- HCF(624, 480) = **48 cm**.
- Tiles = (624/48) × (480/48) = 13 × 10 = **130**.

**Example 3, with remainders.** What is the greatest number that divides 1657 and 2037 leaving remainders 6 and 5?
- HCF(1651, 2032) = **127**. Subtract the remainders first.

**Example 4.** What is the smallest number that leaves remainder 3 when divided by 4, 6 and 9?
- LCM(4, 6, 9) + 3 = 36 + 3 = **39**.

**Trap:** subtract the remainders **before** the HCF, but add the remainder **after** the LCM.

---

## 11. Number problems ★

**Digits.** A two-digit number is 10a + b, and reversed it is 10b + a. The difference is always 9(a − b).
- The digits add up to 9, and reversing raises the number by 27.
- So b − a = 3 and a + b = 9, giving a = 3, b = 6. **The number is 36** (and 63 − 36 = 27).

**Consecutive numbers.** Let the middle one be x.
- Three consecutive even numbers add up to 138, so 3x = 138 and x = 46.
- **The numbers are 44, 46 and 48.**

**Trap:** consecutive **even** or **odd** numbers differ by 2, not 1.

---

## 12. Mixed practice ★★★

Try all twelve before opening the answers.

1. A salary rises 10%, rises 10% again, then falls 20%. What is the net % change?
2. An item bought for Tk 800 is sold for Tk 920. Find the profit % on CP and on SP.
3. Find the CI on Tk 2,00,000 for 2 years at 10% a year, compounded half-yearly.
4. Find CI − SI on Tk 20,000 for 3 years at 10%.
5. A takes 15 days and B takes 10. A works alone for 5 days, then B joins. What is the total time?
6. A pipe fills a tank in 4 h; with a leak it takes 5 h. How long does the leak take to empty a full tank?
7. A 240 m train passes a man walking at 6 km/h in the same direction in 18 s. Find the train's speed.
8. A boat's still-water speed is 12 km/h and the stream flows at 3 km/h. How long is a 45 km trip up and back?
9. Five numbers average 30. After one is removed, the rest average 28. What was removed?
10. What is the angle between the clock hands at 7:30?
11. Two ages add up to 60. Five years ago they were in the ratio 3 : 7. Find the ages.
12. 20 L of a mix has milk : water = 3 : 1. How much water must be added to make it 3 : 2?

<details><summary>Answers</summary>

1. 1.1 × 1.1 × 0.8 = 0.968, so a **3.2% decrease**.
2. Profit is 120. On CP: 120/800 = **15%**. On SP: 120/920 = **13.04%**.
3. 2,00,000 × 1.05⁴ − 2,00,000 = **Tk 43,101.25**.
4. 20,000 × 0.1² × 3.1 = **Tk 620**.
5. A does 5/15 = 1/3. The remaining 2/3 at (1/15 + 1/10) = 1/6 a day takes 4 days. **Total 9 days.**
6. 1/(1/4 − 1/5) = **20 hours**.
7. Relative speed = 240/18 m/s = 48 km/h, so the train goes 48 + 6 = **54 km/h**.
8. Up at 9 km/h takes 5 h; down at 15 km/h takes 3 h. **Total 8 hours.**
9. 150 − 4 × 28 = **38**.
10. |210 − 165| = **45°**.
11. a + b = 60 and 7(a − 5) = 3(b − 5), so **20 and 40**. Check: 15 : 35 = 3 : 7.
12. Milk is 15 L and water 5 L. For 3 : 2, water must be 10 L, so **add 5 L**.

</details>

---

## Formula sheet

| Topic | Formula / shortcut |
|---|---|
| Successive % change | a + b + ab/100 |
| A is r% more than B, so B is less than A by | r/(100 + r) × 100 % |
| Growth / depreciation | P(1 ± r/100)ⁿ |
| Profit on SP to profit on CP | p/(100 − p) × 100 |
| MP for a profit after a discount | MP = CP × (1 + p%) / (1 − d%) |
| Successive discounts | 1 − (1 − d₁)(1 − d₂) |
| False weight gain | (true − false)/false × 100 |
| SI | Prt/100 |
| CI | P(1 + r/100)ⁿ − P; for half-yearly, r/2 and 2n |
| CI − SI, 2 years | P(r/100)² |
| CI − SI, 3 years | P(r/100)²(3 + r/100) |
| Doubling at SI | r × t = 100 |
| Doubling at CI | about 72/r years |
| EAR | (1 + r/n)ⁿ − 1 |
| EMI | P·i·(1+i)ⁿ / ((1+i)ⁿ − 1), i = monthly rate |
| Partnership | profit ∝ capital × time |
| Alligation | cheap : dear = (dear − mean) : (mean − cheap) |
| Replacement | left = original × (1 − removed/total)ⁿ |
| Average with a new member | new value = old average + new count × rise |
| Work together | 1/T = 1/a + 1/b (leak: minus) |
| Average speed, equal distances | 2ab/(a + b) |
| km/h to m/s | × 5/18 |
| Train crossing | (L₁ + L₂)/relative speed |
| Boat | b = (down + up)/2, s = (down − up)/2 |
| Clock angle | abs(30H − 5.5M) |
| HCF with remainders | HCF of (numbers − remainders) |
| LCM with remainder r | LCM + r |
| Two-digit reversal | difference = 9(a − b) |
