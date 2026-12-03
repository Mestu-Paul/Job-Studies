# Data Structures & Algorithms — Notes

## What recent exams ask

- Stack: which structure is LIFO, where stacks are used (function calls/recursion, undo, balanced parentheses), evaluating a postfix expression with given variable values, infix → postfix conversion, valid/invalid pop sequences.
- Queue: FIFO, use in BFS, CPU scheduling (round robin), print spooling; circular queue index arithmetic (front/rear after insertions, element count); deque and its restricted forms.
- Linked list operation costs: insert at head O(1), insert into a sorted list O(n), deleting the tail node, why binary search is poor on lists.
- Arrays: index of left/right child and parent in an array-stored complete binary tree (zero-based vs one-based), row-major address calculation.
- Trees: build a BST by inserting keys, then give preorder/inorder/postorder/level order; inorder of a BST is sorted; postorder for deleting children before the parent; rebuild a tree from preorder + inorder; node/leaf counting.
- Balanced and multiway trees: AVL balance factor and rotations, B-tree vs B+ tree (B+ keeps data in linked leaves, used for DB indexes).
- Heaps: build a min/max heap by insertion, delete-min, heap property, heap as priority queue, build-heap O(n).
- Huffman coding: merge the two least frequent nodes, prefix codes, total encoded bits.
- Graphs: max edges n(n−1)/2, tree has V−1 edges, degree sum, BFS (queue) / DFS (stack) orders, Dijkstra (non-negative weights), Bellman-Ford, Floyd-Warshall, Prim/Kruskal MST, Tarjan/Kosaraju SCC, topological sort.
- Sorting: best/average/worst complexities, merge sort guaranteed n log n, quicksort worst n², randomized quicksort, heap sort, insertion sort best O(n), stable vs unstable, state of the array after one pass.
- Searching: binary search needs sorted random-access data, ~log₂ n comparisons; linear vs binary.
- Complexity of loop snippets; counting recursive calls/prints (f(n) calls f(n−1) twice → 2ⁿ − 1); recursion space = stack depth; simple recurrences.
- Paradigms: DP vs greedy (0/1 knapsack = DP, fractional = greedy, coin-change counterexample {1,3,4} for 6), top-down vs bottom-up, divide-and-conquer examples.
- Hashing: h(k) = k mod m with linear probing / chaining, load factor, clustering.
- AI search: A* (f = g + h, admissible heuristic), BFS level by level, uniform-cost, greedy best-first, hill climbing (local maxima), minimax with alpha-beta pruning.

---

## 1. Linear structures

| Structure | Order | Key operations (cost) | Typical uses |
|---|---|---|---|
| Stack | LIFO | push, pop, peek — O(1) | function calls/recursion, undo, balanced brackets, expression conversion/evaluation, DFS |
| Queue | FIFO | enqueue (rear), dequeue (front) — O(1) | BFS, CPU scheduling, print spooling, buffers |
| Circular queue | FIFO | index = (index + 1) mod size | reuses slots freed at the front; round robin |
| Deque | both ends | insert/delete at front and rear — O(1) | sliding window, palindrome check |
| Priority queue | by priority | insert / extract-max O(log n) with heap | Dijkstra, Prim, Huffman, OS scheduling |

- Pop on empty stack = **underflow**; push on full stack = **overflow**.
- **Input-restricted deque**: insert at one end only, delete at both. **Output-restricted**: delete at one end only, insert at both.
- Queue as singly linked list: keep **front and rear** pointers; enqueue at rear, dequeue at front → both O(1).

**Circular queue (size N, front = first element, rear = last element)**
- After k insertions: rear = (rear + k) mod N.
- Number of elements = (rear − front + N) mod N + 1 (when not empty).

**Stack pop sequences** (push order 1, 2, 3, 4): once a larger number is popped, smaller ones still inside must come out in **decreasing** order. `4 1 2 3` is impossible; `3 2 4 1` is possible.

### Expression conversion and evaluation

| Form | Example of A + B × C | Notes |
|---|---|---|
| Infix | A + B * C | needs precedence/brackets |
| Prefix (Polish) | + A * B C | operator before operands |
| Postfix (Reverse Polish) | A B C * + | no brackets needed; evaluated with a stack |

