# Greedy Algorithms: Job Sequencing and Knapsack (written-exam focus)

Written exams ask greedy problems as **tables you fill step by step**: schedule jobs with deadlines for maximum profit, fill a fractional knapsack, solve a 0/1 knapsack with a dynamic programming (DP) table, and explain **why greedy fails** for 0/1 knapsack. This note explains each one from zero, works an example in full, and ends with practice problems.

---

## 1. The greedy idea

### What happens

A **greedy algorithm** builds a solution one step at a time, and at each step takes the choice that **looks best right now**, without ever going back to change it.

Example: you must pay Tk 87 with notes of 50, 20, 10, 5, 2 and 1, using as few notes as possible. The greedy way is to take the largest note that still fits each time: 50 (37 left), 20 (17 left), 10 (7 left), 5 (2 left), 2 (0 left). Five notes, and that is the best possible answer for Bangladeshi notes.

Greedy is fast and simple, but it is **not always correct**. It gives the best answer only when the problem has two properties:

1. **Greedy-choice property:** a locally best choice can always be part of some best overall solution. Taking it never blocks the best answer.
2. **Optimal substructure:** after making the choice, what remains is a smaller problem of the same kind, and the best answer to the whole is the choice plus the best answer to the rest.

If a problem has optimal substructure but **not** the greedy-choice property, greedy can give a wrong answer, and you need **dynamic programming**, which tries all useful options and stores the results (section 5).

### Key points

- Greedy = take the best-looking option now; never undo it.
- Works only with the greedy-choice property **and** optimal substructure.
- To prove greedy is wrong for a problem, one **counterexample** is enough (sections 5.1 and 7).
- Classic greedy algorithms that are correct: job sequencing with deadlines, fractional knapsack, Huffman coding ([note](07-huffman-coding.md)), Kruskal's and Prim's MST, Dijkstra's shortest path (non-negative weights), activity selection.

---

## 2. Job sequencing with deadlines

### What happens

A bank's server can run **one job per time slot**, and each job takes exactly **one slot**. Each job has a **deadline** (it must finish by that slot) and a **profit** (earned only if it finishes in time). Choose and order the jobs to earn the **maximum total profit**.

**Greedy method:**
1. Sort the jobs by profit, **highest first**.
2. Take the jobs in that order. Put each job in the **latest free slot on or before its deadline**.
3. If every slot from its deadline down to slot 1 is full, **reject** the job.

Why the latest free slot? It keeps the earlier slots free for later jobs whose deadlines are tighter.

### Worked example

| Job | J1 | J2 | J3 | J4 | J5 | J6 |
|---|---|---|---|---|---|---|
| Deadline | 2 | 1 | 3 | 2 | 1 | 3 |
| Profit | 60 | 100 | 20 | 40 | 20 | 50 |

**Step 1: sort by profit (high to low):** J2 (100), J1 (60), J6 (50), J4 (40), J3 (20), J5 (20).

The largest deadline is 3, so there are **3 slots**.

**Step 2: place each job.**

| Job | Profit | Deadline | Slots tried (deadline down to 1) | Result | Slots 1, 2, 3 after |
|---|---|---|---|---|---|
| J2 | 100 | 1 | 1 free | **slot 1** | J2, —, — |
| J1 | 60 | 2 | 2 free | **slot 2** | J2, J1, — |
| J6 | 50 | 3 | 3 free | **slot 3** | J2, J1, J6 |
| J4 | 40 | 2 | 2 full, 1 full | **rejected** | J2, J1, J6 |
| J3 | 20 | 3 | 3, 2, 1 all full | **rejected** | J2, J1, J6 |
| J5 | 20 | 1 | 1 full | **rejected** | J2, J1, J6 |

**Answer:** run **J2 → J1 → J6**. Total profit = 100 + 60 + 50 = **210**.

(Once all slots are full you can stop early; the table shows the remaining rejections so the reasoning is clear.)

