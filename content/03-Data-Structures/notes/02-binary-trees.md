# Binary Trees: Array Form, Traversals, BST and Rebuilding (written-exam focus)

Written exams ask trees as **procedures you show step by step**: store a complete binary tree in an array (Assistant Programmer 2023), write the three traversals, insert into and delete from a BST, and rebuild a tree from two traversals. This note works one example of each, then gives practice problems.

---

## 1. Terms you must use correctly

| Term | Meaning |
|---|---|
| Root | The top node; it has no parent |
| Parent, child, sibling | A node directly above / below / beside under the same parent |
| Leaf | A node with no children |
| Internal node | A node with at least one child |
| Depth of a node | Edges from the root to it (root depth = 0) |
| Height of a tree | Edges on the longest root-to-leaf path |
| Level | Depth + 1 in some books; say which you use |
| Subtree | A node with all its descendants |
| Degree | Number of children of a node |

**Kinds of binary tree:**

| Kind | Rule |
|---|---|
| Full (strict) | Every node has 0 or 2 children |
| Perfect | All internal nodes have 2 children and all leaves are on the same level |
| Complete | Every level is full except possibly the last, and the last level is filled **from the left** |
| Skewed | Every node has only one child (it looks like a linked list) |
| Balanced | Left and right subtree heights differ by at most 1 at every node (AVL) |

### 1.1 Each kind with an example tree

The rules overlap, so one tree can be several kinds at once. Test each example against every rule.

**Example 1: perfect**

```
            1
          /   \
         2     3
        / \   / \
       4   5 6   7
```

- Every internal node (1, 2, 3) has exactly 2 children.
- Every leaf (4, 5, 6, 7) is on the same level.
- So it is **perfect**. A perfect tree is automatically full, complete and balanced too.
- A perfect tree of height h has exactly 2ʰ⁺¹ − 1 nodes: here h = 2, so 7 nodes. It is a perfect "triangle"; no node can be added without starting a new level.

**Example 2: complete, but not perfect**

```
            1
          /   \
         2     3
        / \   /
       4   5 6
```

- Levels 0 and 1 are full. The last level has 4, 5, 6 filled **from the left with no gap**; only the rightmost place (right child of 3) is empty.
- So it is **complete**.
- Not perfect: the last level is not full (3 of 4 places).
- Not full: node 3 has only one child.

**Example 3: not complete (a gap on the last level)**

```
            1
          /   \
         2     3
        / \     \
       4   5     7
```

- On the last level, the left child of 3 is missing, but its right child 7 exists. Reading left to right, there is a **gap before 7**.
- So it is **not complete**. (Complete allows empty places only at the **right end** of the last level.)
- Not full either: node 3 has one child.

**Example 4: full, but not complete**

```
            1
          /   \
         2     3
              / \
             6   7
```

- Every node has 0 children (2, 6, 7) or 2 children (1, 3). So it is **full**.
- Not complete: on the last level, the places under 2 are empty while 6 and 7 exist to their right. The gap is on the left.
- Not perfect: leaves are on different levels (2 on level 1; 6 and 7 on level 2).

**Example 5: complete, but not full**

```
          1
        /   \
       2     3
      /
     4
```

- Last level: 4 is at the leftmost place, nothing after it: **complete**.
- Node 2 has exactly one child: **not full**.

**Example 6: skewed (degenerate)**

```
   Right-skewed        Left-skewed
   1                         1
    \                       /
     2                     2
      \                   /
       3                 3
```

- Every node has only one child. It behaves like a linked list: height = n − 1, so searching takes O(n).
- Not full, not complete, not balanced (for 3 or more nodes).

**Example 7: balanced, but not complete**

```
            1
          /   \
         2     3
          \   /
           5 6
```

- At every node, the left and right subtree heights differ by at most 1, so it is **balanced**.
- Not complete: 2 has no left child, but 5 (its right child) exists. That is a gap.

