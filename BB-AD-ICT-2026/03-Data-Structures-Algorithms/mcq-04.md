# Data Structures & Algorithms — MCQ Set 04: Sorting, searching, complexity, recursion, DP & greedy

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** What is the worst-case time complexity of merge sort?
- a) O(n²)
- b) O(n log n)
- c) O(n)
- d) O(log n)

**2.** Quicksort that always picks the first element as pivot shows its worst-case behaviour when the input is:
- a) randomly shuffled
- b) made of distinct values with the median always chosen
- c) already sorted
- d) of a size that is a power of 2

**3.** What does randomized quicksort (random pivot) guarantee?
- a) Worst-case O(n log n) on every input
- b) Expected O(n log n) on every input, although the worst case is still O(n²)
- c) A stable sort
- d) O(1) time for already sorted input

**4.** What is the best-case time complexity of insertion sort?
- a) O(n)
- b) O(n²)
- c) O(n log n)
- d) O(1)

**5.** Which of the following sorting algorithms is NOT stable in its standard form?
- a) Merge sort
- b) Insertion sort
- c) Bubble sort
- d) Heap sort

**6.** Which sorting algorithm performs at most n − 1 swaps on an array of n elements?
- a) Bubble sort
- b) Selection sort
- c) Insertion sort
- d) Quicksort

**7.** Binary search can be applied correctly only when the data is:
- a) sorted and stored with random (index) access
- b) free of duplicate values
- c) of a size that is a power of 2
- d) stored in a singly linked list

**8.** Roughly how many comparisons does binary search need in the worst case on a sorted array of 1,000,000 elements?
- a) 100
- b) 20
- c) 1,000
- d) 500,000

**9.** Linear search is used on an unsorted list of 100 distinct items, and the key is equally likely to be any of them. What is the average number of comparisons for a successful search?
- a) 100
- b) 7
- c) 50.5
- d) 25

**10.** What is the time complexity of this loop?

```c
for (i = 1; i < n; i = i * 2)
    count++;
```

- a) O(n)
- b) O(n log n)
- c) O(log n)
- d) O(√n)

**11.** What is the time complexity of this code?

```c
for (i = 0; i < n; i++)
    for (j = 0; j < i; j++)
        count++;
```

- a) O(n)
- b) O(n log n)
- c) O(2ⁿ)
- d) O(n²)

**12.** What is the time complexity of this code?

```c
for (i = 1; i <= n; i++)
    for (j = 1; j < n; j = j * 2)
        count++;
```

- a) O(n log n)
- b) O(n²)
- c) O(n)
- d) O(log² n)

**13.** How many times is "*" printed by the call `f(5)`?

```c
void f(int n) {
    if (n == 0) return;
    printf("*");
    f(n - 1);
    f(n - 1);
}
```

- a) 5
- b) 10
- c) 32
- d) 31

**14.** What is the time complexity of computing the n-th Fibonacci number with the plain recursion `fib(n) = fib(n-1) + fib(n-2)` (no memoization)?
- a) O(n)
- b) O(n log n)
- c) Exponential, O(2ⁿ)
- d) O(n²)

**15.** What is the space complexity of the recursive factorial function `fact(n) = n * fact(n-1)`?
- a) O(n)
- b) O(1)
- c) O(log n)
- d) O(n²)

**16.** What does the recurrence T(n) = 2T(n/2) + n solve to?
- a) O(n)
- b) O(n²)
- c) O(log n)
- d) O(n log n)

**17.** What does the recurrence T(n) = T(n/2) + 1 solve to?
- a) O(log n)
- b) O(n)
- c) O(1)
- d) O(n log n)

**18.** The 0/1 knapsack problem is solved optimally in practice using:
- a) a greedy choice by value/weight ratio
- b) dynamic programming
- c) breadth-first search
- d) binary search

**19.** Coins of value {1, 3, 4} are available in unlimited supply. To make 6 using the fewest coins, how many coins does the greedy method (always take the largest coin that fits) use, and how many does the optimal solution use?
- a) Greedy 2, optimal 2
- b) Greedy 3, optimal 2
- c) Greedy 3, optimal 3
- d) Greedy 2, optimal 3

**20.** Which two properties make a problem suitable for dynamic programming?
- a) Greedy-choice property only
- b) Independent subproblems only
- c) Sorted input and unique keys
- d) Overlapping subproblems and optimal substructure

**21.** Memoization is best described as:
- a) top-down dynamic programming that caches results of recursive calls
- b) bottom-up filling of a table without recursion
- c) a greedy strategy
- d) a backtracking strategy

**22.** Which algorithm does NOT follow the divide-and-conquer approach?
- a) Merge sort
- b) Binary search
- c) Prim's minimum spanning tree algorithm
- d) Quicksort

