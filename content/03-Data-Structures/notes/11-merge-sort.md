# Merge Sort (written-exam focus)

Written exams ask merge sort in three ways: **trace** it on given numbers (show the splitting and the merging), **write the algorithm or C code**, and **compare it with quick sort**. This note explains the idea from zero, traces an 8-element array fully, shows the merge step slot by slot, gives the C code, and explains why it takes O(n log n).

---

## 1. The idea: divide and conquer

### What happens

Sorting 8 numbers at once is hard. But two facts make it easy:

1. A list of **one** number is already sorted.
2. Two lists that are **already sorted** can be combined into one sorted list quickly: compare their first items, take the smaller one, and repeat.

Merge sort uses both facts:

- **Divide:** split the array into two halves, then split each half again, until every piece has one element.
- **Conquer:** each one-element piece is sorted by itself.
- **Combine (merge):** merge the pieces back in pairs, each time into a bigger sorted list, until one sorted array remains.

This pattern, **divide and conquer**, also appears in quick sort and binary search.

### Key points

- Split until size 1, then merge back in pairs.
- All the real work happens in the **merge** step.
- Merge sort does the same amount of work whatever the input order, so its time is O(n log n) in every case.

---

## 2. Full trace on 8 numbers

Sort **38, 27, 43, 3, 9, 82, 10, 15**.

### Phase 1: divide (top to bottom)

```
                 [38 27 43 3 9 82 10 15]
                 /                      \
          [38 27 43 3]              [9 82 10 15]
           /        \                /        \
       [38 27]    [43 3]         [9 82]    [10 15]
        /   \      /  \           /  \       /  \
      [38] [27]  [43] [3]       [9] [82]  [10] [15]
```

Each split cuts the list at the middle: mid = (low + high) / 2. With 8 elements, 3 levels of splitting give 8 single elements (log₂ 8 = 3).

### Phase 2: merge (bottom to top)

```
      [38] [27]  [43] [3]       [9] [82]  [10] [15]
        \   /      \  /           \  /       \  /
       [27 38]    [3 43]         [9 82]    [10 15]
           \        /                \        /
          [3 27 38 43]              [9 10 15 82]
                 \                      /
                 [3 9 10 15 27 38 43 82]
```

| Merge | Left | Right | Result | Comparisons |
|---|---|---|---|---|
| 1 | 38 | 27 | 27 38 | 1 |
| 2 | 43 | 3 | 3 43 | 1 |
| 3 | 27 38 | 3 43 | 3 27 38 43 | 3 |
| 4 | 9 | 82 | 9 82 | 1 |
| 5 | 10 | 15 | 10 15 | 1 |
| 6 | 9 82 | 10 15 | 9 10 15 82 | 3 |
| 7 | 3 27 38 43 | 9 10 15 82 | 3 9 10 15 27 38 43 82 | 7 |

**Sorted: 3, 9, 10, 15, 27, 38, 43, 82** (17 comparisons in total).

In the exam, draw both trees (divide and merge). The tree is what earns most of the marks.

---

## 3. The merge step in detail

### What happens

Take the last merge above: left = **[3, 27, 38, 43]**, right = **[9, 10, 15, 82]**.

Keep a pointer **i** at the start of the left list and **j** at the start of the right list. At each step, compare L[i] with R[j], copy the **smaller** one to the output, and move only that pointer forward. When one list runs out, copy the rest of the other list as it is: it is already sorted and every item in it is larger.

| Step | L[i] | R[j] | Smaller → output | Output so far |
|---|---|---|---|---|
| 1 | 3 | 9 | 3 (left), i moves | 3 |
| 2 | 27 | 9 | 9 (right), j moves | 3 9 |
| 3 | 27 | 10 | 10 (right), j moves | 3 9 10 |
| 4 | 27 | 15 | 15 (right), j moves | 3 9 10 15 |
| 5 | 27 | 82 | 27 (left), i moves | 3 9 10 15 27 |
| 6 | 38 | 82 | 38 (left), i moves | 3 9 10 15 27 38 |
| 7 | 43 | 82 | 43 (left), i moves | 3 9 10 15 27 38 43 |
| 8 | (left empty) | 82 | copy the rest: 82 | 3 9 10 15 27 38 43 **82** |

### Key points