### 1.2 Summary of the examples

| Example | Full | Perfect | Complete | Balanced |
|---|---|---|---|---|
| 1 | Yes | **Yes** | Yes | Yes |
| 2 | No | No | **Yes** | Yes |
| 3 | No | No | No | Yes |
| 4 | **Yes** | No | No | Yes |
| 5 | No | No | **Yes** | Yes |
| 6 (skewed, 3 nodes) | No | No | No | No |
| 7 | No | No | No | **Yes** |

### 1.3 Perfect vs complete: the exact difference

| Point | Perfect | Complete |
|---|---|---|
| Upper levels | All full | All full |
| Last level | **Completely full** | Filled **from the left**; may be partly empty on the right |
| Leaves | All on the same level | On the last level or the one above it |
| Number of nodes, height h | Exactly 2ʰ⁺¹ − 1 (1, 3, 7, 15...) | Any number from 2ʰ to 2ʰ⁺¹ − 1 |
| Relation | Every perfect tree is complete | A complete tree is perfect only when its last level is full |

**One-line answer for the exam:** "A perfect binary tree has every level completely full; a complete binary tree has every level full except possibly the last, which is filled from left to right. So every perfect tree is complete, but not every complete tree is perfect."

**Quick test for complete:** write the nodes in level order into an array (section 2). If there is **no empty slot between** filled slots, the tree is complete. Example 2 → [1, 2, 3, 4, 5, 6]: no gap, complete. Example 3 → [1, 2, 3, 4, 5, —, 7]: a gap before 7, not complete.

**Formulas:**
- Maximum nodes on level L (root = level 0): 2ᴸ.
- Maximum nodes in a tree of height h: 2ʰ⁺¹ − 1.
- Minimum height with n nodes: ⌈log₂(n + 1)⌉ − 1.
- In a full binary tree: leaves = internal nodes + 1.

---

## 2. Storing a complete binary tree in an array

### What happens

A complete binary tree has no gaps when read **level by level, left to right**. So you can store it in an array in that order with **no pointers at all**, and find parents and children by arithmetic.

**0-based index (C, Java):**
- Left child of i = **2i + 1**
- Right child of i = **2i + 2**
- Parent of i = **⌊(i − 1) / 2⌋**

**1-based index (many textbooks):**
- Left child = **2i**, right child = **2i + 1**, parent = **⌊i / 2⌋**

Always say which one you use.

### Worked example

```
               10
            /      \
          20        30
         /  \      /  \
       40    50  60    70
      /  \
    80    90
```

Level order: 10, 20, 30, 40, 50, 60, 70, 80, 90.

| Index (0-based) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| Value | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | 90 |

Checks:
- Children of 20 (index 1): 2×1+1 = 3 → **40**, 2×1+2 = 4 → **50**.
- Parent of 80 (index 7): ⌊(7 − 1)/2⌋ = 3 → **40**.
- Children of 50 (index 4): indices 9 and 10 are beyond the last index (8), so 50 is a leaf.
- In general, nodes at indices ⌊n/2⌋ to n − 1 are leaves (here 4 to 8).

### A tree that is not complete

```
        A
       / \
      B   C
           \
            D
```

D is the right child of C (index 2), so it must go at index 2×2+2 = 6:

| Index | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Value | A | B | C | — | — | — | D |

Three slots are wasted. A skewed tree of height h wastes almost all of 2ʰ⁺¹ − 1 slots. That is why arrays are used for **complete** trees, such as **heaps**, and linked nodes for general trees.

### Key points

- Array form = level order. No pointers, fast index arithmetic, cache-friendly.
- Suits complete trees (heaps). Wastes memory for sparse or skewed trees.
- Linked form (each node has data, left pointer, right pointer) suits any shape.

---

## 3. Traversals

### What happens

A traversal visits every node once. The name says **when the root is visited** relative to its subtrees:

