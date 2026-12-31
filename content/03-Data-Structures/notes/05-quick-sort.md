# Quick Sort (from zero, written-exam focus)

This note assumes you remember nothing. Read sections 1 to 3 slowly; they hold the whole idea. The rest is code, complexity and exam answers.

The exam asks three things: **trace** quick sort on given numbers, **write the algorithm or C code**, and **compare it with merge sort**.

---

## 1. The idea in one story

A teacher wants to line up students by height. She picks one student, Rafi, and says: "Everyone **shorter** than Rafi, go to his left. Everyone **taller**, go to his right."

```
        shorter than Rafi   │ Rafi │   taller than Rafi
        (any order)                    (any order)
```

The left group is not sorted. The right group is not sorted. But **Rafi is now standing in his final place**, and he will never move again. Exactly the right number of students are on his left.

Now she does the same thing inside the left group, and the same inside the right group. When every group has one student or none, the whole line is sorted.

That is quick sort. Rafi is the **pivot**. Splitting around him is the **partition**.

**The one sentence to remember:** *each partition puts one element, the pivot, in its final place.*

### The three steps

1. **Pick** a pivot.
2. **Partition:** smaller elements to its left, larger to its right.
3. **Repeat** on the left part and on the right part.

This is **divide and conquer**. There is no "combine" step at the end, because once the parts are sorted, the whole array is already sorted.

---

## 2. Partition: the only hard part

If you understand this section, you understand quick sort.

We use the **last element as the pivot** (the Lomuto method). It has the shortest code and the easiest trace.

### Two pointers

- **j** walks from left to right and looks at every element.
- **i** marks the **end of the "smaller" group**. At first that group is empty, so i starts just before the array, at **−1**.

### One rule

> If a[j] is **smaller than the pivot**: move i one step right, then swap a[i] and a[j].
> If not: do nothing. Just move j.

In plain words: "Found a small one? Make the small group one place bigger, and put it there."

### The last move

When j has seen everything, swap the pivot with **a[i + 1]**, the first element of the "larger" group. The pivot now stands between the two groups.

### Worked example: [7, 2, 9, 4, 3, 8, 5]

Pivot = **5** (the last one). Start with i = −1.

| j | a[j] | Smaller than 5? | i after | Action | Array |
|---|---|---|---|---|---|
| 0 | 7 | No | −1 | nothing | [7, 2, 9, 4, 3, 8, 5] |
| 1 | 2 | **Yes** | 0 | swap a[0], a[1] | [**2**, 7, 9, 4, 3, 8, 5] |
| 2 | 9 | No | 0 | nothing | [2, 7, 9, 4, 3, 8, 5] |
| 3 | 4 | **Yes** | 1 | swap a[1], a[3] | [2, **4**, 9, 7, 3, 8, 5] |
| 4 | 3 | **Yes** | 2 | swap a[2], a[4] | [2, 4, **3**, 7, 9, 8, 5] |
| 5 | 8 | No | 2 | nothing | [2, 4, 3, 7, 9, 8, 5] |
| end | | | | swap a[3], a[6] (pivot) | [2, 4, 3, **5**, 9, 8, 7] |

Look at the result:

```
[ 2  4  3 ]   5   [ 9  8  7 ]
  all < 5   final    all > 5
```

5 is at index 3. In the sorted array, 5 is also at index 3. It is finished.

**What the array looks like in the middle of the work** (at j = 4, before its swap):

```
  2   4  |  9   7  |  3   8   |  5
 smaller |  larger | not seen | pivot
      i               j
```

There are always these four zones. The rule only moves the borders.

---

## 3. The full sort

Now repeat on each side.

**Left part [2, 4, 3]**, pivot 3:
- 2 < 3 → it stays at the front. 4 is not smaller.
- Put the pivot after 2: **[2, 3, 4]**. The number 3 is final. The parts [2] and [4] have one element each, so they are done.

**Right part [9, 8, 7]**, pivot 7:
- 9 and 8 are not smaller, so the smaller group is empty.
- The pivot goes to the front: **[7, 8, 9]**. The number 7 is final. The part [8, 9] remains.

**Part [8, 9]**, pivot 9:
- 8 < 9 → it stays. 9 is final. The part [8] is done.

**Sorted: [2, 3, 4, 5, 7, 8, 9]**

### Draw this tree in the exam

```
            [7 2 9 4 3 8 5]          pivot 5
              /         \
        [2 4 3]    5    [9 8 7]      pivots 3 and 7
         /   \             \
       [2] 3 [4]        7  [8 9]     pivot 9
                            /
                          [8] 9
```

Read the finished numbers from left to right: 2 3 4 5 7 8 9.

---

## 4. The algorithm and the C code

### Algorithm

