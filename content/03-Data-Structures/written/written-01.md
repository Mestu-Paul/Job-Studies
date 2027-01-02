# Data Structures and Algorithms — Written Practice 01

18 questions, **10 marks** each. Every question is a concept that has already appeared in a real paper or in the coaching written lists. The data and wording are new.

**How to practise**
1. Write on paper. Give yourself 10 minutes the first time and **6 minutes** later.
2. Open the answer and mark yourself against the **marking points**.
3. If you score below 7, try again after 3 days.

**Trace questions win marks through the steps.** Draw the array or tree after every swap, probe or rotation. A correct final answer with no steps gets about half the marks.

**"Seen in"** shows where the concept came from:
- **BB AD 2025**: the Bangladesh Bank AD (ICT) written paper of 2025.
- **AP 2023**: the Bangladesh Bank Assistant Programmer written paper of 2023.
- **BB AD prelim 2026**: the preliminary MCQ paper in `BB-AD-ICT-2026/98-Question-Bank`.
- **Coaching list**: the "top 100" data-structures written list.
- **Bank IT common**: a usual bank-IT exam framing.

| Q | Topic | Priority | Seen in | Score 1 | Score 2 |
|---|---|---|---|---|---|
| 1 | Build a min-heap, insert, delete-min | ★★★ | BB AD 2025, Coaching list | | |
| 2 | Hashing: linear, quadratic, chaining, load factor | ★★★ | AP 2023, Coaching list | | |
| 3 | Complete binary tree to array | ★★★ | AP 2023, Coaching list | | |
| 4 | BST: insert, depth, traversals, delete | ★★★ | BB AD prelim 2026, Coaching list | | |
| 5 | Rebuild a tree from preorder and inorder | ★★ | Coaching list | | |
| 6 | Infix to postfix, postfix evaluation, brackets | ★★★ | BB AD prelim 2026, Coaching list | | |
| 7 | Choosing data structures for a bank; a queue from two stacks | ★★ | Coaching list, Bank IT common | | |
| 8 | Quick sort partition | ★★ | Coaching list | | |
| 9 | Merge sort and insertion sort traces | ★★ | Coaching list | | |
| 10 | Binary search | ★★ | Coaching list | | |
| 11 | BFS and DFS | ★★ | Coaching list | | |
| 12 | MST: Kruskal and Prim | ★★★ | BB AD prelim 2026 (asked 3 times), Coaching list | | |
| 13 | Dijkstra, and why Bellman-Ford | ★★ | Coaching list | | |
| 14 | Huffman coding | ★★ | Coaching list | | |
| 15 | Fractional vs 0/1 knapsack, job sequencing | ★★ | Coaching list | | |
| 16 | Big-O of code, growth comparison | ★★★ | Coaching list | | |
| 17 | Linked list program in C | ★★★ | BB AD 2025 (a program), Coaching list | | |
| 18 | AVL insert and B-tree insert | ★ | Coaching list | | |

**Coverage:** all 18 questions (100%) are concepts seen before. Six of them (Q1, Q2, Q3, Q4, Q6, Q12) came from real Bangladesh Bank papers; the rest came from the coaching written list.

---

## Q1. Bangladesh Bank's alert system keeps pending alerts in a min-heap, so the most urgent (smallest number) is served first. Build a min-heap from the array [45, 20, 60, 15, 35, 10, 50, 25] using the bottom-up method, showing every swap. Then insert 12, and perform delete-min twice. Show the array after each operation.

<details><summary>Answer</summary>

**Min-heap:** a complete binary tree in which every parent is smaller than or equal to its children. Stored in an array (index from 0), the children of index i are 2i+1 and 2i+2, and its parent is ⌊(i−1)/2⌋.

**Build (bottom-up).** There are n = 8 elements, so the last non-leaf node is at index ⌊8/2⌋ − 1 = 3. Sift down from index 3 back to index 0.

```
Start:            [45, 20, 60, 15, 35, 10, 50, 25]
i=3 (15): child 25. 15 < 25, no swap.
i=2 (60): children 10, 50. Swap 60 with 10.   [45, 20, 10, 15, 35, 60, 50, 25]
i=1 (20): children 15, 35. Swap 20 with 15.   [45, 15, 10, 20, 35, 60, 50, 25]
          (20 now at index 3: child 25, stop)
i=0 (45): children 15, 10. Swap 45 with 10.   [10, 15, 45, 20, 35, 60, 50, 25]
          (45 now at index 2: children 60, 50, stop)
```

```
            10
          /    \
        15      45
       /  \    /  \
      20  35  60  50
     /
    25
```

**Insert 12.** Put it at the end (index 8) and sift up.

```
[10, 15, 45, 20, 35, 60, 50, 25, 12]
12 < parent 20 (index 3): swap   [10, 15, 45, 12, 35, 60, 50, 25, 20]
12 < parent 15 (index 1): swap   [10, 12, 45, 15, 35, 60, 50, 25, 20]
12 > parent 10: stop.
```

**Delete-min 1** (removes 10). Move the last element (20) to the root, then sift down.

