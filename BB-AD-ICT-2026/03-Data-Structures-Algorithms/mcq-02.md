# Data Structures & Algorithms — MCQ Set 02: Trees, BST traversals, AVL/B+ trees, heaps & Huffman

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** An inorder traversal of a binary search tree visits the keys in:
- a) ascending sorted order
- b) level order
- c) root-first order
- d) descending order

**2.** The keys 50, 30, 70, 20, 40, 60, 80 are inserted in that order into an empty BST. What is the preorder traversal?
- a) 20 30 40 50 60 70 80
- b) 50 30 20 40 70 60 80
- c) 20 40 30 60 80 70 50
- d) 50 30 70 20 40 60 80

**3.** For the same BST as Q2, what is the postorder traversal?
- a) 50 30 20 40 70 60 80
- b) 20 30 40 60 70 80 50
- c) 40 20 30 60 80 70 50
- d) 20 40 30 60 80 70 50

**4.** The keys 15, 10, 20, 8, 12, 25, 6 are inserted in that order into an empty BST. What is its level-order traversal?
- a) 15 10 20 8 12 25 6
- b) 6 8 10 12 15 20 25
- c) 15 10 8 6 12 20 25
- d) 6 8 12 10 25 20 15

**5.** To free every node of a binary tree so that each node is deleted only after both of its children, which traversal should be used?
- a) Preorder
- b) Inorder
- c) Postorder
- d) Level order

**6.** A preorder traversal of an expression tree produces the expression in:
- a) infix notation
- b) prefix (Polish) notation
- c) postfix (Reverse Polish) notation
- d) level-order notation

**7.** A binary tree has preorder `A B D E C F` and inorder `D B E A F C`. What is its postorder?
- a) D E B F C A
- b) D B E F C A
- c) E D B F C A
- d) D E F B C A

**8.** What is the maximum number of nodes in a binary tree that has exactly 4 levels?
- a) 8
- b) 16
- c) 15
- d) 7

**9.** A binary tree has 20 nodes that each have exactly two children. How many leaf nodes does it have?
- a) 19
- b) 20
- c) 21
- d) 40

**10.** Which balance factors are allowed for every node of an AVL tree?
- a) −1, 0, +1
- b) 0, +1 only
- c) −2 to +2
- d) Any value, as long as the root is balanced

**11.** What is the worst-case time to search for a key in an ordinary (unbalanced) BST with n nodes?
- a) O(1)
- b) O(log n)
- c) O(n log n)
- d) O(n)

**12.** The keys 10, 20, 30 are inserted in that order into an empty AVL tree. After rebalancing, which key is at the root?
- a) 10
- b) 20
- c) 30
- d) No rotation is needed, so 10 stays root

**13.** Which statement correctly distinguishes a B+ tree from a B-tree?
- a) A B+ tree is always a binary tree
- b) In a B-tree, the leaf nodes are linked for range scans
- c) A B+ tree keeps all data records in the leaf nodes, and the leaves are linked
- d) A B+ tree cannot have more than two levels

**14.** In a B-tree of order 5, what is the maximum number of keys a node can hold?
- a) 5
- b) 4
- c) 3
- d) 2

**15.** Most relational database systems implement their indexes with a:
- a) AVL tree
- b) Binary heap
- c) Trie
- d) B+ tree

**16.** Which property defines a max-heap?
- a) The left child is always smaller than the right child
- b) All leaves are on the same level
- c) An inorder traversal gives sorted output
- d) Every parent is greater than or equal to its children

**17.** Which data structure gives the most efficient general-purpose implementation of a priority queue?
- a) Stack
- b) Simple FIFO queue
- c) Hash table
- d) Binary heap

**18.** What is the time complexity of building a binary heap from n unsorted elements using bottom-up heapify?
- a) O(n)
- b) O(n log n)
- c) O(log n)
- d) O(n²)

**19.** The keys 10, 20, 15, 30, 40 are inserted one by one (with sift-up) into an empty max-heap stored in an array. What is the final array?
- a) 40 30 20 15 10
- b) 40 30 15 10 20
- c) 40 20 30 10 15
- d) 10 20 15 30 40

**20.** A min-heap is stored as the array `2 5 3 9 6 8`. After one delete-min operation, what is the array?
- a) 3 5 8 9 6
- b) 3 5 6 9 8
- c) 5 3 8 9 6
- d) 3 6 5 9 8

**21.** Which array is NOT a valid min-heap (root at index 0)?
- a) 1 3 2 7 4
- b) 1 2 3 4 5
- c) 1 5 2 6 7
- d) 2 4 3 1 6

**22.** In a max-heap with distinct keys, where is the smallest element found?
- a) At the root
- b) At some leaf
- c) Always at index 1
- d) Always at the last array index