- Infix → postfix: operands go straight to output; operators wait on a stack; pop operators of higher **or equal** precedence (left-associative) before pushing a new one; `(` pushed, `)` pops until `(`.
- Postfix evaluation: push operands; on an operator pop **right operand first**, then left, compute left op right, push result.
- Example: `A B C * + D -` with A=2, B=3, C=4, D=5 → 3×4=12 → 2+12=14 → 14−5 = **9**.

### Linked list costs (n nodes)

| Operation | Singly LL | Doubly LL | Array |
|---|---|---|---|
| Access k-th element | O(n) | O(n) | O(1) |
| Insert at head | O(1) | O(1) | O(n) (shift) |
| Insert at tail (tail pointer kept) | O(1) | O(1) | O(1) amortised |
| Delete tail node | **O(n)** (need predecessor, even with tail pointer) | O(1) | O(1) |
| Insert into sorted list | O(n) | O(n) | O(n) |
| Search | O(n) | O(n) | O(n) unsorted / O(log n) sorted |

- Binary search on a linked list is poor: no O(1) random access to the middle.

### Arrays

| Complete binary tree stored in array | Zero-based (root at 0) | One-based (root at 1) |
|---|---|---|
| Left child of i | 2i + 1 | 2i |
| Right child of i | 2i + 2 | 2i + 1 |
| Parent of i | ⌊(i − 1)/2⌋ | ⌊i/2⌋ |

- Row-major address (zero-based, R×C array): `base + (i × C + j) × size`.
- Column-major: `base + (j × R + i) × size`.

---

## 2. Hashing

| Term | Meaning |
|---|---|
| Division hash | h(k) = k mod m (m preferably prime) |
| Load factor α | n / m (keys ÷ slots) |
| Separate chaining | colliding keys kept in a linked list at that slot; α can exceed 1 |
| Linear probing | try h, h+1, h+2 … (mod m) → **primary clustering** |
| Quadratic probing | h + 1², h + 2² … → secondary clustering |
| Double hashing | step = h₂(k) → least clustering |
| Deletion in open addressing | mark slot as "deleted" (tombstone), never plain empty, or later searches stop early |
| Average search | O(1) with good hash and low α; worst O(n) |

- Example: m = 7, insert 10, 17, 24 with linear probing → 10→3, 17→3→**4**, 24→3→4→**5**.

---

## 3. Trees

| Traversal | Order | Remember |
|---|---|---|
| Preorder | Root, Left, Right | copy a tree; expression tree → prefix |
| Inorder | Left, Root, Right | **BST → ascending sorted**; expression tree → infix |
| Postorder | Left, Right, Root | delete/free a tree (children before parent); → postfix |
| Level order | level by level | uses a **queue** (BFS) |
| Reverse inorder | Right, Root, Left | BST → descending |

- Preorder + inorder (or postorder + inorder) → unique binary tree. Preorder + postorder alone does not.
- BST build: insert keys in the given order; first key is the root. Search/insert/delete: O(h); h = log n if balanced, **n if skewed** (sorted input).
- Delete node with two children: replace with **inorder successor** (minimum of right subtree) or inorder predecessor (maximum of left subtree).

**Counting formulas**

| Fact | Formula |
|---|---|
| Max nodes at level L (root level 0) | 2ᴸ |
| Max nodes in a binary tree with k levels | 2ᵏ − 1 |
| Leaves in any binary tree | n₀ = n₂ + 1 (n₂ = nodes with two children) |
| Full binary tree with i internal nodes | i + 1 leaves, 2i + 1 nodes |
| Height of complete binary tree, n nodes | ⌊log₂ n⌋ (edges) |
| Distinct binary trees / BSTs with n nodes (unlabelled shapes) | Catalan: (2n)! / ((n+1)! n!) → 1, 2, 5, 14 … |

### Balanced and multiway trees

| Tree | Key facts |
|---|---|
| AVL | balance factor = h(left) − h(right) ∈ {−1, 0, +1}; all ops O(log n); rotations LL, RR (single), LR, RL (double) |
| Red-black | colour rules, height ≤ 2 log(n+1); used in many library maps |
| B-tree of order m | ≤ m children, ≤ m − 1 keys per node; non-root internal ≥ ⌈m/2⌉ children; all leaves at same level; data in all nodes |
| B+ tree | **records only in leaves**, internal nodes hold only keys for routing, **leaves linked** → fast range scans; standard for DB/file-system indexes |
| Trie | character-by-character tree; prefix search, autocomplete, dictionaries |