```
[20, 12, 45, 15, 35, 60, 50, 25]
20 vs children 12, 45: swap with 12   [12, 20, 45, 15, 35, 60, 50, 25]
20 vs children 15, 35: swap with 15   [12, 15, 45, 20, 35, 60, 50, 25]
20 vs child 25: stop.
```

**Delete-min 2** (removes 12). Move the last element (25) to the root.

```
[25, 15, 45, 20, 35, 60, 50]
25 vs 15, 45: swap with 15   [15, 25, 45, 20, 35, 60, 50]
25 vs 20, 35: swap with 20   [15, 20, 45, 25, 35, 60, 50]
```

**Final heap:** [15, 20, 45, 25, 35, 60, 50].

**Cost:** building bottom-up is O(n); insert and delete-min are each O(log n).

**Marking points:** definition and index formulas (1); start at the last non-leaf node (1); every swap of the build shown (3); insert with sift-up (2); two delete-mins with sift-down (2); complexity (1).

Note: [Heap and heap sort](../notes/04-heap-heapsort.md)
</details>

---

## Q2. A bank stores customer IDs in a hash table of size 11 with h(k) = k mod 11. Insert the keys 27, 49, 18, 60, 31, 42, 74, 16 using (a) linear probing, (b) quadratic probing and (c) separate chaining. Show the final tables, and find the load factor. Which method suffers from primary clustering?

<details><summary>Answer</summary>

**Home slots:**

| Key | 27 | 49 | 18 | 60 | 31 | 42 | 74 | 16 |
|---|---|---|---|---|---|---|---|---|
| k mod 11 | 5 | 5 | 7 | 5 | 9 | 9 | 8 | 5 |

**(a) Linear probing:** h(k, i) = (h(k) + i) mod 11.

```
27 → 5                         slot 5
49 → 5 full → 6                slot 6
18 → 7                         slot 7
60 → 5, 6, 7 full → 8          slot 8
31 → 9                         slot 9
42 → 9 full → 10               slot 10
74 → 8, 9, 10 full → 0         slot 0   (wraps around)
16 → 5,6,7,8,9,10,0 full → 1   slot 1   (8 probes)
```

| Slot | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Key | 74 | 16 | – | – | – | 27 | 49 | 18 | 60 | 31 | 42 |

**(b) Quadratic probing:** h(k, i) = (h(k) + i²) mod 11, with offsets 0, 1, 4, 9, ...

```
27 → 5                          slot 5
49 → 5 full → 5+1 = 6           slot 6
18 → 7                          slot 7
60 → 5, 6 full → 5+4 = 9        slot 9
31 → 9 full → 10                slot 10
42 → 9, 10 full → 9+4 = 13 mod 11 = 2   slot 2
74 → 8                          slot 8
16 → 5, 6, 9 full → 5+9 = 14 mod 11 = 3 slot 3
```

| Slot | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Key | – | – | 42 | 16 | – | 27 | 49 | 18 | 74 | 60 | 31 |

**(c) Separate chaining:** each slot holds a linked list.

```
5 → 27 → 49 → 60 → 16
7 → 18
8 → 74
9 → 31 → 42
(other slots empty)
```

**Load factor:** α = n / m = 8 / 11 ≈ **0.73**. With open addressing, α must stay below 1, and performance drops sharply above about 0.7, so the table should be resized (rehashed). Chaining works even when α > 1.

**Primary clustering** happens in **linear probing**: the keys form one long run (slots 5 to 1), so key 16 needed 8 probes. Quadratic probing jumps further and breaks this run (16 needed 4 probes), though it can still cause secondary clustering.

**Marking points:** home slots (1); linear table with probes (3); quadratic table with probes (3); chaining (1); load factor (1); clustering (1).

Note: [Hashing](../notes/01-hashing.md)
</details>

---

## Q3. A complete binary tree is given as an adjacency list: A → B, C; B → D, E; C → F, G; D → H, I; E → J. (a) Store it in an array (index from 1). (b) Give the index of J, the parent of the node at index 9, and the children of the node at index 5. (c) Why is a complete binary tree suited to array storage? (d) For a complete binary tree with 100 nodes, find its height and its number of leaves.

<details><summary>Answer</summary>

**(a)** Store the nodes level by level, left to right (level order):

| Index | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| Node | A | B | C | D | E | F | G | H | I | J |

```
              A(1)
           /        \
        B(2)         C(3)
       /    \       /    \
     D(4)   E(5)  F(6)   G(7)
    /  \    /
  H(8) I(9) J(10)
```

**(b)** With index from 1: the left child is 2i, the right child is 2i+1, and the parent is ⌊i/2⌋.
- J is at index **10**.
- The parent of index 9 (I) is ⌊9/2⌋ = 4, which is **D**.
- The children of index 5 (E) are 10 and 11: **J** is the left child, and index 11 is outside the tree, so E has no right child.

(With index from 0, the children are 2i+1 and 2i+2, and the parent is ⌊(i−1)/2⌋.)

**(c)** A complete tree has no gaps: every level is full except the last, which fills from the left. So the array has no empty cells and no pointers are needed; the parent and child positions come from the formulas. A skewed tree would leave most cells empty. This is why heaps are stored in arrays.

**(d)**
- Height (in edges) = ⌊log₂ 100⌋ = **6**. A height of 6 holds 64 to 127 nodes.
- Leaves = ⌈n/2⌉ = **50**, and internal nodes = ⌊n/2⌋ = 50.