### Key points

- Sort by profit descending; put each job in the latest free slot ≤ its deadline.
- Number of slots = the largest deadline (or the number of jobs, if smaller).
- Time: O(n²) with the simple slot search; O(n log n) with a disjoint-set structure.
- Write the final **sequence** in slot order and the **total profit**.

---

## 3. The knapsack problem

### What happens

A thief, or more usefully a cargo plane or a server with limited memory, has a **capacity W**. There are n items, each with a **weight** and a **value**. Choose items so the total weight is at most W and the total value is as large as possible.

There are two versions, and the difference decides the method:

| Version | Rule | Correct method |
|---|---|---|
| **Fractional knapsack** | You may take **part** of an item (gold dust, rice, bandwidth) | **Greedy** by value per unit weight |
| **0/1 knapsack** | Each item is taken **whole or not at all** (a laptop, a server, a project) | **Dynamic programming** |

---

## 4. Fractional knapsack (greedy)

### What happens

Since you can take any fraction, the best plan is to fill the bag with whatever gives the **most value per kilogram** first.

1. Compute the **ratio = value / weight** for each item.
2. Sort the items by ratio, **highest first**.
3. Take each item **completely** while it fits. When the next item does not fit, take the **fraction** that fills the remaining capacity exactly, and stop.

### Worked example

Capacity W = **15 kg**.

| Item | Weight | Value | Ratio (value / weight) |
|---|---|---|---|
| A | 5 | 30 | 6.0 |
| B | 10 | 40 | 4.0 |
| C | 4 | 28 | **7.0** |
| D | 8 | 24 | 3.0 |

**Sorted by ratio:** C (7), A (6), B (4), D (3).

| Step | Item | Capacity left before | Take | Value gained | Capacity left after |
|---|---|---|---|---|---|
| 1 | C | 15 | all 4 kg | 28 | 11 |
| 2 | A | 11 | all 5 kg | 30 | 6 |
| 3 | B | 6 | **6 of 10 kg** (fraction 0.6) | 0.6 × 40 = 24 | 0 |
| 4 | D | 0 | nothing | 0 | 0 |

**Maximum value = 28 + 30 + 24 = 82.**

### Key points

- Sort by value/weight; take whole items, then one fraction at the end.
- At most **one** item is taken partly.
- Time: O(n log n) for the sort.
- Greedy is **proven optimal** for the fractional version.

---

## 5. 0/1 knapsack (dynamic programming)

### What happens

Now items cannot be split. Greedy by ratio can fail (section 5.1), so we use **dynamic programming**: build a table where each cell answers a smaller question, and fill it from the small questions up.

**The table:** K[i][c] = the best value using **only the first i items** with capacity **c**.

**The rule for each cell:** for item i with weight wᵢ and value vᵢ:
- If wᵢ > c, the item does not fit: **K[i][c] = K[i − 1][c]** (copy the cell above).
- Otherwise choose the better of:
  - **skip it:** K[i − 1][c] (the cell above), or
  - **take it:** vᵢ + K[i − 1][c − wᵢ] (its value plus the best for the capacity that is left, from the row above).

Row 0 (no items) and column 0 (no capacity) are all 0.

### Worked example

Capacity W = **7**.

| Item | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Weight | 1 | 3 | 4 | 5 |
| Value | 1 | 4 | 5 | 7 |

**The DP table** (rows = items considered, columns = capacity 0 to 7):

| i (item w, v) | c=0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| 0 (none) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 (w1, v1) | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 2 (w3, v4) | 0 | 1 | 1 | 4 | 5 | 5 | 5 | 5 |
| 3 (w4, v5) | 0 | 1 | 1 | 4 | 5 | 6 | 6 | **9** |
| 4 (w5, v7) | 0 | 1 | 1 | 4 | 5 | 7 | 8 | **9** |

