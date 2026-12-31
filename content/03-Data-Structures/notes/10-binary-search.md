# Linear and Binary Search (written-exam focus, with C code)

Written exams ask searching as **"trace binary search for key x in this array"**, **"write a binary search function"**, and **"compare linear and binary search"**. All the C code here has been compiled and run.

---

## 1. Linear search

### What happens

Check the items one by one from the start until you find the key or run out of items. It works on **any** list: sorted or not, array or linked list.

```c
int linearSearch(int a[], int n, int key) {
    for (int i = 0; i < n; i++)
        if (a[i] == key) return i;     /* found: return its index */
    return -1;                          /* not found */
}
```

### Key points

| Case | Comparisons | Time |
|---|---|---|
| Best: key is first | 1 | O(1) |
| Worst: key is last or absent | n | O(n) |
| Average (key present) | about n/2 | O(n) |

---

## 2. Binary search

### What happens

Binary search needs a **sorted** array. Look at the **middle** item:
- if it equals the key, you are done;
- if the key is **larger**, the key can only be in the **right half**, so throw away the left half;
- if the key is **smaller**, throw away the right half.

Each comparison halves the part still to be searched. It is how you look up a word in a printed dictionary: open in the middle, decide which half, and repeat.

Three variables mark the part still being searched: `low`, `high` and `mid = (low + high) / 2` (integer division, rounding down).

### Iterative C code

```c
int binarySearch(int a[], int n, int key) {
    int low = 0, high = n - 1;
    while (low <= high) {
        int mid = low + (high - low) / 2;   /* same as (low + high) / 2, but cannot overflow */
        if (a[mid] == key) return mid;       /* found */
        else if (a[mid] < key) low = mid + 1;   /* key is in the right half */
        else high = mid - 1;                     /* key is in the left half */
    }
    return -1;                               /* low > high: not found */
}
```

### Recursive C code

```c
int bsRec(int a[], int low, int high, int key) {
    if (low > high) return -1;
    int mid = low + (high - low) / 2;
    if (a[mid] == key) return mid;
    if (a[mid] < key) return bsRec(a, mid + 1, high, key);
    return bsRec(a, low, mid - 1, key);
}
```

Called as `bsRec(a, 0, n - 1, key)`.

---

## 3. Worked traces

Array (11 sorted account numbers, indices 0 to 10):

| Index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Value | 3 | 8 | 12 | 17 | 23 | 31 | 42 | 56 | 64 | 77 | 89 |

### Trace 1: search 64 (found)

| Step | low | high | mid | a[mid] | Decision |
|---|---|---|---|---|---|
| 1 | 0 | 10 | 5 | 31 | 64 > 31 → low = 6 |
| 2 | 6 | 10 | 8 | 64 | **Found at index 8** |

2 comparisons.

### Trace 2: search 20 (not found)

| Step | low | high | mid | a[mid] | Decision |
|---|---|---|---|---|---|
| 1 | 0 | 10 | 5 | 31 | 20 < 31 → high = 4 |
| 2 | 0 | 4 | 2 | 12 | 20 > 12 → low = 3 |
| 3 | 3 | 4 | 3 | 17 | 20 > 17 → low = 4 |
| 4 | 4 | 4 | 4 | 23 | 20 < 23 → high = 3 |
| 5 | 4 | 3 | | | **low > high → not found**, return −1 |

4 comparisons. 20 would sit between 17 and 23; the search narrowed down to exactly that gap.

### Trace 3: search 89 (the last item)

| Step | low | high | mid | a[mid] | Decision |
|---|---|---|---|---|---|
| 1 | 0 | 10 | 5 | 31 | 89 > 31 → low = 6 |
| 2 | 6 | 10 | 8 | 64 | 89 > 64 → low = 9 |
| 3 | 9 | 10 | 9 | 77 | 89 > 77 → low = 10 |
| 4 | 10 | 10 | 10 | 89 | **Found at index 10** |

Linear search would have needed 11 comparisons; binary search needed 4.

---

## 4. Why it is O(log n)

After each comparison the remaining part is about half as long: n → n/2 → n/4 → ... → 1. The number of halvings until one item is left is about log₂ n. So the **worst case is ⌊log₂ n⌋ + 1 comparisons**.

