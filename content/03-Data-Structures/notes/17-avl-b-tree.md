# Balanced Trees: AVL Tree, B-Tree and B+ Tree (written-exam focus)

> **Lower priority.** Read this after hashing, binary trees, stack/queue, heap and sorting. Exams ask it less often, usually as "insert these keys into an AVL tree and show the rotations" or "B tree vs B+ tree, and why databases use B+ trees".

---

## 1. Why trees need balancing

### What happens

A binary search tree (BST) finds a key in O(h) steps, where h is its height ([binary trees](02-binary-trees.md), section 4). If the tree is bushy, h is about log₂ n: a million keys need only about 20 comparisons.

But the shape depends on the **insert order**. Insert account numbers that arrive already sorted, 10, 20, 30, 40, 50, and each key goes to the right of the previous one:

```
10
  \
   20
     \
      30
        \
         40
           \
            50
```

This is a **skewed** tree, really a linked list. Its height is n − 1, so a search is O(n): a million comparisons for a million accounts.

A **self-balancing tree** fixes its shape after every insert or delete, so the height stays about log n whatever the insert order. Two families matter for exams:
- **AVL tree:** a binary tree that rebalances with **rotations** (sections 2–4).
- **B-tree and B+ tree:** trees with **many keys per node**, built for disks and databases (sections 5–6).

### Key points

- BST cost = O(height). Sorted input makes height n − 1.
- Balanced trees keep height O(log n), so search, insert and delete are O(log n) in the worst case.

---

## 2. AVL tree and the balance factor

### What happens

An **AVL tree** (named after its inventors, Adelson-Velsky and Landis) is a BST with one extra rule at **every** node:

**Balance factor (BF) = height of left subtree − height of right subtree**, and it must be **−1, 0 or +1**.

Here the height of an empty subtree is −1 and a single node has height 0. (Some books count levels instead; the balance factors come out the same.)

- BF = +1: left side one level taller.
- BF = 0: both sides equal.
- BF = −1: right side one level taller.
- BF = +2 or −2: **unbalanced**, fix it with a rotation.

```
          30  (BF = +1)
         /  \
  (0)  20    40  (0)
       /
 (0) 10
```

Node 30: left height 1, right height 0, BF = +1. Every node is within −1..+1, so this is a valid AVL tree.

**After an insert:** insert as in a normal BST, then walk back up from the new node towards the root, recomputing balance factors. Fix the **first (lowest) node** that has BF = ±2. One fix (a single or double rotation) is enough to balance the whole tree after an insert.

### Key points

- AVL = BST + |BF| ≤ 1 at every node.
- Height of an AVL tree with n nodes is at most about 1.44 log₂ n.
- Search, insert and delete: O(log n) worst case.

---

## 3. The four rotations

A rotation changes a few parent–child links so the tree becomes balanced, **while keeping the BST order** (the inorder sequence does not change).

The case is named by the path from the unbalanced node **towards the new key**: the first letter is the side of the child, the second is the side of the grandchild.

### 3.1 LL case → single right rotation

The new key went into the **left** subtree of the **left** child.

```
Before (insert 30, 20, 10)        After right rotation at 30

        30  (BF +2)                      20
       /                                /  \
      20  (BF +1)                     10    30
     /
    10
```

The left child (20) moves up; the old root (30) becomes its right child. If 20 had a right subtree, it would move across to become 30's left subtree.

### 3.2 RR case → single left rotation

The new key went into the **right** subtree of the **right** child. This is the mirror image of LL.

```
Before (insert 10, 20, 30)        After left rotation at 10

    10  (BF −2)                          20
      \                                 /  \
       20  (BF −1)                    10    30
         \
          30
```

The right child (20) moves up; 10 becomes its left child. If 20 had a left subtree, it would become 10's right subtree.

### 3.3 LR case → double rotation (left, then right)

The new key went into the **right** subtree of the **left** child. A single right rotation would not fix this zig-zag, so do two:

```
Before (insert 30, 10, 20)   Step 1: left rotation at 10   Step 2: right rotation at 30

      30  (BF +2)                   30                               20
     /                             /                                /  \
    10  (BF −1)                   20                              10    30
      \                          /
       20                       10
```

Step 1 turns the zig-zag into a straight LL line; step 2 is the LL fix. The **grandchild (20) ends up as the root** of this part.

### 3.4 RL case → double rotation (right, then left)

The new key went into the **left** subtree of the **right** child. The mirror image of LR.

```
Before (insert 10, 30, 20)   Step 1: right rotation at 30   Step 2: left rotation at 10

   10  (BF −2)                   10                                 20
     \                             \                               /  \
      30  (BF +1)                   20                           10    30
     /                                \
    20                                 30
```

### Summary of rotations

| Case | Unbalanced node's BF | Child's BF | Fix |
|---|---|---|---|
| LL | +2 | +1 (or 0) | Right rotation |
| RR | −2 | −1 (or 0) | Left rotation |
| LR | +2 | −1 | Left rotation on the child, then right rotation on the node |
| RL | −2 | +1 | Right rotation on the child, then left rotation on the node |

**Memory aid:** in every case the **middle value** of the three keys involved becomes the new root of that part.

---

## 4. Worked example: insert 10, 20, 30, 40, 50, 25

Write the tree after every insert, with the balance factors of the nodes that matter.

**Insert 10:** single node.
```
10
```

**Insert 20:** goes right of 10. BF(10) = −1, still fine.
```
10
  \
   20
```

**Insert 30:** goes right of 20. BF(20) = −1, BF(10) = **−2** → unbalanced at 10. The path from 10 to the new key goes right, right → **RR** → left rotation at 10.
```
Before              After
10                    20
  \                  /  \
   20              10    30
     \
      30
```

**Insert 40:** 40 > 20 → right; > 30 → right of 30. BF(30) = −1, BF(20) = −1. Fine.
```
      20
     /  \
   10    30
           \
            40
```

**Insert 50:** right of 40. Walking up: BF(40) = −1, BF(30) = **−2** → the lowest unbalanced node is 30. Path 30 → 40 → 50 is right, right → **RR** → left rotation at 30.
```
Before                      After
      20                         20
     /  \                       /  \
   10    30                   10    40
           \                       /  \
            40                   30    50
              \
               50
```
Now BF(40) = 0, BF(20) = −1. Balanced.

**Insert 25:** 25 > 20 → right to 40; 25 < 40 → left to 30; 25 < 30 → left of 30.
```
        20
       /  \
     10    40
          /  \
        30    50
       /
     25
```
Walking up: BF(30) = +1, BF(40) = +1 (left height 1, right height 0), BF(20) = height 0 − height 2 = **−2** → unbalanced at 20.
Path from 20 to 25: right (to 40), then left (to 30) → **RL**.

Step 1: right rotation at 40 (the child):
```
      20
     /  \
   10    30
        /  \
      25    40
              \
               50
```

Step 2: left rotation at 20:
```
           30
         /    \
       20      40
      /  \       \
    10    25      50
```

Final balance factors: BF(30) = 0, BF(20) = 0, BF(40) = −1. All within −1..+1. Inorder is still 10 20 25 30 40 50, so the BST order is kept.

**Rotations used:** RR at 10, RR at 30, RL at 20. Final height 2 (a plain BST with the same insert order would have height 4).

---

## 5. B-tree

To watch every insertion, split and range search step by step, open the animation: [B-tree and B+ tree, step by step](../interactive/b-tree-bplus-tree.html) (open the file in a browser).

### What happens

Databases keep their indexes on disk (or SSD). Reading one disk block is slow compared with a comparison in memory, so the goal is **fewer block reads**, which means a **short and wide** tree. A B-tree stores **many keys in each node**, and one node fits one disk block. With hundreds of keys per node, a tree of height 3 or 4 can index billions of records.