**How some cells were filled:**
- K[2][4]: item 2 (w 3, v 4) fits. Skip = K[1][4] = 1. Take = 4 + K[1][4 − 3] = 4 + K[1][1] = 4 + 1 = 5. Best **5**.
- K[3][7]: item 3 (w 4, v 5) fits. Skip = K[2][7] = 5. Take = 5 + K[2][7 − 4] = 5 + K[2][3] = 5 + 4 = 9. Best **9**.
- K[4][5]: item 4 (w 5, v 7) fits. Skip = K[3][5] = 6. Take = 7 + K[3][0] = 7. Best **7**.
- K[4][7]: item 4 fits. Skip = K[3][7] = 9. Take = 7 + K[3][2] = 7 + 1 = 8. Best **9** (skip).

**Answer: maximum value = K[4][7] = 9.**

**Backtracking: which items were taken?** Start at the bottom-right cell and move up:

| Cell | Compare with the cell above | Meaning | Capacity left |
|---|---|---|---|
| K[4][7] = 9 | K[3][7] = 9, same | item 4 **not** taken | 7 |
| K[3][7] = 9 | K[2][7] = 5, different | item 3 **taken** (w 4) | 7 − 4 = 3 |
| K[2][3] = 4 | K[1][3] = 1, different | item 2 **taken** (w 3) | 3 − 3 = 0 |
| K[1][0] = 0 | K[0][0] = 0, same | item 1 not taken | 0 |

**Items 2 and 3**: weight 3 + 4 = 7, value 4 + 5 = **9**.

### 5.1 Why greedy fails for 0/1 knapsack

Use the same items and W = 7, and try greedy by ratio:

| Item | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| Ratio | 1.00 | 1.33 | 1.25 | **1.40** |

Greedy order: item 4, item 2, item 3, item 1.
- Take item 4 (w 5, v 7). Capacity left 2.
- Item 2 (w 3) does not fit; item 3 (w 4) does not fit.
- Take item 1 (w 1, v 1). Capacity left 1.

Greedy total = **8**, but the DP answer is **9**. Taking the best-ratio item wasted capacity that a better combination could have used, and greedy cannot go back. So greedy is **not correct** for 0/1 knapsack.

### Key points

- Cell rule: K[i][c] = max(K[i−1][c], vᵢ + K[i−1][c − wᵢ]) when wᵢ ≤ c.
- Answer in the bottom-right cell; backtrack upward to find the items.
- Time and space: **O(n × W)**.
- Greedy works for fractional, **fails** for 0/1.

---

## 6. Greedy vs dynamic programming

| Point | Greedy | Dynamic programming |
|---|---|---|
| How it decides | Best-looking choice now, never revised | Considers all useful options, stores sub-results |
| Correct when | Greedy-choice property + optimal substructure | Optimal substructure + **overlapping subproblems** |
| Speed | Usually faster | Slower; more memory (table) |
| Going back | Never | Effectively yes: compares "take" and "skip" every time |
| Fractional knapsack | **Optimal** | Works but unnecessary |
| 0/1 knapsack | **Can fail** | **Optimal** |
| Other examples | Job sequencing, Huffman, Kruskal, Prim, Dijkstra | LCS, matrix-chain, Floyd-Warshall, Bellman-Ford, coin change (min coins) |

---

## 7. Coin change: a counterexample for greedy

### What happens

With Bangladeshi notes, greedy always gives the fewest notes. But with some coin systems it does not.

Coins **{1, 3, 4}**, amount **6**:
- **Greedy:** take the largest coin that fits: 4 (2 left), then 1, then 1 → **3 coins** (4 + 1 + 1).
- **Best:** 3 + 3 → **2 coins**.

Greedy took 4 first because it looked best, and that choice blocked the better answer. DP (try every coin at every amount and keep the minimum) finds 2 coins.

### Key points

