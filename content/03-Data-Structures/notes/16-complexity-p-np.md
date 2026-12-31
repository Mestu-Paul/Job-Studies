# Algorithm Complexity, Big-O and P vs NP (written-exam focus)

Written exams ask: define **Big-O, Big-Ω and Big-Θ** (often "with an example" or "prove that f(n) = O(g(n))"), find the **time complexity of a code fragment**, give **best, average and worst cases**, solve a simple **recurrence**, and explain **P, NP, NP-complete and NP-hard**. This note explains each from zero, with worked examples and practice problems.

---

## 1. Why we measure complexity

### What happens

Two programs both find a customer's record. On 100 records both answer instantly. On 10 crore records one answers in a second and the other takes hours. The difference is not the computer's speed; it is **how the work grows as the input grows**.

**Time complexity** describes how the number of basic steps grows with the input size **n**. **Space complexity** describes how the extra memory grows.

We ignore:
- the speed of the machine and the language (these change the time by a constant factor);
- constant factors and small terms, because for large n the **fastest-growing term** decides everything.

So 3n² + 5n + 2 steps is written simply as **O(n²)**: when n = 1,000, the 3n² part is 3,000,000 and the 5n + 2 part is only 5,002.

### Key points

- Complexity = growth rate of steps (or memory) with input size n.
- Keep the largest term, drop constants: 7n + 20 → O(n); 2n³ + n² → O(n³); 500 → O(1).
- It is about **large n**, so a "slower" algorithm can still be faster on tiny inputs.

---

## 2. Big-O, Big-Ω and Big-Θ

### What happens

All three compare a function f(n) (the steps your algorithm takes) with a simple function g(n) (such as n² or n log n).

| Notation | Formal definition | Plain meaning | Read as |
|---|---|---|---|
| **f(n) = O(g(n))** | There exist constants c > 0 and n₀ such that **f(n) ≤ c·g(n)** for all n ≥ n₀ | f grows **no faster** than g: an **upper bound** | "at most" |
| **f(n) = Ω(g(n))** | There exist c > 0 and n₀ such that **f(n) ≥ c·g(n)** for all n ≥ n₀ | f grows **at least as fast** as g: a **lower bound** | "at least" |
| **f(n) = Θ(g(n))** | f(n) = O(g(n)) **and** f(n) = Ω(g(n)); there exist c₁, c₂ > 0 and n₀ with **c₁·g(n) ≤ f(n) ≤ c₂·g(n)** for all n ≥ n₀ | f grows **exactly like** g: a **tight bound** | "exactly order" |

```
 steps
   |                              / c2·g(n)   (upper curve)
   |                           /
   |                        /      ___ f(n)   (your algorithm)
   |                     /  ___---
   |                  /__---          ___ c1·g(n)   (lower curve)
   |             __--/       ___---
   |        __--  /  ___---
   |   __--    /---
   +----------|-------------------------------->  n
              n0
   From n0 onwards, f(n) stays between c1·g(n) and c2·g(n): that is Θ.
   Only the upper curve: O.   Only the lower curve: Ω.
```

**Important:** Big-O is not "the worst case", and Big-Ω is not "the best case". They are bounds on a function. You can give an O, Ω or Θ bound for the worst case, the best case or the average case separately (section 4).

### Worked example: prove 3n² + 5n + 2 = O(n²)

We need constants c and n₀ such that 3n² + 5n + 2 ≤ c·n² for every n ≥ n₀.

For n ≥ 1, we have n ≤ n² and 1 ≤ n². So:

3n² + 5n + 2 ≤ 3n² + 5n² + 2n² = **10n²**

So **c = 10, n₀ = 1** works. Hence 3n² + 5n + 2 = O(n²). ∎

(Other pairs also work. With c = 4 you need n² ≥ 5n + 2, which first holds at n = 6: 3(36) + 30 + 2 = 140 ≤ 4 × 36 = 144, while at n = 5 it fails: 102 > 100. So c = 4, n₀ = 6 is also correct. Any one valid pair proves it.)