**Rules for a B-tree of order m** (m = the maximum number of children of a node):
1. Every node has at most **m children** and at most **m − 1 keys**.
2. Every node except the root has at least **⌈m/2⌉ children** (so at least ⌈m/2⌉ − 1 keys).
3. The root has at least 2 children, unless it is a leaf.
4. Keys inside a node are **sorted**; a node with k keys has k + 1 children, and the keys separate the children's ranges (like a BST with several keys).
5. **All leaves are on the same level.** The tree grows upward, at the root, which keeps it perfectly balanced.

Example, order 5: at most 4 keys and 5 children per node; non-root nodes have at least 2 keys and 3 children.

**Insertion:**
1. Search down to the correct **leaf** and insert the key in sorted position.
2. If the leaf now has **m keys** (one too many), **split** it: the **middle key moves up** into the parent, and the left and right halves become two nodes.
3. If the parent now overflows, split it the same way. If the root splits, a new root is created and the height grows by one.

### Worked example: order 3, insert 10, 20, 30, 40, 50, 60, 70

Order 3 means at most **2 keys** per node (3 keys is an overflow).

**Insert 10, 20:** one leaf.
```
[10 20]
```

**Insert 30:** [10 20 30] has 3 keys → overflow → split; the middle key 20 moves up into a new root.
```
      [20]
     /    \
  [10]    [30]
```

**Insert 40:** 40 > 20 → right leaf → [30 40].
```
      [20]
     /    \
  [10]    [30 40]
```

**Insert 50:** right leaf becomes [30 40 50] → overflow → 40 moves up into the root.
```
        [20 40]
       /   |   \
   [10]  [30]  [50]
```

**Insert 60:** 60 > 40 → rightmost leaf → [50 60].
```
        [20 40]
       /   |   \
   [10]  [30]  [50 60]
```

**Insert 70:** leaf becomes [50 60 70] → split, 60 moves up → the root becomes [20 40 60] → the root overflows too → split it: 40 moves up into a **new root**.
```
               [40]
             /      \
         [20]        [60]
        /    \      /    \
     [10]   [30]  [50]   [70]
```

All leaves are on the same level, and the height grew only when the root split.

### Key points

- Order m: max m children and m − 1 keys; min ⌈m/2⌉ children (non-root).
- Insert into a leaf; on overflow, split and push the middle key up.
- All leaves at the same depth; height O(log n), with a large base.

---

## 6. B tree vs B+ tree

### What happens

A **B+ tree** is the version databases actually use for indexes. It changes two things:
1. **Records (or pointers to records) are stored only in the leaves.** Internal nodes hold only copies of keys, used as signposts to guide the search.
2. **The leaves are linked together** in sorted order, like a linked list.

Because internal nodes hold no record data, each one fits more keys, so the tree is even shorter. And because the leaves are linked, a **range query** reads along the leaf chain without going back up the tree.

**Bank example:** "list all accounts numbered 1001 to 1500". In a B+ tree, search once for 1001 (3 or 4 block reads), then walk the linked leaves to 1500. In a B-tree, the keys in that range are spread over internal nodes and leaves, so the search has to move up and down the tree.

| Point | B tree | B+ tree |
|---|---|---|
| Where records / data pointers live | In **every** node (internal and leaf) | **Only in leaves** |
| Internal nodes | Keys + data | Keys only (signposts) |
| Duplicate keys | Each key appears once | Internal keys are repeated in the leaves |
| Leaves linked? | No | **Yes**, in sorted order |
| Search for one key | May stop early at an internal node | Always goes down to a leaf (same depth every time) |
| Range query / sorted scan | Slower (tree traversal) | **Fast** (walk the leaf chain) |
| Fan-out (keys per internal node) | Lower | **Higher**, so the tree is shorter |
| Used in | Some file systems | **Database indexes** (MySQL InnoDB, PostgreSQL, Oracle), most file systems |