- Insert 10, 20, 30 into AVL → right-right case → single left rotation → root **20**.

### Heaps

| Fact | Value |
|---|---|
| Max-heap property | every parent ≥ its children (min-heap: ≤) |
| Shape | complete binary tree (stored in an array) |
| Insert | add at end, sift up — O(log n) |
| Delete root | move last element to root, sift down — O(log n) |
| Find max (max-heap) | O(1) |
| Build heap bottom-up (heapify) | **O(n)** (trap: not n log n) |
| Heap sort | O(n log n) all cases, in place, **not stable** |
| Smallest element in a max-heap | always at a **leaf** |

- Insert 10, 20, 15, 30, 40 into an empty max-heap → array `40 30 15 10 20`.

### Huffman coding

- **Greedy**: repeatedly merge the two lowest-frequency nodes; left edge 0, right edge 1.
- Produces **prefix codes** (no code is a prefix of another) → unambiguous decoding.
- Total bits = Σ frequency × code length.
- Example: A 1, B 1, C 2, D 4 → lengths A 3, B 3, C 2, D 1 → 3 + 3 + 4 + 4 = **14 bits** (fixed 2-bit codes would need 16).

---

## 4. Graphs

| Fact | Formula |
|---|---|
| Max edges, simple undirected | n(n − 1)/2 |
| Max edges, simple directed | n(n − 1) |
| Tree with V vertices | V − 1 edges; connected + V − 1 edges ⇒ tree |
| Sum of degrees | 2E |
| Adjacency matrix space | O(V²) — dense graphs |
| Adjacency list space | O(V + E) — sparse graphs |
| BFS / DFS time (list) | O(V + E) |

| Algorithm | Solves | Paradigm / structure | Complexity | Remember |
|---|---|---|---|---|
| BFS | traversal, fewest-edge path (unweighted) | queue | O(V + E) | level by level |
| DFS | traversal, cycle detection (back edge), topo sort, SCC | stack / recursion | O(V + E) | |
| Dijkstra | single-source shortest path | greedy + priority queue | O(E log V) heap; O(V²) array | **non-negative weights only** |
| Bellman-Ford | single-source, negative weights allowed | DP, relax all edges V − 1 times | O(VE) | detects negative cycles |
| Floyd-Warshall | all-pairs shortest paths | DP | O(V³) | |
| Prim | MST | greedy, grows **one tree** from a start vertex | O(E log V) | |
| Kruskal | MST | greedy, sort edges, **union-find**; may be a forest midway | O(E log E) | |
| Kosaraju | strongly connected components | 2 DFS passes, second on reversed graph | O(V + E) | |
| Tarjan | SCC | one DFS with low-link values | O(V + E) | |
| Topological sort | linear order of a **DAG** | DFS finish order or Kahn's (in-degree 0 queue) | O(V + E) | impossible if a cycle exists |

- MST of a connected graph with V vertices has **V − 1** edges. MST algorithms work with negative weights too.
- DFS/BFS order questions: follow the stated neighbour order (usually alphabetical) exactly; mark visited when reached.

---

## 5. Sorting and searching

| Algorithm | Best | Average | Worst | Extra space | Stable |
|---|---|---|---|---|---|
| Bubble | O(n) (with swap flag) | O(n²) | O(n²) | O(1) | Yes |
| Selection | O(n²) | O(n²) | O(n²) | O(1) | No (≤ n − 1 swaps) |
| Insertion | **O(n)** (sorted input) | O(n²) | O(n²) | O(1) | Yes |
| Merge | O(n log n) | O(n log n) | **O(n log n)** | O(n) | Yes |
| Quick | O(n log n) | O(n log n) | **O(n²)** | O(log n) stack | No |
| Heap | O(n log n) | O(n log n) | O(n log n) | O(1) | No |
| Counting | O(n + k) | O(n + k) | O(n + k) | O(n + k) | Yes |
| Radix | O(d(n + k)) | | | | Yes |