```
QUICKSORT(A, low, high)
    if low < high
        p = PARTITION(A, low, high)
        QUICKSORT(A, low, p - 1)
        QUICKSORT(A, p + 1, high)

PARTITION(A, low, high)
    pivot = A[high]
    i = low - 1
    for j = low to high - 1
        if A[j] < pivot
            i = i + 1
            swap A[i] and A[j]
    swap A[i + 1] and A[high]
    return i + 1
```

### C program

```c
#include <stdio.h>

void swap(int *first, int *second) {
    int temp = *first;
    *first = *second;
    *second = temp;
}

int partition(int a[], int low, int high) {
    int pivot = a[high];
    int i = low - 1;
    for (int j = low; j < high; j++) {
        if (a[j] < pivot) {
            i++;
            swap(&a[i], &a[j]);
        }
    }
    swap(&a[i + 1], &a[high]);
    return i + 1;
}

void quickSort(int a[], int low, int high) {
    if (low < high) {
        int p = partition(a, low, high);
        quickSort(a, low, p - 1);
        quickSort(a, p + 1, high);
    }
}

int main(void) {
    int a[] = {7, 2, 9, 4, 3, 8, 5};
    int n = sizeof(a) / sizeof(a[0]);
    quickSort(a, 0, n - 1);
    for (int i = 0; i < n; i++)
        printf("%d ", a[i]);
    return 0;
}
```

Output: `2 3 4 5 7 8 9`

### Three places where people make mistakes

- The recursive calls use **p − 1** and **p + 1**. The pivot itself is left out, because it is finished.
- i starts at **low − 1**, not at −1. It is −1 only in the first call.
- `if (low < high)` stops the recursion when a part has one element or none.

---

## 5. If the question says "first element as pivot"

Many books use the first element, with two pointers moving **towards each other**.

### The rule

1. Pivot = first element.
2. **i** moves right until it finds an element **larger** than the pivot.
3. **j** moves left from the end until it finds an element **not larger** than the pivot.
4. If i is still left of j, swap a[i] and a[j], and continue.
5. When they **cross**, swap the pivot with **a[j]**.

### Worked example: the same array, [7, 2, 9, 4, 3, 8, 5]

Pivot = **7**.

| Step | i stops at | j stops at | Action | Array |
|---|---|---|---|---|
| 1 | index 2 (9) | index 6 (5) | swap 9 and 5 | [7, 2, 5, 4, 3, 8, 9] |
| 2 | index 5 (8) | index 4 (3) | crossed: swap pivot 7 with a[4] = 3 | [3, 2, 5, 4, **7**, 8, 9] |

Now 7 is final. Repeat on [3, 2, 5, 4] and [8, 9]:

- [3, 2, 5, 4], pivot 3 → [2, **3**, 5, 4]
- [5, 4], pivot 5 → [4, **5**]
- [8, 9], pivot 8 → [**8**, 9]

**Sorted: [2, 3, 4, 5, 7, 8, 9].** The steps differ, but the answer is the same.

**In the exam:** follow the pivot the question names. If it names none, write "I take the last element as the pivot" and use section 2.

---

## 6. Time and space

### Why the best case is O(n log n)

One partition looks at every element once, so it costs about **n**. If the pivot lands near the middle, each part is half as big:

```
n                      cost n
n/2      n/2           cost n in total
n/4  n/4  n/4  n/4     cost n in total
...
```

You can halve n only about **log n** times. So: n per level × log n levels = **O(n log n)**.

Recurrence: T(n) = 2T(n/2) + O(n).

### Why the worst case is O(n²)

Sort [1, 2, 3, 4, 5] with the last element as the pivot. The pivot 5 is the largest, so everything goes to the left and nothing to the right. Next the pivot is 4, and the same happens again.

```
[1 2 3 4 5] → [1 2 3 4] → [1 2 3] → [1 2] → [1]
 4 compares     3            2         1         total 10
```

The size falls by only **one** each time. The total is (n − 1) + (n − 2) + … + 1 = **n(n − 1)/2**, which is O(n²).

Recurrence: T(n) = T(n − 1) + O(n).

**When it happens:** the pivot is always the smallest or the largest. With a first or last pivot, that means an array **already sorted, reverse sorted, or with all values equal**. This surprises people: a sorted array is the bad case.

### How to avoid it

- **Random pivot:** choose any element at random. The worst case becomes very unlikely, but it is still possible.
- **Median of three:** take the middle value of the first, middle and last elements.
- Many libraries switch to heap sort when the recursion gets too deep (**introsort**).

### Key points

| Point | Quick sort |
|---|---|
| Best | O(n log n) |
| Average | O(n log n) |
| Worst | **O(n²)** |
| Extra space | No second array. The recursion stack needs O(log n) on average, O(n) in the worst case |
| In-place? | Yes |
| Stable? | **No** |
| Method | Divide and conquer |

**Why it is not stable:** sort [4a, 4b, 1] with pivot 1. No element is smaller, so 1 is swapped with 4a, giving [1, 4b, 4a]. The two 4s have changed order.