- Merging two sorted lists of sizes m and n takes **at most m + n − 1 comparisons** (here 4 + 4 − 1 = 7) and at least min(m, n).
- Each item is copied once, so one merge costs O(m + n).
- The merge needs a **temporary array** to hold the output: this is why merge sort needs O(n) extra space.
- When L[i] = R[j], take the **left** one (use ≤). This keeps equal items in their original order, which makes merge sort **stable** (section 6).

---

## 4. Algorithm and C code

### Algorithm

```
MERGE-SORT(A, low, high)
1. if low < high
2.     mid = (low + high) / 2
3.     MERGE-SORT(A, low, mid)
4.     MERGE-SORT(A, mid + 1, high)
5.     MERGE(A, low, mid, high)
```

When the size is odd, the **left** half gets the extra element: for indices 0..4, mid = 2, so the halves are 0..2 (3 items) and 3..4 (2 items).

### C code

```c
#include <stdio.h>

void merge(int a[], int low, int mid, int high) {
    int n1 = mid - low + 1;          /* size of left half  */
    int n2 = high - mid;             /* size of right half */
    int L[n1], R[n2];                /* temporary arrays    */
    int i, j, k;

    for (i = 0; i < n1; i++) L[i] = a[low + i];
    for (j = 0; j < n2; j++) R[j] = a[mid + 1 + j];

    i = 0; j = 0; k = low;
    while (i < n1 && j < n2) {       /* take the smaller front item */
        if (L[i] <= R[j]) a[k++] = L[i++];   /* <= keeps it stable */
        else              a[k++] = R[j++];
    }
    while (i < n1) a[k++] = L[i++];  /* copy what is left */
    while (j < n2) a[k++] = R[j++];
}

void mergeSort(int a[], int low, int high) {
    if (low < high) {
        int mid = (low + high) / 2;
        mergeSort(a, low, mid);
        mergeSort(a, mid + 1, high);
        merge(a, low, mid, high);
    }
}

int main(void) {
    int a[] = {38, 27, 43, 3, 9, 82, 10, 15};
    int n = 8, i;
    mergeSort(a, 0, n - 1);
    for (i = 0; i < n; i++) printf("%d ", a[i]);
    return 0;                        /* prints 3 9 10 15 27 38 43 82 */
}
```

---

## 5. Why it takes O(n log n)

### What happens

Write T(n) for the time to sort n items. Sorting n items means sorting two halves and then merging n items:

**T(n) = 2T(n/2) + n**, with T(1) = constant.

Look at it level by level in the tree:

| Level | Pieces | Size of each | Merge work at this level |
|---|---|---|---|
| 0 | 1 | n | n |
| 1 | 2 | n/2 | 2 × n/2 = n |
| 2 | 4 | n/4 | 4 × n/4 = n |
| ... | ... | ... | n |
| log₂ n | n | 1 | — |

Every level does about **n** work in total, and there are **log₂ n** levels (halving n until it reaches 1). So the total is **n × log₂ n = O(n log n)**.

For n = 8: 3 levels × 8 = 24 steps at most; the trace used 17 comparisons.

The split does not depend on the values, so the tree has the same shape for sorted, reverse-sorted or random input: **best, average and worst are all O(n log n)**. (The master theorem gives the same answer: see [complexity](16-complexity-p-np.md), section 5.)

### Key points

| Point | Merge sort |
|---|---|
| Time (best, average, worst) | O(n log n) |
| Extra space | O(n) for the temporary arrays (plus O(log n) recursion stack) |
| Stable | Yes |
| In-place | No (the standard array version) |
| Method | Divide and conquer |

---

## 6. Stability, and why a bank cares

A sort is **stable** if items with **equal keys keep their original order**.

A bank sorts today's transactions by **amount**. Two transactions are Tk 500: A (made at 10:00) and C (made at 11:00). They were already in time order: A, then C.

| Before (time order) | After a stable sort by amount |
|---|---|
| A 500, B 200, C 500, D 100 | D 100, B 200, **A 500, C 500** |

A stable sort keeps A before C, so the transactions of equal amount stay in time order. An unstable sort (such as heap sort or quick sort) might put C before A. This matters when sorting by one key after another (first by time, then by amount).

Merge sort is stable because the merge takes the **left** item when the two are equal.

---

## 7. Merge sort vs quick sort (short)