**Tree types, one line each:**
- **Full:** every node has 0 or 2 children.
- **Complete:** all levels are full except the last, which is filled from the left.
- **Perfect:** every level is full (2^(h+1) − 1 nodes).
- **Degenerate:** every node has one child, like a linked list.

**Marking points:** array (2); three index answers with formulas (3); reason for array storage (2); height and leaves (2); tree types (1).

Note: [Binary trees](../notes/02-binary-trees.md)
</details>

---

## Q4. Insert the account numbers 52, 30, 71, 18, 40, 63, 85, 35, 47, 66 into an empty BST. (a) Draw the tree, and give the depth of 47 and the height of the tree. (b) Write the preorder, inorder and postorder traversals. (c) Delete 18, then delete 52, and draw the tree after each deletion.

<details><summary>Answer</summary>

**(a)** Smaller keys go left and larger keys go right.

```
                 52
              /      \
            30        71
           /  \      /  \
         18   40    63   85
             /  \     \
            35  47     66
```

- Depth of 47 = **3** (52 → 30 → 40 → 47, counting the root as depth 0).
- Height of the tree = **3**.

**(b)**
- Preorder (root, L, R): 52, 30, 18, 40, 35, 47, 71, 63, 66, 85
- Inorder (L, root, R): 18, 30, 35, 40, 47, 52, 63, 66, 71, 85 (sorted, which checks the BST)
- Postorder (L, R, root): 18, 35, 47, 40, 30, 66, 63, 85, 71, 52

**(c) Delete 18:** it is a **leaf**, so just remove it.

```
                 52
              /      \
            30        71
              \      /  \
              40    63   85
             /  \     \
            35  47     66
```

**Delete 52:** the root has **two children**. Replace it with its **inorder successor**, the smallest key in the right subtree, which is 63. Then delete 63 from its old place; it has one child (66), so 66 moves up.

```
                 63
              /      \
            30        71
              \      /  \
              40    66   85
             /  \
            35  47
```

The inorder traversal is still sorted: 30, 35, 40, 47, 63, 66, 71, 85.

**The three delete cases:**
- leaf: remove it;
- one child: link the child to the parent;
- two children: copy in the inorder successor (or predecessor), then delete that node.

**Marking points:** tree (2); depth and height (1); three traversals (3); two deletions with the case named (3); the three cases (1).

Note: [Binary trees](../notes/02-binary-trees.md)
</details>

---

## Q5. A binary tree has preorder P Q S T R U V W and inorder S Q T P U R W V. Construct the tree and write its postorder traversal.

<details><summary>Answer</summary>

**Rule:** the first node of the preorder is the root. Find it in the inorder: everything to its left is the left subtree, and everything to its right is the right subtree. Repeat for each part.

| Step | Preorder part | Inorder part | Root | Left (inorder) | Right (inorder) |
|---|---|---|---|---|---|
| 1 | P Q S T R U V W | S Q T **P** U R W V | P | S Q T | U R W V |
| 2 | Q S T | S **Q** T | Q | S | T |
| 3 | R U V W | U **R** W V | R | U | W V |
| 4 | V W | W **V** | V | W | – |

```
             P
           /   \
          Q     R
         / \   / \
        S   T U   V
                 /
                W
```

**Postorder (L, R, root):** S T Q U W V R P.

**Why the inorder is needed:** preorder and postorder together cannot always fix the tree; a node with one child could have it on either side. Inorder separates left from right.

**Marking points:** rule stated (2); steps shown (4); correct tree (3); postorder (1).

Note: [Binary trees](../notes/02-binary-trees.md)
</details>

---

## Q6. (a) Convert the infix expression A * (B + C) − D / E ^ F + G to postfix using a stack, showing the stack at each step. (b) Evaluate the postfix expression 6 3 4 * + 10 2 / −. (c) Explain how a stack checks whether the brackets in {[(a+b)*c] − (d)} are balanced, and why [(a+b]) fails.

<details><summary>Answer</summary>

**(a)** Precedence: ^ is highest (right to left), then * and /, then + and − (left to right).

**Rules:**
- An operand goes straight to the output.
- A `(` is pushed.
- A `)` pops operators to the output until the `(`.
- An operator first pops every operator of higher or equal precedence (for ^, only higher), then is pushed.