**Ω part:** for n ≥ 1, 3n² + 5n + 2 ≥ 3n², so c = 3, n₀ = 1 gives Ω(n²).
**Therefore** 3n² + 5n + 2 = **Θ(n²)**.

**A false claim:** is 3n² + 5n + 2 = O(n)? No. We would need 3n² + 5n + 2 ≤ c·n, that is 3n + 5 + 2/n ≤ c, for all large n; but 3n grows without limit, so no constant c works.

### Key points

- O = upper bound (≤), Ω = lower bound (≥), Θ = both (tight).
- To prove O: find **one** pair (c, n₀) and show the inequality for all n ≥ n₀.
- Little-o and little-ω are the strict versions (< and >); rarely asked.

---

## 3. Growth-rate order

From slowest-growing (best) to fastest-growing (worst):

**O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(n³) < O(2ⁿ) < O(n!)**

| Growth | Name | n = 10 | n = 1,000 | Example |
|---|---|---|---|---|
| 1 | Constant | 1 | 1 | Array access a[i], stack push |
| log₂ n | Logarithmic | ≈ 3.3 | ≈ 10 | Binary search |
| n | Linear | 10 | 1,000 | Linear search, one loop |
| n log₂ n | Linearithmic | ≈ 33 | ≈ 10,000 | Merge sort, heap sort |
| n² | Quadratic | 100 | 1,000,000 | Bubble sort, two nested loops |
| 2ⁿ | Exponential | 1,024 | ≈ 1.07 × 10³⁰¹ | Trying every subset |
| n! | Factorial | 3,628,800 | ≈ 4 × 10²⁵⁶⁷ | Trying every order (brute-force TSP) |

At a billion steps per second, n² for n = 1,000 takes a millisecond, but 2ⁿ for n = 1,000 would take far longer than the age of the universe. This is why exponential algorithms are called **intractable**.

**Polynomial** time means O(nᵏ) for some fixed k (n, n², n³ ...). Polynomial is treated as "efficient"; exponential and factorial are not.

---

## 4. Finding the complexity of code

### What happens

Count how many times the innermost statement runs, as a function of n, then keep the leading term.

**(a) Single loop: O(n)**

```c
for (i = 0; i < n; i++)
    sum += a[i];               /* runs n times */
```

**(b) Two nested loops: O(n²)**

```c
for (i = 0; i < n; i++)
    for (j = 0; j < n; j++)
        count++;               /* runs n × n = n² times */
```

**(c) Halving loop: O(log n)**

```c
for (i = n; i >= 1; i = i / 2)
    count++;
```

i takes the values n, n/2, n/4, ..., 1. The number of halvings until 1 is about log₂ n. For n = 16: i = 16, 8, 4, 2, 1 → **5** runs = log₂ 16 + 1. The same holds for i = i * 2 going up to n. (With i = i * 3 it is log₃ n.)

**(d) Inner loop that depends on the outer: O(n²)**

```c
for (i = 0; i < n; i++)
    for (j = 0; j < i; j++)
        count++;
```

The inner loop runs 0, 1, 2, ..., n − 1 times. Total = 0 + 1 + ... + (n − 1) = **n(n − 1)/2**. For n = 5: 0 + 1 + 2 + 3 + 4 = 10. Since n(n − 1)/2 = n²/2 − n/2, it is still **O(n²)**: halving the work does not change the order.

**(e) A loop times a halving loop: O(n log n)**

```c
for (i = 1; i <= n; i = i * 2)       /* about log n times */
    for (j = 0; j < n; j++)          /* n times each      */
        count++;
```

**(f) Loops one after another: add, keep the largest**

```c
for (i = 0; i < n; i++) ...           /* O(n)  */
for (i = 0; i < n; i++)
    for (j = 0; j < n; j++) ...       /* O(n²) */
```

O(n) + O(n²) = **O(n²)**.