- One counterexample proves greedy is not always optimal for coin change.
- Greedy works for "canonical" coin systems such as 1, 2, 5, 10, 20, 50; DP works for **any** system.

---

## 8. How to write the answer in the exam

**Job sequencing:**
1. Write the sorted job list (by profit, high to low).
2. Draw the slot table and place each job, showing the slots tried and rejections.
3. Give the final sequence and the total profit.

**Fractional knapsack:**
1. Ratio table, sorted.
2. Step table: item, capacity before, amount taken, value gained.
3. Total value, and one line: "Only item B was taken partly."

**0/1 knapsack:**
1. Write the recurrence K[i][c] = max(K[i−1][c], vᵢ + K[i−1][c − wᵢ]).
2. Draw the full table; show the working for two or three cells.
3. Backtrack and name the chosen items; check their total weight ≤ W.
4. One closing line: complexity O(nW), and why greedy is not used.

---

## Practice problems

1. Job sequencing: jobs A, B, C, D, E with deadlines 2, 1, 2, 1, 3 and profits 100, 19, 27, 25, 15. Find the sequence and total profit.
2. Job sequencing: jobs P, Q, R, S, T, U with deadlines 4, 1, 1, 4, 3, 2 and profits 70, 80, 30, 100, 10, 60.
3. Fractional knapsack, W = 15: items X (w 12, v 24), Y (w 2, v 10), Z (w 6, v 30), W (w 4, v 8).
4. 0/1 knapsack by DP, W = 5: items (w 2, v 3), (w 3, v 4), (w 4, v 5), (w 5, v 6). Draw the table and find the items.
5. Coins {1, 5, 6, 9}, amount 11. Find the greedy answer and the best answer. What does this show?

<details>
<summary>Answers</summary>

**1.** Sorted: A (100, d 2), C (27, d 2), D (25, d 1), B (19, d 1), E (15, d 3). Slots 1–3.
- A → slot 2. C → slot 2 full → slot 1. D → slot 1 full → rejected. B → slot 1 full → rejected. E → slot 3.
- Sequence **C → A → E**, profit 27 + 100 + 15 = **142**.

**2.** Sorted: S (100, d 4), Q (80, d 1), P (70, d 4), U (60, d 2), R (30, d 1), T (10, d 3). Slots 1–4.
- S → slot 4. Q → slot 1. P → slot 4 full → slot 3. U → slot 2. R → slot 1 full → rejected. T → slots 3, 2, 1 full → rejected.
- Sequence **Q → U → P → S**, profit 80 + 60 + 70 + 100 = **310**.

**3.** Ratios: X 2, Y 5, Z 5, W 2. Order: Y, Z (tie, either order), then X, W.
- Y all (2 kg, 10) → 13 left. Z all (6 kg, 30) → 7 left. X: 7 of 12 kg → 7/12 × 24 = 14 → 0 left.
- Total **54**. (Taking W instead of X at the end gives the same ratio, 2: 4 kg for 8, then 3 kg of X for 6, also 54.)

**4.**

| i | c=0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 (w2, v3) | 0 | 0 | 3 | 3 | 3 | 3 |
| 2 (w3, v4) | 0 | 0 | 3 | 4 | 4 | 7 |
| 3 (w4, v5) | 0 | 0 | 3 | 4 | 5 | 7 |
| 4 (w5, v6) | 0 | 0 | 3 | 4 | 5 | 7 |

Maximum **7**. Backtrack: K[4][5] = K[3][5] → item 4 no; K[3][5] = K[2][5] → item 3 no; K[2][5] = 7 ≠ K[1][5] = 3 → item 2 yes, capacity 2; K[1][2] = 3 ≠ 0 → item 1 yes. **Items 1 and 2** (weight 5, value 7).

**5.** Greedy: 9 + 1 + 1 = **3 coins**. Best: 5 + 6 = **2 coins**. Greedy is not optimal for this coin system; use DP.

</details>