| n | Worst-case comparisons, linear | Worst-case comparisons, binary |
|---|---|---|
| 11 | 11 | 4 |
| 1,000 | 1,000 | 10 |
| 1,000,000 | 1,000,000 | 20 |

A million sorted accounts can be searched in at most 20 comparisons.

---

## 5. Linear vs binary search

| Point | Linear search | Binary search |
|---|---|---|
| Data must be sorted? | No | **Yes** |
| Data structure | Array or linked list | Array (needs O(1) access to the middle) |
| Best case | O(1) | O(1) (key at the first middle) |
| Worst case | O(n) | O(log n) |
| Method | Check every item in turn | Halve the search range each step |
| Good for | Small or unsorted data; data searched only once | Large sorted data searched many times |

**Why not on a linked list?** Reaching the middle node of a linked list takes n/2 steps, so the halving no longer saves time. A **BST** or a **skip list** is used instead.

**Is it worth sorting first?** Sorting costs O(n log n). For a single search, linear search (O(n)) is cheaper. For many searches on the same data, sort once and use binary search every time.

---

## 6. Common mistakes

- Using `while (low < high)` instead of `<=`: the last remaining item is never checked (trace 3 would fail at step 4).
- Writing `low = mid` or `high = mid` instead of `mid + 1` / `mid − 1`: the range may stop shrinking, causing an infinite loop.
- Running binary search on unsorted data: the answer is meaningless.
- `(low + high) / 2` can overflow for very large indices; `low + (high − low) / 2` cannot.

---

## 7. How to write the answer in the exam

1. Write "Binary search requires the array to be sorted" and show the array with indices.
2. Draw the trace table: step, low, high, mid, a[mid], decision.
3. State the result (index, or not found when low > high) and the number of comparisons.
4. Give the C function, and the complexity O(log n).

---

## Practice problems

Array for problems 1–3: **5, 9, 14, 21, 28, 33, 40, 47, 52**

1. Trace binary search for **47**.
2. Trace binary search for **10**.
3. How many comparisons does linear search need for 47? And binary search?
4. What is the maximum number of comparisons binary search needs on 500 sorted items? On 4,096?
5. Find the bug: `while (low < high) { mid = (low + high) / 2; if (a[mid] == key) return mid; if (a[mid] < key) low = mid + 1; else high = mid - 1; }`. Give an input where it fails.
6. Modify binary search so that, in a sorted array with repeated values (for example 2, 4, 4, 4, 7, 9), it returns the **first** index of the key.

<details>
<summary>Answers</summary>

**1.** Indices 0–8.

| Step | low | high | mid | a[mid] | Decision |
|---|---|---|---|---|---|
| 1 | 0 | 8 | 4 | 28 | 47 > 28 → low = 5 |
| 2 | 5 | 8 | 6 | 40 | 47 > 40 → low = 7 |
| 3 | 7 | 8 | 7 | 47 | **Found at index 7** |

**2.**

| Step | low | high | mid | a[mid] | Decision |
|---|---|---|---|---|---|
| 1 | 0 | 8 | 4 | 28 | 10 < 28 → high = 3 |
| 2 | 0 | 3 | 1 | 9 | 10 > 9 → low = 2 |
| 3 | 2 | 3 | 2 | 14 | 10 < 14 → high = 1 |
| 4 | 2 | 1 | | | low > high → **not found** |

**3.** Linear: 8 comparisons (47 is the 8th item). Binary: 3.

**4.** ⌊log₂ 500⌋ + 1 = 8 + 1 = **9**. ⌊log₂ 4096⌋ + 1 = 12 + 1 = **13**.

**5.** With `low < high`, the loop stops when one item is left, without checking it. Example: array {5, 9}, key 9: step 1 mid = 0, 5 < 9 → low = 1; now low = high = 1, the loop ends and returns "not found" although 9 is at index 1. Fix: `while (low <= high)`.

**6.** When a match is found, remember it and keep searching the **left** half:
```c
int firstIndex(int a[], int n, int key) {
    int low = 0, high = n - 1, ans = -1;
    while (low <= high) {
        int mid = low + (high - low) / 2;
        if (a[mid] == key) { ans = mid; high = mid - 1; }  /* look further left */
        else if (a[mid] < key) low = mid + 1;
        else high = mid - 1;
    }
    return ans;
}
```
For 2, 4, 4, 4, 7, 9 and key 4, it returns **1**.

</details>