**23.** Bubble sort (ascending) is applied to `5 1 4 2 8`. What is the array after the first pass?
- a) 1 5 4 2 8
- b) 1 4 2 5 8
- c) 1 2 4 5 8
- d) 1 4 5 2 8

**24.** Selection sort (ascending, swap the minimum into place) is applied to `29 10 14 37 13`. What is the array after two passes?
- a) 10 13 14 37 29
- b) 10 14 13 37 29
- c) 10 13 29 37 14
- d) 10 29 14 37 13

**25.** What is the lower bound on the worst-case number of comparisons for any comparison-based sorting algorithm?
- a) Ω(n)
- b) Ω(log n)
- c) Ω(n log n)
- d) Ω(n²)

**26.** Counting sort sorts n integers in the range 0 to k. Which statement is true?
- a) It is not comparison-based and runs in O(n + k)
- b) It is comparison-based, so it needs Ω(n log n)
- c) It is always unstable
- d) It needs no extra memory

**27.** Which design paradigm does Dijkstra's shortest-path algorithm follow?
- a) Dynamic programming
- b) Divide and conquer
- c) Backtracking
- d) Greedy

**28.** Which function grows fastest as n becomes large?
- a) 2ⁿ
- b) n³
- c) n!
- d) n log n

**29.** How much extra memory does standard (array-based) merge sort need?
- a) O(1)
- b) O(log n)
- c) O(n²)
- d) O(n)

**30.** A knapsack has capacity 10. The items are A (weight 5, value 50), B (weight 4, value 20) and C (weight 6, value 48). If items may be taken in fractions, what is the maximum total value?
- a) 70
- b) 98
- c) 90
- d) 118

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | Always splits in half and merges in linear time: O(n log n) in every case. |
| 2 | c | Sorted input + first-element pivot makes every partition of size n − 1 and 0 → O(n²). |
| 3 | b | Trap: randomization makes bad splits unlikely for any input, but an unlucky run is still O(n²). |
| 4 | a | Already sorted input: one comparison per element. |
| 5 | d | Heap sort's swaps across the heap can reorder equal keys. Merge, insertion and bubble are stable. |
| 6 | b | One swap per pass to place the minimum: at most n − 1 swaps. |
| 7 | a | It needs ordering to discard half and O(1) access to the middle element. |
| 8 | b | log₂ 10⁶ ≈ 19.9 → about 20 comparisons. |
| 9 | c | (1 + 2 + … + 100)/100 = (n + 1)/2 = 50.5. |
| 10 | c | i doubles each time: about log₂ n iterations. |
| 11 | d | Inner loop runs 0 + 1 + … + (n − 1) = n(n − 1)/2 times. |
| 12 | a | Outer n times × inner log₂ n times. |
| 13 | d | P(n) = 1 + 2P(n − 1), P(0) = 0 → 1, 3, 7, 15, 31 = 2⁵ − 1. |
| 14 | c | Each call branches twice and subproblems are recomputed: exponential (≈ 1.618ⁿ, bounded by O(2ⁿ)). |
| 15 | a | n nested calls wait on the stack at the deepest point: O(n). |
| 16 | d | Merge-sort recurrence (Master theorem case 2). |
| 17 | a | Binary-search recurrence: halving gives log₂ n levels. |
| 18 | b | Items cannot be split, so greedy by ratio can fail; DP over capacity gives the optimum. |
| 19 | b | Greedy: 4 + 1 + 1 = 3 coins. Optimal: 3 + 3 = 2 coins. |
| 20 | d | Overlap makes caching worthwhile; optimal substructure lets the answer be built from sub-answers. |
| 21 | a | Memoization = top-down; tabulation = bottom-up. |
| 22 | c | Prim is greedy. The other three split the problem into smaller parts. |
| 23 | b | (5,1) swap → 1 5 4 2 8; (5,4) swap → 1 4 5 2 8; (5,2) swap → 1 4 2 5 8; (5,8) no swap. |
| 24 | a | Pass 1: min 10 ↔ 29 → 10 29 14 37 13. Pass 2: min of rest 13 ↔ 29 → 10 13 14 37 29. |
| 25 | c | A decision tree for n! orderings has height ≥ log₂(n!) = Ω(n log n). |
| 26 | a | It counts occurrences instead of comparing; standard counting sort is stable and uses O(n + k) extra space. |
| 27 | d | It always finalises the closest unvisited vertex — a greedy choice. |
| 28 | c | n! eventually dominates 2ⁿ, which dominates any polynomial. |
| 29 | d | Merging needs an auxiliary array of size n. |
| 30 | c | Ratios: A 10, C 8, B 5. Take all of A (50, weight 5), then 5/6 of C (5 × 8 = 40) → 90. Trap: 70 is the 0/1 answer (A + B). |

</details>