- Comparison-sort lower bound: **Ω(n log n)**. Counting/radix/bucket beat it because they do not compare.
- Quicksort worst case: pivot always smallest/largest (e.g. sorted input, first element as pivot). **Randomized quicksort**: expected O(n log n) on every input; worst case still O(n²).
- Bubble pass: largest element "bubbles" to the end. Selection pass i: put the i-th smallest at position i.

| Search | Needs | Worst | Notes |
|---|---|---|---|
| Linear | nothing | O(n) | average successful = (n + 1)/2 comparisons |
| Binary | **sorted + random access** | O(log n) | ≈ ⌊log₂ n⌋ + 1 comparisons; 10⁶ items → about 20 |
| Hash lookup | hash table | O(n) worst, O(1) average | |

---

## 6. Complexity, recursion, recurrences

| Loop pattern | Complexity |
|---|---|
| `for i = 1..n` | O(n) |
| `for (i = 1; i < n; i *= 2)` | O(log n) |
| nested `for i < n`, `for j < i` | O(n²) (n(n−1)/2) |
| `for i = 1..n` with inner `j *= 2` | O(n log n) |
| `for (i = 1; i*i <= n; i++)` | O(√n) |

| Recurrence | Result | Example |
|---|---|---|
| T(n) = T(n/2) + 1 | O(log n) | binary search |
| T(n) = 2T(n/2) + n | O(n log n) | merge sort |
| T(n) = T(n − 1) + 1 | O(n) | linear recursion, factorial |
| T(n) = 2T(n − 1) + 1 | O(2ⁿ) | Tower of Hanoi (2ⁿ − 1 moves) |
| T(n) = T(n − 1) + T(n − 2) | exponential | naive Fibonacci |

- `f(n){ if n==0 return; print; f(n-1); f(n-1); }` → prints P(n) = 2P(n−1) + 1 = **2ⁿ − 1**.
- Recursion **space = maximum stack depth**: factorial O(n), recursive binary search O(log n).
- Growth order: 1 < log n < √n < n < n log n < n² < n³ < 2ⁿ < n! < nⁿ.

---

## 7. Paradigms

| Paradigm | Idea | Classic examples |
|---|---|---|
| Divide and conquer | split, solve independently, combine | merge sort, quicksort, binary search, Strassen |
| Greedy | best local choice, never revisit | Dijkstra, Prim, Kruskal, Huffman, fractional knapsack, activity selection |
| Dynamic programming | **overlapping subproblems + optimal substructure**, store results | 0/1 knapsack, LCS, matrix-chain, Floyd-Warshall, Bellman-Ford, coin change (min coins) |
| Backtracking | build candidates, undo on failure | N-queens, sudoku, subset sum |
| Branch and bound | prune with bounds | TSP, 0/1 knapsack (alternative) |

- **Top-down DP = memoization** (recursion + cache). **Bottom-up DP = tabulation** (fill a table iteratively).
- Greedy fails for coin change with coins {1, 3, 4}, amount 6: greedy 4 + 1 + 1 = 3 coins; optimal 3 + 3 = 2 coins.
- Fractional knapsack: sort by value/weight, take greedily (fractions allowed). 0/1 knapsack: greedy can fail → DP.

---

## 8. AI search

| Search | Expands node with lowest | Complete | Optimal | Memory |
|---|---|---|---|---|
| BFS | depth (level by level, FIFO) | Yes | Yes if all step costs equal | O(bᵈ) — main drawback |
| DFS | deepest first (LIFO) | No (infinite paths) | No | O(bd) — low |
| Uniform-cost | g(n) | Yes | Yes | high |
| Greedy best-first | h(n) | No | No | |
| A* | **f(n) = g(n) + h(n)** | Yes | Yes if h is **admissible** (never overestimates) | high |
| Hill climbing | best neighbour only | No | No — **stuck at local maxima, plateaus, ridges** | O(1) |

- g(n) = cost so far; h(n) = estimated cost to goal.
- **Minimax**: MAX picks highest, MIN picks lowest value. **Alpha-beta pruning** skips branches that cannot affect the decision; same result as minimax; best case examines about O(b^(d/2)) nodes.
