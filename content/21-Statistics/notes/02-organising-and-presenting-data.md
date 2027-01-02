# 2. Organising and Presenting Data

Chapter 2 of the statistics course ([chapter map](../README.md)). This is the **Class 7–10 (SSC) core**: make a frequency table from raw data, then draw a histogram, frequency polygon, ogive or pie chart. It is the most likely base of the 10-mark statistics question, usually followed by "find the mean, median and mode" (chapter 3).

---

## 1. From raw data to a frequency table ★★★

### What happens

You are given a messy list, the **raw data**. Marks of 20 students:

45, 52, 38, 61, 47, 52, 70, 55, 49, 52, 63, 41, 58, 52, 66, 44, 57, 50, 39, 68

Nobody can see a pattern in this. A **frequency distribution** groups the values into **classes** and counts how many fall in each.

**Step 1: Range.** The textbook (SSC) uses **Range = (highest − lowest) + 1** = (70 − 38) + 1 = **33**.
University books often use highest − lowest = 32. In an SSC-style question, write the formula you use.

**Step 2: Number of classes** = Range ÷ class interval. With interval 10: 33 ÷ 10 = 3.3, so take **4 classes**. Always round **up**, so that no value is left out.

(University books sometimes use **Sturges' rule**, k = 1 + 3.322 log₁₀ N. For N = 40 that gives 6.3, so about 6 classes.)

**Step 3: Write the classes, starting at or just below the lowest value:** 35–44, 45–54, 55–64, 65–74.

**Step 4: Tally.** Go through the raw data **once**, putting a mark (I) in the row of each value. Every fifth mark is drawn across the previous four, written here as IIII/ (a bundle of five). Then count.

| Class | Tally | Frequency (f) |
|---|---|---|
| 35–44 | IIII | 4 |
| 45–54 | IIII/ III | 8 |
| 55–64 | IIII/ | 5 |
| 65–74 | III | 3 |
| **Total** | | **20** |

**Check:** the total of f must equal the number of raw values (20).

### The vocabulary of a frequency table

| Term | Meaning | For class 45–54 above |
|---|---|---|
| Class limits | The numbers written in the class | Lower 45, upper 54 |
| Class interval / width (h) | Size of the class | 10 |
| Mid-value (x) | (lower + upper) ÷ 2 | 49.5 |
| Frequency (f) | How many values fall in it | 8 |
| Relative frequency | f ÷ N | 8/20 = 0.4 (40%) |
| Cumulative frequency (cf) | Running total from the top | 4 + 8 = 12 |

### Key points

- Range (textbook) = (max − min) + 1; classes = range ÷ interval, rounded **up**.
- Tally in one pass; the total must match the count of raw values.

---

## 2. Gaps between classes: class boundaries ★★★

### What happens

Classes like 31–40, 41–50 leave a **gap**: where does 40.6 go? For graphs, the median and the mode, the classes must **touch**. So convert the limits to **class boundaries**:
- half the gap is 0.5;
- subtract 0.5 from each lower limit and add 0.5 to each upper limit.

Marks of 50 students (this table is used again in chapters 3 and 4):

| Class | Boundaries | f | Mid x | cf (less than) |
|---|---|---|---|---|
| 31–40 | 30.5–40.5 | 6 | 35.5 | 6 |
| 41–50 | 40.5–50.5 | 10 | 45.5 | 16 |
| 51–60 | 50.5–60.5 | 15 | 55.5 | 31 |
| 61–70 | 60.5–70.5 | 11 | 65.5 | 42 |
| 71–80 | 70.5–80.5 | 8 | 75.5 | 50 |
| | | **50** | | |

- The mid-value is the same from limits or boundaries: (31 + 40) ÷ 2 = (30.5 + 40.5) ÷ 2 = 35.5.
- Class width h = 40.5 − 30.5 = **10**. Do not compute it as 40 − 31 = 9, which is a common mistake.

**Continuous classes** written as 0–10, 10–20, ... have no gap. The convention is "10 belongs to 10–20" (the lower limit is included). Use them as they are.

### Key points

- Gap of 1 → boundaries ± 0.5. A gap of 0.1 would need ± 0.05.
- Use boundaries for the histogram, the ogive, the median and the mode.

---

## 3. Cumulative frequency: "less than" and "more than" ★★

### What happens

Cumulative frequency answers: "how many students scored **below** 60.5?"

| Upper boundary | Less-than cf | | Lower boundary | More-than cf |
|---|---|---|---|---|
| less than 40.5 | 6 | | 30.5 or more | 50 |
| less than 50.5 | 16 | | 40.5 or more | 44 |
| less than 60.5 | 31 | | 50.5 or more | 34 |
| less than 70.5 | 42 | | 60.5 or more | 19 |
| less than 80.5 | 50 | | 70.5 or more | 8 |

- Less-than cf: add down from the top.
- More-than cf: start at N and subtract each frequency.
- 31 students scored below 60.5, and 19 scored 60.5 or more. 31 + 19 = 50 ✓.

---

## 4. Graphs ★★★

### What happens

Choose the graph by the type of data.

| Graph | Use it for | How to draw |
|---|---|---|
| **Bar chart** | Categories or years | Separate bars of equal width **with gaps**; height = value |
| **Histogram** | Continuous grouped data | Boundaries on the x-axis, f on the y-axis; bars **touch** |
| **Frequency polygon** | Shape; comparing two distributions | Join the **mid-points** of the histogram bar tops; close it at the mid-points of an empty class at each end |
| **Ogive** | Cumulative frequency; median and quartiles from a graph | Plot less-than cf against the **upper boundary**; start at (first lower boundary, 0); join with a smooth curve |
| **Pie chart** | Parts of a whole | Sector angle = (f ÷ total) × 360° |
| **Stem-and-leaf** | Small data sets; keeps the actual values | Tens digit = stem, units digit = leaf |

**Histogram** for the 50-student table, drawn sideways so the bar lengths are exact (in the exam, draw it upright: boundaries on the x-axis, f on the y-axis, bars touching):

```
 Class boundaries | frequency
 30.5 – 40.5      | ██████           6
 40.5 – 50.5      | ██████████      10
 50.5 – 60.5      | ███████████████ 15   <- tallest bar = modal class
 60.5 – 70.5      | ███████████     11
 70.5 – 80.5      | ████████         8
```

**Frequency polygon** for the same table: plot (mid-value, f):
- (35.5, 6), (45.5, 10), (55.5, 15), (65.5, 11), (75.5, 8);
- add (25.5, 0) and (85.5, 0), the mid-points of the empty classes at each end, so the shape closes on the x-axis;
- join the points with straight lines.

**Ogive** (less-than) for the same table: plot (30.5, 0), (40.5, 6), (50.5, 16), (60.5, 31), (70.5, 42), (80.5, 50), and join them smoothly. It rises from left to right, in an S shape.

**Reading the median from the ogive:**
1. N/2 = 25. Find 25 on the cf axis.
2. Go across to the curve, then down to the x-axis.
3. The reading is about **56.5**. This is the median, which matches the formula in chapter 3.

Q1 and Q3 are read the same way, at N/4 = 12.5 and 3N/4 = 37.5.

**Two ogives:** if you draw the less-than and the more-than ogive on the same axes, they **cross at the median**.

### Pie chart

A family's monthly spending of Tk 30,000:

| Item | Tk | Angle = (Tk ÷ 30,000) × 360° |
|---|---|---|
| Rent | 9,000 | **108°** |
| Food | 12,000 | **144°** |
| Education | 4,500 | **54°** |
| Others | 4,500 | **54°** |
| Total | 30,000 | **360°** ✓ |

In the exam: draw with a protractor, label every sector, and give a title. Always check that the angles add to 360°.

### Stem-and-leaf

Daily new accounts at a branch over 15 days: 23, 27, 31, 35, 35, 38, 41, 42, 42, 42, 47, 50, 53, 58, 64.

```
Stem | Leaf
  2  | 3 7
  3  | 1 5 5 8
  4  | 1 2 2 2 7
  5  | 0 3 8
  6  | 4
Key: 4 | 2 means 42
```

It shows the shape like a sideways histogram, but **keeps every value**:
- the mode is 42, because 2 appears three times on stem 4;
- the median is the 8th value, which is **42**.

### Key points

- Bar chart = gaps (categories); histogram = no gaps (continuous).
- Polygon uses **mid-points**; ogive uses **upper boundaries**.
- Pie angle = f/N × 360°.
- The median can be read from the ogive at N/2.

**Exam line:** "A histogram represents a grouped frequency distribution by adjacent rectangles on class boundaries; an ogive plots cumulative frequency against upper class boundaries and is used to locate the median and quartiles."

---

## 5. Practice ★★★

1. Make a frequency table with class interval 5 for: 12, 18, 25, 14, 21, 16, 29, 23, 19, 15, 27, 22, 13, 24, 20.
2. Classes 21–30, 31–40, 41–50, 51–60 have frequencies 5, 12, 8, 5. Write the class boundaries, the mid-values and the less-than cf. Which points do you plot for the ogive?
3. In a class of 40 students, 10 like football, 16 cricket, 8 badminton and 6 chess. Find the angle of each pie sector.

<details>
<summary>Answers</summary>

1. Range = (29 − 12) + 1 = 18 → 18 ÷ 5 = 3.6 → **4 classes**.
   - 12–16: 12, 14, 16, 15, 13 → **5**
   - 17–21: 18, 21, 19, 20 → **4**
   - 22–26: 25, 23, 22, 24 → **4**
   - 27–31: 29, 27 → **2**
   - Total 15 ✓.
2. Boundaries: 20.5–30.5, 30.5–40.5, 40.5–50.5, 50.5–60.5.
   - Mid-values: 25.5, 35.5, 45.5, 55.5.
   - cf: 5, 17, 25, 30.
   - Ogive points: (20.5, 0), (30.5, 5), (40.5, 17), (50.5, 25), (60.5, 30).
3. Football 10/40 × 360 = **90°**, cricket **144°**, badminton **72°**, chess **54°**. Total 360° ✓.

</details>

---

## Quick revision

| Item | Rule |
|---|---|
| Range (SSC) | (max − min) + 1 |
| Number of classes | Range ÷ interval, round **up** |
| Boundaries | Lower − 0.5, upper + 0.5 (for a gap of 1) |
| Class width | Difference of boundaries (or of two lower limits) |
| Mid-value | (lower + upper) ÷ 2 |
| Histogram | Bars touch; boundaries on the x-axis |
| Polygon | Join mid-points; close at both ends |
| Ogive | cf against the upper boundary; median at N/2 |
| Pie | Angle = f/N × 360° |