| Symbol | Stack | Output |
|---|---|---|
| A | | A |
| * | * | A |
| ( | * ( | A |
| B | * ( | AB |
| + | * ( + | AB |
| C | * ( + | ABC |
| ) | * | ABC+ |
| − | − | ABC+* |
| D | − | ABC+*D |
| / | − / | ABC+*D |
| E | − / | ABC+*DE |
| ^ | − / ^ | ABC+*DE |
| F | − / ^ | ABC+*DEF |
| + | + | ABC+*DEF^/− |
| G | + | ABC+*DEF^/−G |
| end | | **ABC+*DEF^/−G+** |

**(b)** An operand is pushed. An operator pops two values (the first pop is the **right** operand) and pushes the result.

| Token | Action | Stack |
|---|---|---|
| 6, 3, 4 | push | 6 3 4 |
| * | 3 × 4 = 12 | 6 12 |
| + | 6 + 12 = 18 | 18 |
| 10, 2 | push | 18 10 2 |
| / | 10 / 2 = 5 | 18 5 |
| − | 18 − 5 = 13 | **13** |

**(c)** Scan left to right. Push every opening bracket. For every closing bracket, the stack top must be the **matching** opening bracket; pop it. At the end the stack must be empty.
- `{[(a+b)*c] − (d)}`: `)` matches `(`, `]` matches `[`, then `(` and `)` pair up, and `}` matches `{`. The stack ends empty, so it is **balanced**.
- `[(a+b])`: at `]` the top is `(`, which does not match, so it is **not balanced**.

**Marking points:** rules (2); conversion table (4); evaluation (2); bracket check (2).

Note: [Stack and queue](../notes/03-stack-queue.md)
</details>

---

## Q7. (a) For each bank need below, name the best data structure and give the reason: undo of the last entries in a teller screen; a token system at a branch counter; serving priority (senior or VIP) customers first; finding an account by account number; printing accounts sorted by number, or within a range; finding the cheapest route between branches. (b) Show how a queue can be built from two stacks, and trace: enqueue 10, 20, 30; dequeue; enqueue 40; dequeue; dequeue.

<details><summary>Answer</summary>

**(a)**

| Need | Structure | Reason |
|---|---|---|
| Undo the last entries | **Stack** | LIFO: the last action is undone first |
| Token system | **Queue** (circular queue) | FIFO: first come, first served |
| Priority customers first | **Priority queue (heap)** | Removes the highest priority in O(log n) |
| Look up by account number | **Hash table** | Average O(1) search |
| Sorted or range listing | **BST / B+ tree** | Inorder gives sorted order; B+ tree leaves are linked for range scans (database indexes) |
| Route between branches | **Weighted graph** + Dijkstra | Branches are vertices; links with a cost are edges |

**(b)** Use two stacks, S1 (in) and S2 (out).
- **Enqueue(x):** push x on S1.
- **Dequeue:** if S2 is empty, pop everything from S1 and push it on S2 (this reverses the order). Then pop from S2.

| Operation | S1 (top at right) | S2 (top at right) | Output |
|---|---|---|---|
| enqueue 10, 20, 30 | 10 20 30 | | |
| dequeue | | 30 20 ~~10~~ | **10** |
| enqueue 40 | 40 | 30 20 | |
| dequeue | 40 | 30 ~~20~~ | **20** |
| dequeue | 40 | ~~30~~ | **30** |

The output order is 10, 20, 30, which is FIFO. Each element moves from S1 to S2 only once, so each operation costs **O(1) amortized** (a single dequeue can be O(n)).

**Stack vs queue:** a stack is LIFO with one end (top), using push and pop; a queue is FIFO with two ends (front and rear), using enqueue and dequeue.

**Marking points:** six needs with reasons (5); algorithm (2); trace (2); complexity (1).

Notes: [Stack and queue](../notes/03-stack-queue.md), [Heap](../notes/04-heap-heapsort.md), [Hashing](../notes/01-hashing.md)
</details>

---

## Q8. Apply one partition pass of quick sort to [31, 14, 52, 9, 40, 22, 67, 27], using the last element as the pivot (Lomuto method). Show each step. What are the best, average and worst cases, and when does the worst case happen?

<details><summary>Answer</summary>

**Pivot = 27**, and i starts at −1. For j = 0 to 6: if a[j] < pivot, increase i and swap a[i] with a[j]. At the end, swap the pivot with a[i+1].

| j | a[j] | < 27? | i | Array after the step |
|---|---|---|---|---|
| 0 | 31 | no | −1 | [31, 14, 52, 9, 40, 22, 67, 27] |
| 1 | 14 | yes | 0 | swap a[0], a[1] → [14, 31, 52, 9, 40, 22, 67, 27] |
| 2 | 52 | no | 0 | unchanged |
| 3 | 9 | yes | 1 | swap a[1], a[3] → [14, 9, 52, 31, 40, 22, 67, 27] |
| 4 | 40 | no | 1 | unchanged |
| 5 | 22 | yes | 2 | swap a[2], a[5] → [14, 9, 22, 31, 40, 52, 67, 27] |
| 6 | 67 | no | 2 | unchanged |
| end | | | | swap a[3], pivot → [14, 9, 22, **27**, 40, 52, 67, 31] |

27 is now in its **final place** (index 3). The left part [14, 9, 22] is smaller and the right part [40, 52, 67, 31] is larger. Quick sort then sorts both parts recursively.

**Complexity:**
- Best and average: **O(n log n)**, when the pivot splits the array near the middle.
- Worst: **O(n²)**, when the pivot is always the smallest or the largest, for example with a last-element pivot on an **already sorted** array.
- A random or median-of-three pivot avoids this.
- Extra space is O(log n) for the recursion; the sort is in place and not stable.

**Quick vs merge sort:** quick sort is in place and fast in practice, but its worst case is O(n²) and it is not stable. Merge sort is always O(n log n) and stable, but needs O(n) extra memory.

**Marking points:** pivot and rule (2); step table (4); final array with the pivot placed (1); three cases with the worst-case reason (2); comparison (1).

Note: [Quick sort](../notes/05-quick-sort.md)
</details>

---

## Q9. (a) Sort [48, 19, 63, 7, 35, 12, 56] with merge sort, showing the splits and the merges. (b) Sort [33, 11, 27, 8, 19] with insertion sort, showing the array after each pass. (c) A list of 500 records is already 95% sorted. Which of these two sorts would you use, and why?

<details><summary>Answer</summary>

**(a) Merge sort:** split into halves until single elements remain, then merge the sorted halves.

```
Split:
[48, 19, 63, 7, 35, 12, 56]
[48, 19, 63, 7]            [35, 12, 56]
[48, 19]   [63, 7]         [35, 12]   [56]
[48] [19]  [63] [7]        [35] [12]  [56]

Merge:
[19, 48]   [7, 63]         [12, 35]   [56]
[7, 19, 48, 63]            [12, 35, 56]
[7, 12, 19, 35, 48, 56, 63]
```

Time is always **O(n log n)**: there are log n levels and each level merges n elements. It needs **O(n)** extra memory for the merge and is **stable**.

**(b) Insertion sort:** take the next element and insert it into the sorted part on its left.

```
Start:  [33, 11, 27, 8, 19]
Pass 1: insert 11 → [11, 33, 27, 8, 19]
Pass 2: insert 27 → [11, 27, 33, 8, 19]
Pass 3: insert 8  → [8, 11, 27, 33, 19]
Pass 4: insert 19 → [8, 11, 19, 27, 33]
```

Best case O(n) (already sorted), worst case O(n²) (reverse sorted). It is stable and in place.

**(c)** Use **insertion sort**. On nearly sorted data most elements move only a short distance, so it runs close to O(n). Merge sort always does the full O(n log n) work and needs extra memory.

**Marking points:** merge splits (2); merges (3); insertion passes (3); choice with reason (2).

Note: [Merge sort](../notes/11-merge-sort.md); insertion sort animation: [bubble, selection, insertion](../interactive/bubble-selection-insertion.html)
</details>

---

## Q10. Use binary search on [4, 11, 17, 23, 30, 38, 45, 52, 61, 70, 84] to find (a) 61 and (b) 20. Show low, high and mid at each step. (c) What is the maximum number of comparisons needed to search 1,000,000 sorted records? (d) What is the precondition of binary search?

<details><summary>Answer</summary>

mid = ⌊(low + high) / 2⌋, with index from 0.

**(a) Search 61:**

| Step | low | high | mid | a[mid] | Action |
|---|---|---|---|---|---|
| 1 | 0 | 10 | 5 | 38 | 61 > 38, so low = 6 |
| 2 | 6 | 10 | 8 | 61 | **found at index 8** |

**(b) Search 20:**

| Step | low | high | mid | a[mid] | Action |
|---|---|---|---|---|---|
| 1 | 0 | 10 | 5 | 38 | 20 < 38, so high = 4 |
| 2 | 0 | 4 | 2 | 17 | 20 > 17, so low = 3 |
| 3 | 3 | 4 | 3 | 23 | 20 < 23, so high = 2 |
| 4 | 3 | 2 | – | – | low > high: **not found** |

**(c)** Maximum comparisons = ⌊log₂ n⌋ + 1 = ⌊log₂ 1,000,000⌋ + 1 = 19 + 1 = **20**, because 2²⁰ ≈ 1,048,576. A linear search could need 1,000,000.

**(d)** The data must be **sorted**, and it needs random access (an array, not a linked list). Time is O(log n), from the recurrence T(n) = T(n/2) + 1.

**Marking points:** table for 61 (3); table for 20 with the stop condition (3); maximum comparisons (2); precondition and complexity (2).

Note: [Binary search](../notes/10-binary-search.md)
</details>

---

## Q11. A bank's branch network has the links A–B, A–C, B–D, B–E, C–F, E–F, E–G, F–G. Starting from A, and visiting neighbours in alphabetical order, find the BFS and DFS orders. Show the queue for BFS. Give one use of each.

<details><summary>Answer</summary>

**Adjacency list:** A: B, C · B: A, D, E · C: A, F · D: B · E: B, F, G · F: C, E, G · G: E, F

**BFS** (uses a queue; visits level by level):

| Dequeue | New nodes added | Queue after |
|---|---|---|
| – | A | A |
| A | B, C | B C |
| B | D, E | C D E |
| C | F | D E F |
| D | – | E F |
| E | G | F G |
| F | – | G |
| G | – | empty |

**BFS order: A B C D E F G**

**DFS** (uses a stack or recursion; goes deep first): A → B → D (dead end, back to B) → E → F → C (dead end, back to F) → G.

**DFS order: A B D E F C G**

**Uses:**
- BFS: the shortest path in hops in an unweighted network, such as the fewest hops between branches.
- DFS: cycle detection, topological sort, and finding connected components.

Both take **O(V + E)** with an adjacency list.

**Marking points:** adjacency list (1); BFS with the queue (4); DFS (3); uses and complexity (2).

Note: [BFS and DFS](../notes/12-bfs-dfs.md)
</details>

---

## Q12. Bangladesh Bank wants to link six offices with the lowest total cable cost. The possible links (cost in lakh taka) are A–B 4, A–C 3, B–C 5, B–D 2, C–D 7, C–E 8, D–E 6, D–F 9, E–F 1. Find the minimum spanning tree with Kruskal's and with Prim's algorithm (starting from A). Give the total cost.

<details><summary>Answer</summary>

**Kruskal:** sort the edges by cost and take each edge unless it makes a cycle.

| Edge | Cost | Action |
|---|---|---|
| E–F | 1 | take |
| B–D | 2 | take |
| A–C | 3 | take |
| A–B | 4 | take |
| B–C | 5 | **skip**: A, B and C are already connected (cycle) |
| D–E | 6 | take; 5 edges = V − 1, so stop |
| C–D, C–E, D–F | 7, 8, 9 | not needed |

**Prim** (from A): always add the cheapest edge from the tree to a new vertex.

| Tree so far | Cheapest edge out | Added |
|---|---|---|
| A | A–C 3 | C |
| A, C | A–B 4 | B |
| A, B, C | B–D 2 | D |
| A, B, C, D | D–E 6 | E |
| A, B, C, D, E | E–F 1 | F |

```
    A ---3--- C
    |
    4
    |
    B ---2--- D ---6--- E ---1--- F
```

**MST edges:** A–C, A–B, B–D, D–E, E–F. **Total cost = 3 + 4 + 2 + 6 + 1 = 16 lakh taka.** Both algorithms give the same tree.

**Kruskal vs Prim:**
- Kruskal is edge-based, uses union-find, runs in O(E log E), and suits sparse graphs.
- Prim is vertex-based, uses a priority queue, runs in O(E log V), and suits dense graphs.
- Both are greedy.

**Marking points:** Kruskal table with the cycle skip (4); Prim steps (3); tree and total (2); comparison (1).

Note: [MST: Kruskal and Prim](../notes/13-mst-kruskal-prim.md)
</details>

---

## Q13. Find the shortest distance from S to every node with Dijkstra's algorithm. The links are undirected: S–A 7, S–B 2, B–A 3, A–C 4, B–C 8, B–D 5, C–E 1, D–E 6, D–C 2. Show the table and the path to E. Why is Bellman-Ford used instead when some edges are negative?

<details><summary>Answer</summary>

Each round picks the unvisited node with the smallest distance, then relaxes its edges: if dist[u] + w < dist[v], update dist[v].

| Picked | S | A | B | C | D | E |
|---|---|---|---|---|---|---|
| start | 0 | ∞ | ∞ | ∞ | ∞ | ∞ |
| S | **0** | 7 | 2 | ∞ | ∞ | ∞ |
| B | | 5 (via B) | **2** | 10 | 7 | ∞ |
| A | | **5** | | 9 (via A) | 7 | ∞ |
| D | | | | 9 | **7** | 13 |
| C | | | | **9** | | 10 (via C) |
| E | | | | | | **10** |

**Final distances:** A 5, B 2, C 9, D 7, E 10.

**Path to E:** S → B → A → C → E = 2 + 3 + 4 + 1 = **10**. (C can also be reached through S → B → D → C = 9; the tie does not change any distance.)

**Complexity:** O((V + E) log V) with a min-heap; O(V²) with an array.

**Why Bellman-Ford for negative edges:**
- Dijkstra fixes a node for good once it is picked. A negative edge found later could make that distance smaller, so Dijkstra can give wrong answers.
- Bellman-Ford relaxes **every edge V − 1 times**, so negative edges are handled. It costs O(VE).
- One extra round that still improves a distance shows a **negative cycle**, which means no shortest path exists.

**Marking points:** relax rule (1); full table (5); path and distances (2); Bellman-Ford reason (2).

Notes: [Dijkstra](../notes/14-dijkstra.md), [Bellman-Ford](../notes/08-bellman-ford.md)
</details>

---

## Q14. A message uses six symbols with frequencies P 32, Q 20, R 18, S 14, T 10, U 6 (per 100 symbols). Build the Huffman tree, give each code, and find the average bits per symbol. How many bits are saved on a 5,000-symbol message compared with a fixed-length code?

<details><summary>Answer</summary>

**Build:** repeatedly join the two smallest weights. Put the smaller one on the left (0) and the larger on the right (1).

```
6 (U) + 10 (T)   → 16
14 (S) + 16      → 30
18 (R) + 20 (Q)  → 38
30 + 32 (P)      → 62
38 + 62          → 100 (root)
```

```
                 100
              0/     \1
             38       62
           0/  \1   0/  \1
          R18  Q20  30   P32
                  0/  \1
                 S14   16
                     0/  \1
                    U6   T10
```

| Symbol | Freq | Code | Bits | Freq × bits |
|---|---|---|---|---|
| P | 32 | 11 | 2 | 64 |
| Q | 20 | 01 | 2 | 40 |
| R | 18 | 00 | 2 | 36 |
| S | 14 | 100 | 3 | 42 |
| T | 10 | 1011 | 4 | 40 |
| U | 6 | 1010 | 4 | 24 |
| | 100 | | | **246** |

**Average = 246 / 100 = 2.46 bits per symbol.**

**Fixed-length:** 6 symbols need ⌈log₂ 6⌉ = 3 bits each.
- Fixed: 5,000 × 3 = 15,000 bits.
- Huffman: 5,000 × 2.46 = 12,300 bits.
- **Saved: 2,700 bits (18%).**

Huffman is **greedy** and **lossless**, and produces **prefix codes**: no code is the start of another, so decoding is unambiguous. The exact 0/1 labels can differ with the tie rule, but the code lengths and the average stay the same.

**Marking points:** merge steps (3); tree (2); codes table (2); average (1); saving (2).

Note: [Huffman coding](../notes/07-huffman-coding.md)
</details>

---

## Q15. (a) A cash van can carry 20 kg. The items (weight, value in thousand taka) are I1 (5, 50), I2 (10, 60), I3 (4, 48), I4 (8, 56), I5 (6, 30). Find the maximum value if items can be split (fractional knapsack). Would the same greedy method work if items cannot be split? (b) Six jobs have (deadline, profit): J1 (3, 60), J2 (1, 25), J3 (2, 45), J4 (1, 30), J5 (3, 50), J6 (2, 15). Each job takes one slot. Find the schedule with the maximum profit.

<details><summary>Answer</summary>

**(a) Fractional knapsack:** sort the items by value per kg and take the best first.

| Item | w | v | v/w |
|---|---|---|---|
| I3 | 4 | 48 | 12 |
| I1 | 5 | 50 | 10 |
| I4 | 8 | 56 | 7 |
| I2 | 10 | 60 | 6 |
| I5 | 6 | 30 | 5 |

```
Take I3: 4 kg, value 48     used 4,  left 16
Take I1: 5 kg, value 50     used 9,  left 11
Take I4: 8 kg, value 56     used 17, left 3
Take 3/10 of I2: 3 × 6 = 18 used 20, left 0
Total = 48 + 50 + 56 + 18 = 172 thousand taka
```

**0/1 knapsack (no splitting):** greedy by ratio takes I3, I1 and I4 (17 kg, value 154), and then nothing else fits. The true best is **I1 + I2 + I3 = 19 kg, value 158**. So **greedy fails for 0/1 knapsack**; it needs **dynamic programming**, O(n × W).

**(b) Job sequencing:** sort by profit and put each job in the **latest free slot** on or before its deadline.

| Job (d, p) | Slots 1, 2, 3 | Action |
|---|---|---|
| J1 (3, 60) | –, –, J1 | slot 3 |
| J5 (3, 50) | –, J5, J1 | slot 3 full, so slot 2 |
| J3 (2, 45) | J3, J5, J1 | slot 2 full, so slot 1 |
| J4 (1, 30) | | slot 1 full: **reject** |
| J2 (1, 25) | | reject |
| J6 (2, 15) | | reject |

**Schedule: J3 → J5 → J1. Profit = 45 + 50 + 60 = 155.**

**Marking points:** ratio table (2); fractional fill (2); the 0/1 counter-example and DP (2); job table (3); profit (1).

Note: [Greedy: job sequencing and knapsack](../notes/15-greedy-job-sequencing-knapsack.md)
</details>

---

## Q16. Find the time complexity of each code fragment. Then (g) compare an O(n) and an O(n²) algorithm for 1,000,000 records on a machine doing 10⁹ steps per second, and (h) define Big-O, Big-Ω and Big-Θ.

```c
/* (a) */ for (i = 0; i < n; i++) for (j = 0; j < n; j++) sum++;
/* (b) */ for (i = 1; i < n; i = i * 2) sum++;
/* (c) */ for (i = 0; i < n; i++) for (j = 0; j < i; j++) sum++;
/* (d) */ for (i = 0; i < n; i++) for (j = 1; j < n; j = j * 2) sum++;
/* (e) */ for (i = 0; i < n; i++) sum++;  for (j = 0; j < m; j++) sum++;
/* (f) */ int f(int n) { if (n <= 1) return 1; return f(n - 1) + n; }
```

<details><summary>Answer</summary>

| Code | Reason | Complexity |
|---|---|---|
| (a) | n × n | **O(n²)** |
| (b) | i doubles: 1, 2, 4, ..., so about log₂ n steps | **O(log n)** |
| (c) | 0 + 1 + ... + (n−1) = n(n−1)/2 | **O(n²)** |
| (d) | n outer × log n inner | **O(n log n)** |
| (e) | two separate loops add | **O(n + m)** |
| (f) | T(n) = T(n−1) + c, so n calls | **O(n)** time, O(n) stack space |

(If (f) did n work in each call, T(n) = T(n−1) + n = n(n+1)/2 = O(n²).)

**(g)** n = 10⁶:
- O(n): 10⁶ steps ÷ 10⁹ steps per second = **1 millisecond**.
- O(n²): 10¹² steps ÷ 10⁹ = 1,000 seconds ≈ **16.7 minutes**.

The growth rate matters more than the machine speed.

**(h)**
- **Big-O:** the upper bound. f(n) = O(g(n)) if f(n) ≤ c·g(n) for all n ≥ n₀. It is used for the worst case.
- **Big-Ω:** the lower bound, f(n) ≥ c·g(n). It is used for the best case.
- **Big-Θ:** the tight bound; both hold. For example, merge sort is Θ(n log n).

Growth order: 1 < log n < n < n log n < n² < 2ⁿ < n!

**Marking points:** six fragments (6); comparison (2); definitions (2).

Note: [Complexity and P vs NP](../notes/16-complexity-p-np.md)
</details>

---

## Q17. Write C functions for a singly linked list of account balances: (a) insert a new node after the node holding a given value; (b) reverse the list in place. Trace (b) on 10 → 20 → 30. (c) Give three differences between an array and a linked list.

<details><summary>Answer</summary>

```c
#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node *next;
};

/* (a) insert newVal after the first node holding key */
void insertAfter(struct Node *head, int key, int newVal) {
    struct Node *p = head;
    while (p != NULL && p->data != key)
        p = p->next;
    if (p == NULL) {
        printf("%d not found\n", key);
        return;
    }
    struct Node *n = (struct Node *) malloc(sizeof(struct Node));
    n->data = newVal;
    n->next = p->next;   /* link the new node to the rest first */
    p->next = n;         /* then link p to the new node */
}

/* (b) reverse the list and return the new head */
struct Node *reverse(struct Node *head) {
    struct Node *prev = NULL, *cur = head, *next;
    while (cur != NULL) {
        next = cur->next;   /* save the rest */
        cur->next = prev;   /* turn the arrow back */
        prev = cur;         /* move prev forward */
        cur = next;         /* move cur forward */
    }
    return prev;
}
```

**Order matters in (a):** if you write `p->next = n` first, the rest of the list is lost.

**Trace of reverse on 10 → 20 → 30:**

| Step | prev | cur | List links |
|---|---|---|---|
| start | NULL | 10 | 10→20→30 |
| 1 | 10 | 20 | 10→NULL |
| 2 | 20 | 30 | 20→10→NULL |
| 3 | 30 | NULL | 30→20→10→NULL |

It returns prev = 30, so the new list is **30 → 20 → 10**. Time O(n), extra space O(1).

**(c)**

| Array | Linked list |
|---|---|
| Fixed size, contiguous memory | Grows and shrinks at run time; nodes are scattered |
| Random access a[i] in O(1) | Access by walking from the head, O(n) |
| Insert or delete in the middle shifts elements, O(n) | Insert or delete after a known node is O(1) |
| No pointer overhead; cache-friendly | Extra memory for a pointer in each node |

**Marking points:** struct (1); insertAfter with the correct link order (3); reverse (3); trace (1); differences (2).

Note: [Linked list](../notes/09-linked-list.md)
</details>

---

## Q18. (a) Insert 50, 30, 20, 40, 45, 70, 80 into an empty AVL tree. Name each rotation and draw the final tree. (b) Insert 15, 25, 5, 35, 45, 20, 30, 10 into an empty B-tree of order 3 (at most 2 keys per node). Show each split. Why do databases use B and B+ trees?

<details><summary>Answer</summary>

**(a) AVL:** balance factor = height(left) − height(right), and it must stay in −1..+1.

```
Insert 50, 30, 20: 50 has BF +2, inserted left-left → LL (right rotation) at 50
      30
     /  \
   20    50

Insert 40, 45: 50 has BF +2, 45 went left-right → LR at 50 (left at 40, then right at 50)
      30
     /  \
   20    45
        /  \
      40    50

Insert 70: 30 has BF −2, 70 went right-right → RR (left rotation) at 30
        45
       /  \
     30    50
    /  \     \
  20   40     70

Insert 80: 50 has BF −2, right-right → RR at 50
        45
       /  \
     30    70
    /  \   / \
  20  40  50  80
```

**Rotations:** LL at 50, LR at 50, RR at 30, RR at 50. The final tree is perfect, with height 2; a plain BST would have height 4. Search stays O(log n).

**(b) B-tree of order 3:** a node holds at most 2 keys. When it gets a 3rd key, it **splits**, and the middle key moves up.

```
15, 25        → [15 25]
5             → [5 15 25] overflow, 15 goes up:
                      [15]
                     /    \
                   [5]    [25]
35            → [25 35]
45            → [25 35 45] overflow, 35 goes up to the root:
                     [15 35]
                    /   |   \
                  [5] [25]  [45]
20            → [20 25]
30            → [20 25 30] overflow, 25 goes up → root [15 25 35] overflow, 25 goes up (new root):
                        [25]
                      /      \
                   [15]      [35]
                  /    \    /    \
                [5]   [20] [30]  [45]
10            → [5 10]
                        [25]
                      /      \
                   [15]      [35]
                  /    \    /    \
              [5 10]  [20] [30]  [45]
```

**Why databases use B and B+ trees:**
- Each node is one disk block holding many keys, so the tree is very short. Finding a record takes only 3 or 4 disk reads, even for millions of rows.
- In a **B+ tree**, all records sit in the leaves and the leaves are linked, so range queries are fast (for example, "all transactions from 1 to 31 January"). This is why DBMS indexes use B+ trees.

**Marking points:** AVL steps with rotations named (5); B-tree splits (4); database reason (1).

Note: [AVL and B-tree](../notes/17-avl-b-tree.md); animation: [B-tree and B+ tree](../interactive/b-tree-bplus-tree.html)
</details>