### Key points

- B+ tree = data only in leaves + linked leaves.
- Databases prefer it for fast range scans, sorted output and predictable search time.

---

## 7. How to write the answer in the exam

**AVL insertion:**
1. Insert each key as in a BST and draw the tree.
2. Write the balance factors of the nodes on the path back to the root.
3. At the first node with BF ±2, name the case (LL, RR, LR, RL) and the rotation.
4. Draw the tree **after** the rotation. Repeat for the next key.
5. End with the final tree and one line: "All balance factors are −1, 0 or +1."

**B-tree insertion:**
1. State the order and the maximum keys per node.
2. Draw the tree after each insert; at each overflow write "split, middle key X moves up".

**B vs B+:** a table with at least 5 rows, and one line on why databases use B+ trees.

---

## Practice problems

1. Insert 1, 2, 3, 4, 5, 6, 7 into an empty AVL tree. Name every rotation and draw the final tree.
2. Insert 40, 20, 60, 10, 30, 25 into an empty AVL tree. Which case occurs, and what is the final tree?
3. Insert 15, 20, 24, 10, 13, 7, 30, 36, 25 into an empty AVL tree. List each rotation (case and node) and draw the final tree.
4. Insert 5, 15, 25, 35, 45 into an empty B-tree of order 3. Draw the tree after each split. Then give three differences between a B tree and a B+ tree.

<details>
<summary>Answers</summary>

**1.**
- Insert 3: BF(1) = −2 → **RR at 1** → 2(1, 3).
- Insert 5: BF(3) = −2 → **RR at 3** → 2(1, 4(3, 5)).
- Insert 6: BF(2) = −2 (path 2 → 4 → 5, right, right) → **RR at 2** → 4(2(1, 3), 5(—, 6)).
- Insert 7: BF(5) = −2 → **RR at 5** → 6(5, 7).

```
          4
        /   \
       2     6
      / \   / \
     1   3 5   7
```
A perfect tree, even though the input was sorted.

**2.** After 40, 20, 60, 10, 30 the tree is 40(20(10, 30), 60), balanced. Insert 25: goes 40 → 20 → 30 → left of 30. BF(30) = +1, BF(20) = −1, BF(40) = +2. Path from 40: left (20), then right (30) → **LR at 40**: left rotation at 20, then right rotation at 40.
```
           30
         /    \
       20      40
      /  \       \
    10    25      60
```

**3.**
- Insert 24: **RR at 15** → 20(15, 24).
- Insert 13 (after 10): 15 has left child 10, 13 goes right of 10 → BF(15) = +2, path left then right → **LR at 15** → 20(13(10, 15), 24).
- Insert 7: goes left of 10 → BF(20) = +2, path left, left → **LL at 20** → 13(10(7, —), 20(15, 24)).
- Insert 36 (after 30): 24 → 30 → 36 → **RR at 24** → 13(10(7), 20(15, 30(24, 36))).
- Insert 25: goes 13 → 20 → 30 → 24 → right of 24. BF(20) = −2, path right (30), then left (24) → **RL at 20**.

```
             13
           /    \
         10      24
        /       /   \
       7      20     30
             /      /  \
           15     25    36
```

**4.** Order 3 = max 2 keys per node.
- Insert 5, 15 → [5 15].
- Insert 25 → [5 15 25] overflow → split, **15 moves up** → root [15], leaves [5] and [25].
- Insert 35 → [25 35].
- Insert 45 → [25 35 45] overflow → split, **35 moves up** → root [15 35], leaves [5], [25], [45].

```
        [15 35]
       /   |   \
    [5]  [25]  [45]
```

Differences: (1) a B+ tree keeps data only in the leaves, a B tree in every node; (2) B+ tree leaves are linked for range scans; (3) a B+ tree search always ends at a leaf, while a B tree search may stop at an internal node. (Also: B+ internal nodes hold more keys, so the tree is shorter.)

</details>
