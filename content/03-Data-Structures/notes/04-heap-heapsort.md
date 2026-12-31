# Heap and Heap Sort (written-exam focus)

Bangladesh Bank AD (ICT) 2025 asked to **build a min-heap** from given numbers. Exams also ask heap insert, delete and a **heap sort trace**. You have already practised bottom-up heap building; this note puts the whole topic in one place, with every step shown.

---

## 1. What a heap is

### What happens

A **binary heap** is a **complete binary tree** (see [binary trees](02-binary-trees.md), section 1.3) with an order rule between each parent and its children:

- **Max-heap:** every parent ≥ its children. The **largest** key is at the root.
- **Min-heap:** every parent ≤ its children. The **smallest** key is at the root.

There is **no order between siblings** or between left and right subtrees. A heap is not a BST, and it is not sorted.

Because it is complete, a heap is stored in an **array** in level order, with no pointers (0-based):
- left child of i = 2i + 1, right child = 2i + 2, parent = ⌊(i − 1)/2⌋.

```
Max-heap                      Array
            90
          /    \              index: 0  1  2  3  4  5
        70      80            value: 90 70 80 20 60 50
       /  \    /
     20   60  50
```

### Key points

| Operation | Time |
|---|---|
| Find max (max-heap) / min (min-heap) | O(1): it is the root |
| Insert | O(log n) |
| Delete the root | O(log n) |
| Build a heap from n items (bottom-up) | **O(n)** |
| Heap sort | O(n log n) |

**Uses:** priority queues (the most urgent job leaves first), heap sort, Dijkstra's and Prim's algorithms, finding the k largest values, OS job scheduling.

---

## 2. Insert (sift up)

### What happens

1. Put the new key at the **next free position**: the end of the array, which is the leftmost free place on the last level, so the tree stays complete.
2. **Sift up** (bubble up): while the key is larger than its parent (max-heap), swap it with the parent.

### Worked example

Max-heap [50, 30, 40, 10, 20, 35]. Insert **45**.

```
Step 1: add at index 6 (right child of 40)

            50
          /    \
        30      40
       /  \    /  \
     10   20  35   45
```

Step 2: parent of index 6 = index 2 (40). 45 > 40 → swap.

```
            50
          /    \
        30      45
       /  \    /  \
     10   20  35   40
```

Step 3: parent of index 2 = index 0 (50). 45 < 50 → stop.

Result: **[50, 30, 45, 10, 20, 35, 40]**. At most one swap per level, so O(log n).

---

## 3. Delete the root (sift down)

### What happens

A heap only removes its root (the max or the min).
1. Take out the root.
2. Move the **last** element to the root (this keeps the tree complete).
3. **Sift down** (heapify): while the key is smaller than its **larger** child (max-heap), swap it with that larger child.

Why the **larger** child: after the swap, that child becomes the parent of the other child, so it must be the bigger of the two.

### Worked example

From [50, 30, 45, 10, 20, 35, 40], delete the max.

1. Remove 50. Move the last element, 40, to the root: [40, 30, 45, 10, 20, 35].
2. Children of 40 are 30 and 45. The larger is 45, and 40 < 45 → swap: [45, 30, 40, 10, 20, 35].
3. Now 40 is at index 2; its only child is 35 (index 5). 40 > 35 → stop.

Result: **[45, 30, 40, 10, 20, 35]**, and 50 was returned.

---

## 4. Building a heap

### 4.1 Bottom-up (Floyd's method), O(n)

1. Put the numbers in the array as given.
2. Start at the **last non-leaf node**, index ⌊n/2⌋ − 1, and go backwards to index 0.
3. At each index, **sift down**.

Leaves (indices ⌊n/2⌋ to n − 1) are already heaps of size one, so they are skipped.

### Worked example: the AD 2025 question

Build a **min-heap** from **56, 33, 48, 29, 99, 12, 344**.

Array: [56, 33, 48, 29, 99, 12, 344], n = 7. Last non-leaf = ⌊7/2⌋ − 1 = **2**.