| Traversal | Order | Use |
|---|---|---|
| **Preorder** | Root, Left, Right | Copying a tree, prefix expressions |
| **Inorder** | Left, Root, Right | Gives a BST's keys **in sorted order** |
| **Postorder** | Left, Right, Root | Deleting a tree, postfix expressions |
| **Level order** | Level by level, left to right (uses a queue) | Shortest path in levels, array form |

### Worked example

```
              50
           /      \
         30        70
        /  \      /  \
      20    40  60    80
           /
         35
```

- Preorder: **50 30 20 40 35 70 60 80**
- Inorder: **20 30 35 40 50 60 70 80** (sorted, because it is a BST)
- Postorder: **20 35 40 30 60 80 70 50**
- Level order: **50 30 70 20 40 60 80 35**

**Trick for checking:** preorder always starts with the root; postorder always ends with it.

**Recursive inorder in C:**

```c
void inorder(struct Node *root) {
    if (root == NULL) return;
    inorder(root->left);
    printf("%d ", root->data);
    inorder(root->right);
}
```

Move the `printf` line before both calls for preorder, after both for postorder.

---

## 4. Binary search tree (BST)

### What happens

A BST keeps every key in the **left** subtree **smaller** than the node, and every key in the **right** subtree **larger**. Searching compares with the node and goes left or right, discarding half the tree at each step when the tree is balanced.

### Insertion

Insert 50, 30, 70, 20, 40, 60, 80, 35 in that order. Each key starts at the root and moves left (smaller) or right (larger) until it finds an empty place:

- 50 → root
- 30 < 50 → left of 50
- 70 > 50 → right of 50
- 20 < 50, < 30 → left of 30
- 40 < 50, > 30 → right of 30
- 60 > 50, < 70 → left of 70
- 80 > 50, > 70 → right of 70
- 35 < 50, > 30, < 40 → left of 40

This gives exactly the tree in section 3.

### Deletion: three cases

| Case | What to do | Example on the tree above |
|---|---|---|
| Leaf | Just remove it | Delete 20 |
| One child | Replace the node with its child | Delete 40 (child 35): 35 moves up to be 30's right child |
| Two children | Replace the key with its **inorder successor** (smallest key in the right subtree) or **inorder predecessor** (largest in the left subtree), then delete that node | Delete 30 → successor 35 |

**Deleting 30, step by step:**
1. 30 has two children (20 and 40).
2. Its inorder successor is the smallest key in its right subtree: go right to 40, then left as far as possible → **35**.
3. Copy 35 into 30's place.
4. Delete the old 35 (a leaf).

```
              50
           /      \
         35        70
        /  \      /  \
      20    40  60    80
```

Inorder is still sorted: 20 35 40 50 60 70 80.

### Complexity

| Operation | Balanced BST | Skewed BST |
|---|---|---|
| Search, insert, delete | O(log n) | O(n) |

Inserting already sorted keys (10, 20, 30, 40...) builds a **skewed** tree, which is as slow as a linked list. **AVL** and **red-black** trees rebalance themselves with rotations to keep O(log n).

---

## 5. Rebuilding a tree from two traversals

### What happens

One traversal alone does not fix the shape. **Inorder plus preorder**, or **inorder plus postorder**, fix it uniquely (when keys are distinct). Preorder plus postorder alone do not, except for full binary trees.

**Method (inorder + preorder):**
1. The **first** key in preorder is the root.
2. Find the root in inorder: keys to its left form the left subtree; keys to its right form the right subtree.
3. Take the next keys of preorder for the left subtree (as many as it has), then the right; repeat for each subtree.

For **inorder + postorder**, the root is the **last** key of postorder, and you work from the end.

### Worked example

Preorder: **A B D E C F G**
Inorder: **D B E A F C G**