### Key points

| Pattern | Complexity |
|---|---|
| Sequence of statements | O(1) each, add them |
| One loop to n | O(n) |
| Nested loops to n, depth k | O(nᵏ) |
| Loop variable multiplied or divided by a constant | O(log n) |
| Inner loop depends on outer (1 + 2 + ... + n) | O(n²) |
| Blocks one after another | The largest one |
| if / else | The more expensive branch (for the worst case) |

---

## 5. Best, average and worst case

### What happens

The same algorithm can take different numbers of steps for different inputs of the same size. Take **linear search** for a key in an array of n account numbers:

```c
int linearSearch(int a[], int n, int key) {
    for (int i = 0; i < n; i++)
        if (a[i] == key) return i;
    return -1;
}
```

| Case | When | Comparisons | Order |
|---|---|---|---|
| Best | The key is the **first** element | 1 | O(1) |
| Worst | The key is the **last** element, or **not present** | n | O(n) |
| Average | The key is present and equally likely at any position | (1 + 2 + ... + n)/n = **(n + 1)/2** | O(n) |

**Which one matters?** Usually the **worst case**: it is a guarantee (a bank's system must respond in time even for the unluckiest request). Average case shows typical behaviour; best case alone says little.

### Common algorithms

| Algorithm | Best | Average | Worst | Space |
|---|---|---|---|---|
| Linear search | O(1) | O(n) | O(n) | O(1) |
| Binary search (sorted array) | O(1) | O(log n) | O(log n) | O(1) |
| Bubble / insertion sort | O(n) | O(n²) | O(n²) | O(1) |
| Selection sort | O(n²) | O(n²) | O(n²) | O(1) |
| Merge sort | O(n log n) | O(n log n) | O(n log n) | O(n) |
| Quick sort | O(n log n) | O(n log n) | O(n²) | O(log n) |
| Heap sort | O(n log n) | O(n log n) | O(n log n) | O(1) |
| Hash table search | O(1) | O(1) | O(n) | O(n) |
| BST search | O(log n) | O(log n) | O(n) (skewed) | O(n) |

(Bubble and insertion sort reach O(n) on an already sorted array only with the early-stop check.)

---

## 6. Recurrences and the master theorem

### What happens

A recursive algorithm's time is written as a **recurrence**: the time for size n in terms of the time for smaller sizes.

- Merge sort: two halves + merging n items → **T(n) = 2T(n/2) + n**
- Binary search: one half + one comparison → **T(n) = T(n/2) + 1**

**Master theorem (simple form).** For **T(n) = a·T(n/b) + Θ(nᵈ)**, with a ≥ 1, b > 1, d ≥ 0, compare d with log_b a:

| Case | Condition | Answer | Meaning |
|---|---|---|---|
| 1 | d > log_b a | Θ(nᵈ) | The work at the top level dominates |
| 2 | d = log_b a | Θ(nᵈ log n) | Every level does equal work |
| 3 | d < log_b a | Θ(n^(log_b a)) | The many small subproblems dominate |

### Three worked examples

| Recurrence | a, b, d | log_b a | Case | Result |
|---|---|---|---|---|
| T(n) = 2T(n/2) + n (merge sort) | 2, 2, 1 | log₂ 2 = 1 | d = 1 = 1 → case 2 | **Θ(n log n)** |
| T(n) = T(n/2) + 1 (binary search) | 1, 2, 0 | log₂ 1 = 0 | d = 0 = 0 → case 2 | **Θ(log n)** |
| T(n) = 4T(n/2) + n | 4, 2, 1 | log₂ 4 = 2 | d = 1 < 2 → case 3 | **Θ(n²)** |

**Without the theorem (substitution, for binary search):** T(n) = T(n/2) + 1 = T(n/4) + 2 = T(n/8) + 3 = ... = T(n/2ᵏ) + k. Stop when n/2ᵏ = 1, that is k = log₂ n: T(n) = T(1) + log₂ n = **O(log n)**.

**Not covered by this form:** T(n) = T(n − 1) + n (for example selection-sort style recursion). Expand: n + (n − 1) + ... + 1 = n(n + 1)/2 = **O(n²)**. And T(n) = T(n − 1) + 1 gives O(n).

---

## 7. P, NP, NP-complete and NP-hard

### What happens

These classes are about **decision problems** (yes/no questions) and whether they can be solved in **polynomial time** (O(nᵏ), section 3).

**P (polynomial time):** problems that can be **solved** quickly, in polynomial time.
Examples: is this list sorted / sorting itself, searching, shortest path (Dijkstra), minimum spanning tree, checking whether a number is prime.

**NP (nondeterministic polynomial time):** problems where a proposed **answer can be checked** quickly, even if finding it may be hard.
Example, **SAT**: given a logic formula such as (A OR B) AND (NOT A OR C) AND (NOT B OR NOT C), is there a true/false assignment that makes it true? Finding one may need trying up to 2ⁿ assignments, but if someone hands you A = true, B = false, C = true, you check it in one quick pass.

Every problem in P is also in NP: if you can solve it quickly, you can check an answer quickly (just solve it again). So **P ⊆ NP**.

**NP-hard:** at least as hard as **every** problem in NP. If one NP-hard problem had a polynomial algorithm, every NP problem would too (all NP problems can be converted, or **reduced**, to it in polynomial time). An NP-hard problem need **not** be in NP itself, and need not even be a yes/no question.

**NP-complete:** problems that are **both in NP and NP-hard**: the hardest problems inside NP.
Examples: SAT (the first one proved, by Cook in 1971), 3-SAT, graph 3-colouring, the decision version of the travelling salesman problem ("is there a tour of length ≤ K?"), subset sum, 0/1 knapsack (decision version).

**Examples of NP-hard but not NP-complete:**
- The **halting problem** ("will this program ever stop?") is NP-hard but cannot be solved by any algorithm at all (it is **undecidable**), so it is not in NP.
- **TSP optimisation** ("find the shortest tour") is NP-hard; it is not a yes/no question, so it is not in NP as defined.

### The picture (assuming P ≠ NP, which most experts believe)

```
+-------------------------------------+
| NP                                  |
|   +------------+    +---------------+----------------------+
|   | P          |    | NP-complete   |  NP-hard, not in NP  |
|   | sorting    |    | SAT           |  halting problem     |
|   | searching  |    | TSP (yes/no)  |  TSP (find the       |
|   | shortest   |    | 3-colouring   |  shortest tour)      |
|   | path       |    |               |                      |
|   +------------+    |               |                      |
+---------------------+---------------+                      |
                      |  <------------- NP-hard ------------>|
                      +--------------------------------------+
```

NP-complete is the overlap of NP and NP-hard.

**The P vs NP question:** is P = NP? That is: can every problem whose answer is easy to **check** also be **solved** easily? Nobody knows; it is one of the most famous open problems in computer science. If P = NP, then all NP-complete problems would have fast algorithms.

### Why it matters for banking and security

- Public-key cryptography (RSA, Diffie-Hellman, elliptic-curve), which protects internet banking, card payments and SWIFT connections over TLS, relies on problems that are **easy to check but believed hard to solve**: for example, multiplying two large primes is easy, but factoring the product back is believed to be infeasible for classical computers.
- These problems are in NP. If P = NP were proved with a practical algorithm, such "easy to check, hard to find" problems would become easy to solve, and much of today's encryption would no longer be safe.
- (Separately, large quantum computers could break RSA with Shor's algorithm; this is why banks are preparing **post-quantum cryptography**.)
- In practice, for NP-hard problems such as delivery route planning or ATM cash-loading schedules, organisations use **approximation** or **heuristic** algorithms that give good, not perfect, answers quickly.

### Key points

| Class | Meaning | Example |
|---|---|---|
| P | Solvable in polynomial time | Sorting, shortest path, MST |
| NP | Answer checkable in polynomial time | SAT, TSP (decision), and everything in P |
| NP-complete | In NP and NP-hard | SAT, 3-colouring, subset sum |
| NP-hard | At least as hard as all of NP | Halting problem, TSP (optimisation) |

- P ⊆ NP. Whether P = NP is unknown.
- To show a new problem X is NP-complete: show X is in NP, and reduce a known NP-complete problem to X in polynomial time.

---

## 8. How to write the answer in the exam

1. **Definition questions:** give the formal definition (with c and n₀), one line of plain meaning, and the small graph or an example.
2. **"Prove f(n) = O(g(n))":** write the inequality, bound each term by the leading term for n ≥ 1, and state c and n₀ clearly.
3. **Code fragments:** write how many times each loop runs, the total count, then the order.
4. **Recurrences:** write a, b, d, compare d with log_b a, name the case, give the answer.
5. **P vs NP:** a table of the four classes with one example each, the Venn picture, and one line on cryptography.

---

## Practice problems

1. Prove that 5n³ + 2n² + 7 = O(n³). Give c and n₀. Is it also Ω(n³)?
2. Arrange in increasing order of growth: n², log n, 2ⁿ, n log n, 1, n!, n, n³.
3. Find the time complexity:
   ```c
   for (i = 0; i < n; i++)
       for (j = i; j < n; j++)
           count++;
   ```
   How many times does `count++` run for n = 4?
4. Find the time complexity of `for (i = 1; i < n; i = i * 3) count++;`. How many times does it run for n = 81?
5. Solve with the master theorem: (a) T(n) = 2T(n/2) + n²; (b) T(n) = 8T(n/2) + n²; (c) T(n) = 2T(n/2) + 1.
6. A colleague says: "TSP is NP-complete, so it cannot be solved." Correct the statement, and explain the difference between NP-complete and NP-hard using TSP.

<details>
<summary>Answers</summary>

**1.** For n ≥ 1: 5n³ + 2n² + 7 ≤ 5n³ + 2n³ + 7n³ = 14n³, so **c = 14, n₀ = 1**. Also 5n³ + 2n² + 7 ≥ 5n³ for n ≥ 1, so it is Ω(n³), and therefore Θ(n³).

**2.** **1 < log n < n < n log n < n² < n³ < 2ⁿ < n!**

**3.** The inner loop runs n − i times: n + (n − 1) + ... + 1 = n(n + 1)/2 → **O(n²)**. For n = 4: 4 + 3 + 2 + 1 = **10**.

**4.** i = 1, 3, 9, 27, ... → about log₃ n runs → **O(log n)**. For n = 81: i = 1, 3, 9, 27 (81 is not < 81) → **4** runs.

**5.**
- (a) a = 2, b = 2, d = 2; log₂ 2 = 1; d > 1 → case 1 → **Θ(n²)**.
- (b) a = 8, b = 2, d = 2; log₂ 8 = 3; d < 3 → case 3 → **Θ(n³)**.
- (c) a = 2, b = 2, d = 0; log₂ 2 = 1; d < 1 → case 3 → **Θ(n)**.

**6.** NP-complete does not mean "cannot be solved". TSP can always be solved, for example by trying every tour, but no **polynomial-time** algorithm is known, so it becomes infeasible for many cities (about (n − 1)!/2 tours). The **decision version** ("is there a tour of length ≤ K?") is **NP-complete**: a proposed tour can be checked quickly, and it is NP-hard. The **optimisation version** ("find the shortest tour") is **NP-hard** but not in NP, because it is not a yes/no question. In practice, heuristics give good tours quickly.

</details>

---

## Related

- [Merge sort](11-merge-sort.md): the recurrence T(n) = 2T(n/2) + n in action.
- [Quick sort](05-quick-sort.md): why the worst case is O(n²).
- [Algorithm recall sheet](06-algorithm-recall.md): one idea per algorithm.