```
Starting tree
              56
           /      \
         33        48
        /  \      /  \
      29    99  12    344
```

**i = 2 (48):** children 12 and 344; smaller is 12; 48 > 12 → swap.
[56, 33, **12**, 29, 99, **48**, 344]

**i = 1 (33):** children 29 and 99; smaller is 29; 33 > 29 → swap.
[56, **29**, 12, **33**, 99, 48, 344]

**i = 0 (56):** children 29 and 12; smaller is 12; 56 > 12 → swap.
[**12**, 29, **56**, 33, 99, 48, 344]
Keep sifting 56 down from index 2: children 48 and 344; smaller is 48; 56 > 48 → swap.
[12, 29, **48**, 33, 99, **56**, 344]

```
Final min-heap
              12
           /      \
         29        48
        /  \      /  \
      33    99  56    344
```

**Answer: [12, 29, 48, 33, 99, 56, 344]**, with 4 swaps.

Check: every parent is smaller than its children (12 < 29, 48; 29 < 33, 99; 48 < 56, 344).

### 4.2 One-by-one insertion, O(n log n)

Insert the keys one at a time with sift up (section 2). For the same numbers:

| Insert | Heap after |
|---|---|
| 56 | [56] |
| 33 | [33, 56] |
| 48 | [33, 56, 48] |
| 29 | [29, 33, 48, 56] |
| 99 | [29, 33, 48, 56, 99] |
| 12 | [12, 33, 29, 56, 99, 48] |
| 344 | [12, 33, 29, 56, 99, 48, 344] |

This is a **different, but also valid**, min-heap. Both methods are correct; if the question does not name a method, say which one you use. Bottom-up is faster (O(n)) and is the standard "heapify" answer.

---

## 5. Heap sort

### What happens

Heap sort has two phases. To sort in **ascending** order, use a **max-heap**.

- **Phase 1:** build a max-heap from the array (bottom-up, section 4.1). This is done **once**.
- **Phase 2:** take out the largest number again and again. This is done **n − 1 times**.

(For descending order, use a min-heap.)

### Phase 1: build the max-heap for [20, 50, 10, 40, 30, 60]

n = 6, so the last non-leaf is index ⌊6/2⌋ − 1 = **2**. Go from index 2 back to index 0.

```
Start                  i = 2: 10 ↔ 60         i = 0: 20 ↔ 60

       20                     20                     60
     /    \                 /    \                 /    \
   50      10             50      60             50      20
  /  \    /              /  \    /              /  \    /
40   30  60            40   30  10            40   30  10
```

- **i = 2 (10):** its child 60 is larger → swap.
- **i = 1 (50):** its children 40 and 30 are smaller → no swap.
- **i = 0 (20):** its children are 50 and 60. The larger is 60 → swap. Now 20 has one child, 10, which is smaller → stop.

Max-heap: **[60, 50, 20, 40, 30, 10]**

### Phase 2: the idea

This array is a heap, but it is **not sorted**. A max-heap promises only one thing: **the largest number is at the root.** Phase 2 uses that one promise again and again.

Think of a pile of boxes where the heaviest is always on top. Take the top box and put it at the far end of the shelf. Rearrange the pile so that the next heaviest comes to the top. Take it, and put it just before the first one. When the pile is finished, the shelf is in order.

Every round has the same three moves:

| Move | What you do | Why |
|---|---|---|
| **1. Swap** | Exchange the root with the **last** node of the heap | The largest goes to the end, where it belongs |
| **2. Cut** | Remove that last node from the heap (size − 1) | It is finished and must not move again |
| **3. Sift down** | Move the new root down until the heap is correct | A small number is now on top, so the rule is broken there |

In the trees below, **[60]** in brackets means "finished, no longer part of the heap". In the arrays, everything **after the bar |** is finished.

### Phase 2: every round with trees

#### Round 1: 60 goes to its place

```
Heap                   Swap 60 ↔ 10, cut

       60                     10
     /    \                 /    \
   50      20             50      20
  /  \    /              /  \
40   30  10            40   30 [60]
```