1. Root = A (first in preorder). In inorder, left of A = {D, B, E}, right of A = {F, C, G}.
2. Left subtree: its keys appear in preorder as B D E → root **B**. In inorder D B E: D is left of B, E is right of B.
3. Right subtree: preorder C F G → root **C**. In inorder F C G: F left, G right.

```
          A
        /   \
       B     C
      / \   / \
     D   E F   G
```

Check: postorder of this tree = D E B F G C A.

---

## 6. How to write tree answers in the exam

1. Draw the tree clearly, one level per line.
2. For an array: write the formula you use (0-based or 1-based), then the index table, then check one parent and one child.
3. For a BST insert or delete: show the tree after each key or after each step, not only the final tree.
4. For a rebuild: write the root and the left/right split at each step.
5. End with one line on complexity or a use.

---

## Practice problems

1. Store this complete binary tree in a 0-based array, then give the parent of the node at index 9 and the children of the node at index 3. Level order: 5, 12, 8, 20, 15, 9, 11, 30, 25, 18.
2. Write the preorder, inorder, postorder and level-order traversals of the BST built by inserting 45, 25, 65, 15, 35, 55, 75, 30.
3. From the BST in problem 2, delete 25 (use the inorder successor), then delete 65. Draw the tree after each.
4. Rebuild the tree: preorder 1 2 4 5 3 6; inorder 4 2 5 1 3 6. Then write its postorder.
5. Rebuild the tree: inorder 4 2 5 1 6 3 7; postorder 4 5 2 6 7 3 1.
6. Insert 10, 20, 30, 40, 50 into an empty BST. What is its height, and what is the search cost for 50? How would an AVL tree help?
7. A complete binary tree has 20 nodes. What is its height? At which array indices (0-based) are the leaves?

<details>
<summary>Answers</summary>

**1.**

| Index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| Value | 5 | 12 | 8 | 20 | 15 | 9 | 11 | 30 | 25 | 18 |

Parent of index 9 (18) = ⌊(9 − 1)/2⌋ = 4 → **15**. Children of index 3 (20) = 7 and 8 → **30 and 25**.

**2.** The tree:
```
            45
          /    \
        25      65
       /  \    /  \
     15   35  55   75
          /
        30
```
- Preorder: 45 25 15 35 30 65 55 75
- Inorder: 15 25 30 35 45 55 65 75
- Postorder: 15 30 35 25 55 75 65 45
- Level order: 45 25 65 15 35 55 75 30

**3.** Delete 25 (two children): successor = smallest in its right subtree = 35 → left to **30**. Put 30 in 25's place and remove the old leaf 30:
```
            45
          /    \
        30      65
       /  \    /  \
     15   35  55   75
```
Delete 65 (two children): successor = **75** (the right subtree has no left child). Put 75 in its place and remove the old 75:
```
            45
          /    \
        30      75
       /  \    /
     15   35  55
```

**4.** Root 1. Inorder left {4, 2, 5}, right {3, 6}. Left preorder 2 4 5 → root 2 with 4 left, 5 right. Right preorder 3 6 → root 3; in inorder 3 6, 6 is right of 3.
```
        1
       / \
      2   3
     / \   \
    4   5   6
```
Postorder: **4 5 2 6 3 1**.

**5.** Root = last of postorder = 1. Inorder left {4, 2, 5}, right {6, 3, 7}. Right part of postorder 6 7 3 → root 3; left part 4 5 2 → root 2.
```
          1
        /   \
       2     3
      / \   / \
     4   5 6   7
```

**6.** Each key goes to the right of the previous one: a right-skewed tree, height **4**. Searching 50 takes **5 comparisons**, O(n). An AVL tree rotates after inserts to keep the heights balanced; for these 5 keys the height becomes 2 (root 20 or 30), and search is O(log n).

**7.** Height = ⌈log₂(21)⌉ − 1 = 5 − 1 = **4**. Leaves are at indices ⌊20/2⌋ = **10 to 19**.

</details>