---

## 7. Merge sort and quick sort

This comparison is on your must-know list.

| Point | Merge sort | Quick sort |
|---|---|---|
| How it splits | Always at the middle | Around a pivot |
| Where the work is | In **combining** (merging) | In **splitting** (partition) |
| Best and average time | O(n log n) | O(n log n) |
| Worst time | **O(n log n)** | **O(n²)** |
| Extra memory | O(n), a second array | O(log n), the stack only |
| Stable | Yes | No |
| In-place | No | Yes |
| Good for | Linked lists, files too big for memory, when order of equal items matters | Arrays in memory |
| In practice | Steady | Usually faster on arrays, because it uses the CPU cache well |

**Memory aid:** merge sort splits easily and joins with effort. Quick sort splits with effort and joins for free.

**Bank example:** sorting transactions by amount while keeping equal amounts in time order needs a **stable** sort, so choose merge sort. Sorting a plain array of account balances in memory: quick sort.

---

## 8. How to write the answer

For a **trace** question:

1. One line of definition: "Quick sort is a divide and conquer algorithm that places a pivot in its final position and sorts the two parts recursively."
2. State the pivot you use.
3. Show the **first partition in full**, as a table like section 2.
4. For the smaller parts, show only the result of each partition.
5. Draw the tree from section 3.
6. End with the sorted array and the complexity: best and average O(n log n), worst O(n²).

---

## Two-minute revision

- Pivot → smaller left, larger right → repeat on both sides.
- **Each partition fixes one element for ever.**
- Lomuto: pivot last, i = low − 1, j scans. Small one found → i++, swap. At the end, pivot goes to i + 1.
- First-element pivot: i looks for larger, j looks for smaller, swap; when they cross, swap the pivot with a[j].
- Recursion on (low, p − 1) and (p + 1, high).
- Best and average O(n log n), worst O(n²) on sorted data with a first or last pivot.
- In-place, **not** stable.

## Practice

Try 1 and 3 in your head or on paper. Then open the answers.

1. Do **one partition** of [10, 80, 30, 90, 40, 50, 70] with the last element as the pivot.
2. Sort [6, 3, 8, 1, 5] completely, last element as the pivot.
3. After one partition, an array is [3, 1, 2, 6, 9, 7, 8]. Which elements could have been the pivot?
4. Do one partition of [35, 50, 15, 25, 80, 20, 90, 45] with the **first** element as the pivot.
5. How many comparisons does quick sort make on [1, 2, 3, 4, 5, 6] with the last element as the pivot?
6. An array is almost sorted. Would you use quick sort with the last element as the pivot? What would you change?

<details>
<summary>Answers</summary>

**1.** Pivot 70, i = −1.

| j | a[j] | < 70? | i | Array |
|---|---|---|---|---|
| 0 | 10 | Yes | 0 | [10, 80, 30, 90, 40, 50, 70] |
| 1 | 80 | No | 0 | same |
| 2 | 30 | Yes | 1 | [10, 30, 80, 90, 40, 50, 70] |
| 3 | 90 | No | 1 | same |
| 4 | 40 | Yes | 2 | [10, 30, 40, 90, 80, 50, 70] |
| 5 | 50 | Yes | 3 | [10, 30, 40, 50, 80, 90, 70] |
| end | | | | swap a[4], a[6] → **[10, 30, 40, 50, 70, 90, 80]** |

**2.** Pivot 5: 6 no; 3 yes → [3, 6, 8, 1, 5]; 8 no; 1 yes → [3, 1, 8, 6, 5]; pivot to index 2 → [3, 1, **5**, 6, 8].
Left [3, 1], pivot 1 → [**1**, 3]. Right [6, 8], pivot 8 → [6, **8**].
Sorted **[1, 3, 5, 6, 8]**.

**3.** The pivot must have only smaller elements on its left and only larger ones on its right. Only **6** fits: 3, 1, 2 are smaller, and 9, 7, 8 are larger.

**4.** Pivot 35. i stops at 50 (index 1), j stops at 20 (index 5) → swap: [35, 20, 15, 25, 80, 50, 90, 45]. Then i stops at 80 (index 4), j stops at 25 (index 3): crossed. Swap 35 with 25 → **[25, 20, 15, 35, 80, 50, 90, 45]**.

**5.** The array is sorted, so this is the worst case: 5 + 4 + 3 + 2 + 1 = **15** = n(n − 1)/2.

**6.** No. An almost sorted array is close to the worst case, O(n²). Use a random or median-of-three pivot. For an almost sorted array, insertion sort is also a good choice.

</details>

## Related

- [Heap and heap sort](04-heap-heapsort.md)
- [Sorting complexity table](../../../BB-AD-ICT-2026/03-Data-Structures-Algorithms/notes.md) for all algorithms side by side