60 and 10 change places, and 60 is cut off. Array: [10, 50, 20, 40, 30 | **60**]

Now 10 is on top, which is wrong. Sift it down:

```
Sift: 10 ↔ 50          Sift: 10 ↔ 40

       50                     50
     /    \                 /    \
   10      20             40      20
  /  \                   /  \
40   30                10   30
```

- 10 has children 50 and 20. The **larger** is 50 → swap.
- 10 now has children 40 and 30. The larger is 40 → swap.
- 10 has no children → stop.

Heap again: [50, 40, 20, 10, 30 | **60**]. The next largest, 50, has come to the root by itself.

#### Round 2: 50 goes to its place

```
Heap                   Swap 50 ↔ 30, cut      Sift: 30 ↔ 40

       50                     30                     40
     /    \                 /    \                 /    \
   40      20             40      20             30      20
  /  \                   /                      /
10   30                10  [50]               10
```

- Swap 50 and 30, then cut 50.
- 30 has children 40 and 20. The larger is 40 → swap.
- 30 now has only one child, 10, which is smaller → stop. (50 is not its child any more, because it was cut.)

Array: [40, 30, 20, 10 | **50, 60**]

#### Round 3: 40 goes to its place

```
Heap                   Swap 40 ↔ 10, cut      Sift: 10 ↔ 30

       40                     10                     30
     /    \                 /    \                 /    \
   30      20             30      20             10      20
  /
10                     [40]
```

- Swap 40 and 10, then cut 40.
- 10 has children 30 and 20. The larger is 30 → swap. No children left → stop.

Array: [30, 10, 20 | **40, 50, 60**]

#### Round 4: 30 goes to its place

```
Heap                   Swap 30 ↔ 20, cut

       30                     20
     /    \                 /
   10      20             10     [30]
```

- Swap 30 and 20, then cut 30.
- 20 has one child, 10, which is smaller → **no sift needed**.

Array: [20, 10 | **30, 40, 50, 60**]

#### Round 5: 20 goes to its place

```
Heap                   Swap 20 ↔ 10, cut

       20                     10
     /
   10                    [20]
```

- Swap 20 and 10, then cut 20. Only 10 is left, and it is already in its place.

**Sorted: [10, 20, 30, 40, 50, 60]**

### Phase 2 in one table

Write this table in the exam, and draw the tree for the first one or two rounds.

| Round | Swap root and last | Sift down | Array (heap \| finished) |
|---|---|---|---|
| start | | | [60, 50, 20, 40, 30, 10] |
| 1 | 60 ↔ 10 | 10 ↔ 50, then 10 ↔ 40 | [50, 40, 20, 10, 30 \| 60] |
| 2 | 50 ↔ 30 | 30 ↔ 40 | [40, 30, 20, 10 \| 50, 60] |
| 3 | 40 ↔ 10 | 10 ↔ 30 | [30, 10, 20 \| 40, 50, 60] |
| 4 | 30 ↔ 20 | none | [20, 10 \| 30, 40, 50, 60] |
| 5 | 20 ↔ 10 | none | [10 \| 20, 30, 40, 50, 60] |

The heap side gets shorter by one each round, and the finished side grows by one.

### Questions that usually cause confusion

- **Why swap with the last node and not another one?** Two reasons. The end of the array is where the largest number belongs, and the last node is the only one you can cut without breaking the shape of a complete tree.
- **Why sift only the root?** Only the root changed. The left and right subtrees are still correct heaps, so there is nothing to repair inside them.
- **Why choose the larger child?** In round 1, if 10 were swapped with 20, then 20 would stand above 50. That breaks the max-heap rule.
- **When do I stop sifting?** When the number is larger than its children, or when it has no children left **inside the heap**.
- **Why n − 1 rounds and not n?** When one number is left, it must be the smallest, and it is already at the front.
- **Why O(n log n)?** There are n − 1 rounds, and each sift goes down at most the height of the tree, which is log n.

### Key points