| Point | Merge sort | Quick sort |
|---|---|---|
| Where the work happens | In the **merge** (combine) | In the **partition** (divide) |
| Split | Always in the middle | Around a pivot; can be uneven |
| Worst case | O(n log n) | O(n²) (bad pivots) |
| Extra space | O(n) | O(log n) stack, in-place |
| Stable | Yes | No |
| In practice | Steady, predictable | Usually faster on arrays in memory |

For the full comparison, see [quick sort](05-quick-sort.md), section 7.

---

## 8. When merge sort is the right choice

- **Linked lists:** merging only relinks nodes, so no extra array is needed, and quick sort's need for random access is avoided. Merge sort is the usual way to sort a linked list.
- **External sorting:** a bank's yearly transaction file may be far larger than RAM. The file is split into chunks that fit in memory; each chunk is sorted and written to disk; then the sorted chunks are **merged** by reading them a piece at a time. Merge sort's merge step only reads each list from front to back, which suits disk files.
- **When stability is needed**, or when a guaranteed O(n log n) worst case matters more than average speed.
- Not ideal for small arrays or when extra memory is tight: insertion sort or quick sort are used there.

---

## 9. How to write the answer in the exam

1. One line: "Merge sort is a divide-and-conquer algorithm: it splits the array into halves until each has one element, then merges sorted halves."
2. Draw the **divide tree** and the **merge tree** for the given numbers.
3. If asked about the merge, show the two-pointer table for one merge.
4. Write the algorithm (5 lines) or the C code if asked.
5. Give the recurrence T(n) = 2T(n/2) + n and the result O(n log n) for all cases; space O(n); stable.

---

## Practice problems

1. Trace merge sort on **4, 1, 3, 9, 7, 2, 8, 6**: draw the divide and merge trees and count the comparisons in each merge.
2. Trace merge sort on **50, 20, 40, 10, 30** (5 elements; the left half gets the extra element).
3. Merge the sorted lists **[2, 5, 8, 12]** and **[3, 4, 10, 15]** with a two-pointer table. How many comparisons?
4. For n = 16, how many levels does the merge sort tree have, and roughly how many steps does the merging take in total?
5. Customer records are already in order of account opening date. The bank now sorts them by branch and wants customers of the same branch to stay in date order. Should it use merge sort or heap sort? Why?

<details>
<summary>Answers</summary>

**1.**
```
Divide:  [4 1 3 9 7 2 8 6]
         [4 1 3 9]        [7 2 8 6]
         [4 1] [3 9]      [7 2] [8 6]
         [4][1][3][9]     [7][2][8][6]

Merge:   [1 4] [3 9]      [2 7] [6 8]
         [1 3 4 9]        [2 6 7 8]
         [1 2 3 4 6 7 8 9]
```
Comparisons: [4]+[1] 1, [3]+[9] 1, [1 4]+[3 9] 3, [7]+[2] 1, [8]+[6] 1, [2 7]+[6 8] 3, final 7 → **17**.

**2.** mid = 2, so the halves are [50 20 40] and [10 30]; then [50 20] and [40]; then [50] and [20].
- [50] + [20] → [20 50] (1 comparison)
- [20 50] + [40] → [20 40 50] (2)
- [10] + [30] → [10 30] (1)
- [20 40 50] + [10 30] → [10 20 30 40 50] (3)

Sorted **10 20 30 40 50**, 7 comparisons.

**3.**

| L[i] | R[j] | Output |
|---|---|---|
| 2 | 3 | 2 |
| 5 | 3 | 3 |
| 5 | 4 | 4 |
| 5 | 10 | 5 |
| 8 | 10 | 8 |
| 12 | 10 | 10 |
| 12 | 15 | 12 |
| — | 15 | 15 (copied) |

Result **[2, 3, 4, 5, 8, 10, 12, 15]**, **7 comparisons** (the maximum, 4 + 4 − 1).

**4.** log₂ 16 = **4** levels of merging, each about 16 steps → about 4 × 16 = **64** steps, which is n log₂ n.

**5.** **Merge sort**, because it is stable: customers with the same branch keep their earlier date order. Heap sort is not stable, so customers of one branch could come out in mixed date order.

</details>

---

## Related

- [Quick sort](05-quick-sort.md): the other divide-and-conquer sort.
- [Heap and heap sort](04-heap-heapsort.md): O(n log n) without extra space, but not stable.
- [Complexity and P vs NP](16-complexity-p-np.md): recurrences and the master theorem.