**23.** Huffman coding is an example of which algorithm design technique?
- a) Dynamic programming
- b) Backtracking
- c) Greedy
- d) Divide and conquer

**24.** A message of 8 characters uses only A, B, C, D with frequencies A = 1, B = 1, C = 2, D = 4. How many bits does the Huffman-encoded message need?
- a) 16
- b) 12
- c) 14
- d) 11

**25.** Huffman codes are "prefix codes". This means:
- a) all codewords have the same length
- b) no codeword is a prefix of any other codeword
- c) codewords are sorted alphabetically
- d) every codeword starts with 0

**26.** How many structurally different binary trees can be formed with 3 unlabelled nodes?
- a) 3
- b) 6
- c) 5
- d) 4

**27.** What is the height (number of edges on the longest root-to-leaf path) of a complete binary tree with 100 nodes?
- a) 6
- b) 7
- c) 5
- d) 10

**28.** A trie is best suited for:
- a) sorting integers
- b) finding shortest paths
- c) prefix lookup of strings, such as autocomplete
- d) CPU scheduling

**29.** Which traversal of a BST lists the keys in descending order?
- a) Preorder
- b) Postorder
- c) Level order
- d) Reverse inorder (right, root, left)

**30.** When a BST node with two children is deleted and replaced by its inorder successor, the successor is:
- a) the maximum key of the left subtree
- b) the minimum key of the right subtree
- c) the root of the tree
- d) the deleted node's parent

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | a | Left < root < right, so L-Root-R gives sorted order. |
| 2 | b | Tree: 50 → (30 → 20, 40), (70 → 60, 80). Root-L-R: 50 30 20 40 70 60 80. Option d is level order. |
| 3 | d | L-R-Root: 20 40 30, 60 80 70, then 50. |
| 4 | a | Tree: 15 → (10 → 8 → 6, 12), (20 → 25). Levels: 15 / 10 20 / 8 12 25 / 6. Option b is inorder, c is preorder, d is postorder. |
| 5 | c | Postorder processes both children before the parent. |
| 6 | b | Root (operator) first → prefix. Inorder → infix, postorder → postfix. |
| 7 | a | Root A; left inorder D B E with preorder B D E → B(D, E); right inorder F C, preorder C F → C(F, –). Postorder: D E B F C A. |
| 8 | c | 1 + 2 + 4 + 8 = 2⁴ − 1 = 15. |
| 9 | c | n₀ = n₂ + 1 = 21. |
| 10 | a | Height of left and right subtrees may differ by at most 1 at every node. |
| 11 | d | Sorted insertions make a skewed tree (a chain) of height n. |
| 12 | b | 10 → 20 → 30 is a right-right chain; a single left rotation at 10 makes 20 the root. |
| 13 | c | B+: records only in leaves, internal nodes route; linked leaves make range queries fast. |
| 14 | b | Order m → at most m children and m − 1 = 4 keys. |
| 15 | d | B+ trees are shallow, disk-friendly and support range scans. |
| 16 | d | Max-heap: parent ≥ children (no ordering between siblings). |
| 17 | d | Insert and extract-max/min in O(log n), peek in O(1). |
| 18 | a | Trap: bottom-up heapify is O(n); n separate inserts would be O(n log n). |
| 19 | b | [10] → [20,10] → [20,10,15] → insert 30: swap with 10, then 20 → [30,20,15,10] → insert 40 at index 4: swap with 20, then 30 → [40,30,15,10,20]. Option a is a valid heap but not what insertion produces. |
| 20 | a | Remove 2, move last (8) to root: [8,5,3,9,6]; smaller child 3 → swap: [3,5,8,9,6]; 8 at index 2 has no children. |
| 21 | d | Node 4 (index 1) has child 1 (index 3), which is smaller than its parent. |
| 22 | b | A node with a child cannot be the minimum (its child is smaller), so the minimum is a leaf. |
| 23 | c | It always merges the two least frequent nodes — a greedy choice. |
| 24 | c | Merge A+B = 2; merge 2 + C(2) = 4; merge 4 + D(4) = 8. Lengths D 1, C 2, A 3, B 3. Bits = 4×1 + 2×2 + 1×3 + 1×3 = 14 (fixed 2-bit codes need 16). |
| 25 | b | No codeword is a prefix of another, so decoding is unambiguous. |
| 26 | c | Catalan number C₃ = 6!/(4!·3!) = 5. |
| 27 | a | ⌊log₂ 100⌋ = 6 (2⁶ = 64 ≤ 100 < 128). |
| 28 | c | Each edge is a character; all words sharing a prefix share a path. |
| 29 | d | Right-Root-Left reverses inorder → descending. |
| 30 | b | Inorder successor = leftmost (minimum) node of the right subtree; option a is the inorder predecessor. |

</details>