| Point | Heap sort |
|---|---|
| Time (best, average, worst) | O(n log n) in every case |
| Extra space | O(1): sorts inside the array (in-place) |
| Stable? | **No**: equal keys can change order |
| Compared with [quick sort](05-quick-sort.md) | Quick sort is usually faster in practice, but its worst case is O(n²); heap sort is never worse than O(n log n) |
| Compared with merge sort | Merge sort is stable but needs O(n) extra space |

---

## 6. How to write heap answers in the exam

1. State the type (min or max) and the method (bottom-up or insertion).
2. Write the array and draw the starting tree.
3. Show each step: the index, the comparison, the swap, and the array after it.
4. Draw the final tree and write the final array.
5. Add one line: "Every parent is smaller than its children, so it is a valid min-heap; build time O(n)."

---

## Practice problems

1. Build a **max-heap** bottom-up from 12, 7, 25, 3, 30, 18. Show each step.
2. Insert 60 into the max-heap [50, 30, 40, 10, 20, 35]. Show the swaps.
3. Delete the root from the min-heap [12, 29, 48, 33, 99, 56, 344].
4. Sort 15, 5, 20, 1, 17, 10 in ascending order with heap sort; show phase 1 and phase 2.
5. Is [10, 20, 15, 30, 25, 5] a min-heap? If not, which parent–child pair breaks the rule?
6. Why is heap building bottom-up O(n), while inserting one by one is O(n log n)? Answer in two lines.

<details>
<summary>Answers</summary>

**1.** n = 6, start at index 2.
- i = 2 (25): child 18 → 25 is larger, no swap.
- i = 1 (7): children 3 and 30 → swap with 30: [12, 30, 25, 3, 7, 18].
- i = 0 (12): children 30 and 25 → swap with 30: [30, 12, 25, 3, 7, 18]; 12 at index 1, children 3 and 7 → no swap.

Max-heap **[30, 12, 25, 3, 7, 18]**.

**2.** Add 60 at index 6 (child of 40) → 60 > 40, swap → index 2; parent 50 → 60 > 50, swap → root.
Result **[60, 30, 50, 10, 20, 35, 40]**.

**3.** Remove 12; move 344 to the root: [344, 29, 48, 33, 99, 56]. Smaller child 29 → swap: [29, 344, 48, 33, 99, 56]. At index 1, children 33 and 99, smaller 33 → swap: [29, 33, 48, 344, 99, 56].
Result **[29, 33, 48, 344, 99, 56]**.

**4.** Phase 1: [15, 5, 20, 1, 17, 10] → i = 2 (20): child 10, no swap → i = 1 (5): children 1, 17 → swap with 17: [15, 17, 20, 1, 5, 10] → i = 0 (15): children 17, 20 → swap with 20: [20, 17, 15, 1, 5, 10]; 15 at index 2, child 10 → no swap. Max-heap [20, 17, 15, 1, 5, 10].

Phase 2:
- 20 ↔ 10 → [10, 17, 15, 1, 5 | 20] → sift 10: swap with 17 → [17, 10, 15, 1, 5 | 20]; 10's children 1, 5 → no swap.
- 17 ↔ 5 → [5, 10, 15, 1 | 17, 20] → swap with 15 → [15, 10, 5, 1 | 17, 20].
- 15 ↔ 1 → [1, 10, 5 | 15, 17, 20] → swap with 10 → [10, 1, 5 | ...].
- 10 ↔ 5 → [5, 1 | 10, 15, 17, 20] → no swap.
- 5 ↔ 1 → [1 | 5, 10, 15, 17, 20].

Sorted **[1, 5, 10, 15, 17, 20]**.

**5.** No. Index 2 holds 15 and its child at index 5 holds 5; 15 > 5 breaks the min-heap rule.

**6.** Bottom-up: most nodes are near the bottom and sift down only a short distance (half the nodes are leaves and do not move at all), so the total work adds up to O(n). Insertion: each new key can sift up the full height, log n, so n inserts cost O(n log n).

</details>
