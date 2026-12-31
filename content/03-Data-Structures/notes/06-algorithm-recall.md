# Algorithm Recall Sheet (idea only)

These are short reminders, not lessons. You have solved problems with most of these before, so each entry gives only the **idea**, a tiny **example**, the **cost** and the usual **trap**.

**How to use it:** read the name, say the idea in your head, then read the entry. If nothing comes back, note the **number** and ask for a full explanation of that one.

**How likely in the exam**
- ★★★ on the must-know list of the [written plan](../../../Study-Plan/06-BB-Written-Plan.md)
- ★★ on the [topic-wise syllabus](../../../Study-Plan/04-Topic-Wise-Syllabus.md)
- ★ on neither list, but cheap to remember

**📁** = the algorithm is in your own `my_snippet` collection.

**🎯** = Bangladesh Bank has already asked it in a past written paper. **Do these first:** heap (8), tree to array (15), LCM program (43), Banker's (54), Diffie-Hellman (58), and [hashing with linear probing](01-hashing.md).

---

## A. Searching and sorting

**1. Linear search ★★★** Check every element. Works on unsorted data. O(n).

**2. Binary search ★★★** Sorted data only. Look at the middle, throw away half, repeat. O(log n).
- [2, 5, 8, 12, 16, 23, 38], find 23: middle is 12 → go right → middle is 23, found.
- One million items need about 20 steps.
- Trap: write mid = low + (high − low)/2 to avoid integer overflow.

**3. Bubble sort ★★★** Compare neighbours and swap. After each pass the **largest** is at the end.
- [5, 1, 4, 2, 8] → pass 1: [1, 4, 2, **5, 8**] → pass 2: [1, 2, **4, 5, 8**].
- Add a "swapped" flag, and a sorted array takes only O(n).

**4. Selection sort ★★★** Find the **smallest** in the unsorted part and swap it to the front.
- [5, 1, 4, 2, 8] → [**1**, 5, 4, 2, 8] → [**1, 2**, 4, 5, 8].
- At most n − 1 swaps, but always O(n²) comparisons.

**5. Insertion sort ★★★** Like sorting cards in your hand: take the next one and slide it into place among the earlier ones.
- [5, 1, 4, 2, 8] → [1, 5, 4, 2, 8] → [1, 4, 5, 2, 8] → [1, 2, 4, 5, 8].
- Best choice for small or almost sorted data: O(n) in the best case.

**Mixing up 3, 4 and 5?** Watch the [animated comparison](../interactive/bubble-selection-insertion.html) (open it in a browser). Bubble puts the **largest** at the end, selection puts the **smallest** at the front, insertion takes simply the **next** one. In the example above, selection and insertion look the same after pass 1 only because 1 is both the smallest and the next item.

**6. Merge sort ★★★** Split at the middle until single elements, then **merge** two sorted halves with two pointers.
- [5, 1, 4, 2] → [5, 1] [4, 2] → [1, 5] [2, 4] → [1, 2, 4, 5].
- Always O(n log n). Stable. Needs O(n) extra space.

**7. Quick sort ★★★** Pivot to its final place, smaller left, larger right, repeat. Worst O(n²) on sorted data. → [full note](05-quick-sort.md)

**8. Heap and heap sort ★★★ 🎯** Build a max-heap, then swap the root with the last node, cut, sift down. → [full note](04-heap-heapsort.md)

**9. Counting sort ★★** Do not compare. **Count** how many times each value appears, then write the values out in order. O(n + k), where k is the range of values. Good only when k is small.

**10. Radix sort ★★** Sort by the units digit, then tens, then hundreds, with a **stable** sort each time.
- [170, 45, 75, 90, 802, 24, 2, 66]
- units: [170, 90, 802, 2, 24, 45, 75, 66]
- tens: [802, 2, 24, 45, 66, 170, 75, 90]
- hundreds: [2, 24, 45, 66, 75, 90, 170, 802]

| Sort | Best | Average | Worst | Space | Stable |
|---|---|---|---|---|---|
| Bubble | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Selection | O(n²) | O(n²) | O(n²) | O(1) | No |
| Insertion | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Merge | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
| Quick | O(n log n) | O(n log n) | O(n²) | O(log n) | No |
| Heap | O(n log n) | O(n log n) | O(n log n) | O(1) | No |

No sort that works by comparing can beat O(n log n) in the worst case. Counting and radix can, because they do not compare.

---

## B. Stack and queue methods ★★★

All four have full examples in the [stack and queue note](03-stack-queue.md). Hashing (★★★ 🎯) has its own [full note](01-hashing.md).

**11. Infix to postfix.** Operands go straight to the output. Operators wait on a stack. Before pushing one, pop those with higher or equal precedence (`^` is the exception, because it groups from the right).

**12. Evaluate postfix.** Push numbers. On an operator, pop two, calculate, push the result. Trap: the **second** one popped is the **left** operand.

**13. Balanced brackets.** Push every opening bracket. Each closing one must match the top. The stack must be empty at the end.

**14. Queue from two stacks.** Push into stack 1. To remove, if stack 2 is empty, pour all of stack 1 into it, then pop. Pouring reverses the order.

---

## C. Trees

**15. Traversals ★★★** Preorder: root, left, right. Inorder: left, root, right. Postorder: left, right, root. Level order uses a queue. Inorder of a BST is **sorted**. Tree to array (🎯): children of index i are 2i + 1 and 2i + 2. → [full note](02-binary-trees.md)

**16. BST delete ★★★** Leaf: remove it. One child: the child takes its place. Two children: replace it with the **inorder successor** (smallest in the right subtree), then delete that one.

**17. AVL tree ★★** A BST that keeps itself balanced. Balance factor = height(left) − height(right), and must be −1, 0 or 1. If not, rotate:

| Case | Example insert order | Fix |
|---|---|---|
| LL | 30, 20, 10 | Right rotation |
| RR | 10, 20, 30 | Left rotation |
| LR | 30, 10, 20 | Left, then right |
| RL | 10, 30, 20 | Right, then left |

All four examples end with 20 at the top. Search, insert and delete are O(log n).

**18. B-tree and B+ tree ★★** Wide, short trees for disks, so few disk reads. In a node of order m: at most m children and m − 1 keys. When a node is full, it **splits** and the middle key moves up.
- **B+ tree:** all data is in the leaves, and the leaves are **linked**, so range queries are fast. This is why database indexes use it.

**19. Huffman coding ★★★** Frequent letters get short codes. Repeatedly join the **two smallest** frequencies. → [full note](07-huffman-coding.md)
- A 6, B 3, C 2, D 1 → join D + C = 3, join with B = 6, join with A = 12.
- Code lengths: A 1, B 2, C 3, D 3 → 6 + 6 + 6 + 3 = **21 bits**. Fixed 2-bit codes need 24.
- No code is the beginning of another code (**prefix code**), so decoding is never unclear.

**20. Trie ★★ 📁** A tree of letters: each path from the root spells a word. Search takes O(length of the word), no matter how many words are stored. Used for autocomplete and IP routing.

---

## D. Graphs

One small graph is used for 24, 27 and 28:

```
A ----4---- B
|         / |
1      2    5
|   /       |
C ----8---- D
```

**21. BFS ★★★** Visit level by level with a **queue**. Finds the path with the **fewest edges**. O(V + E).

**22. DFS ★★★** Go as deep as possible, then come back. Uses a **stack** or recursion. O(V + E).
- Finds cycles. Undirected graph: you meet a visited node that is not your parent. Directed graph: you meet a node that is still on the current path.

**23. Topological sort ★★** An order in which every task comes after the tasks it depends on. Only for a graph with direction and no cycle (**DAG**).
- **Kahn's method:** take any node with in-degree 0, remove its edges, repeat. If you get stuck with nodes left, there is a cycle.

**24. Dijkstra ★★★** Shortest path from one source. Always fix the **nearest unfixed** node, then relax its neighbours. O(E log V) with a heap.
- From A: A = 0, C = 1, B = 3 (through C, not 4), D = 8 (through B).
- Trap: **no negative edges**.

**25. Bellman-Ford ★★★ 📁** Relax **all** edges, V − 1 times. O(VE). Slower, but works with negative edges. → [short note](08-bellman-ford.md)
- Why Dijkstra fails: A→B 4, A→C 5, C→B −3. Dijkstra fixes B = 4 too early. The true answer is 5 − 3 = **2**.
- If one more round still improves something, there is a **negative cycle**. Your snippet finds that cycle.

**26. Floyd-Warshall ★★** Shortest paths between **all pairs**. "Is it shorter to go through k?" Three loops, with **k outermost**:
- dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]). O(V³).

**27. Kruskal ★★★** Minimum spanning tree. Sort the edges and take the smallest one that does **not** make a cycle.
- A-C 1 ✓, B-C 2 ✓, A-B 4 ✗ (cycle), B-D 5 ✓ → total **8**.
- **DSU 📁** checks for the cycle: if both ends have the same root, skip the edge. Path compression and union by size make it almost O(1).

**28. Prim ★★★** The same goal, but grow **one tree** from a start node, always adding the cheapest edge that leaves the tree.
- From A: A-C 1, C-B 2, B-D 5 → total **8**.
- Kruskal suits sparse graphs, Prim suits dense ones. An MST has V − 1 edges.

**29. Strongly connected components ★ 📁** Groups in a directed graph where everyone can reach everyone.
- **Kosaraju:** DFS and note the finishing order, reverse all edges, then DFS again from the last finished. Each DFS gives one component. O(V + E).

**30. Bridges and articulation points ★ 📁** An edge or node whose removal breaks the network. low[v] is the earliest node that v's subtree can reach by a back edge.
- Bridge u–v: low[v] **>** time[u]. Articulation point u (not the root): low[v] **≥** time[u].
- Good example to mention: finding a single point of failure in a bank's network.

---

## E. Greedy

Take the best choice now and never go back. Fast, but correct only for some problems.

**31. Fractional knapsack ★★★** You may take part of an item. Sort by **value ÷ weight** and take greedily.
- Values 60, 100, 120, weights 10, 20, 30, capacity 50 → 60 + 100 + ⅔ × 120 = **240**.

**32. Activity selection ★★** Choose the most meetings that do not overlap. Always take the one that **finishes first**.
- (1,4) (3,5) (0,6) (5,7) (8,9) → choose (1,4), (5,7), (8,9).

**33. Job sequencing ★★★** Each job takes one unit and has a profit and a deadline. Sort by profit, and put each job in the **latest free slot** before its deadline.

| Job | A | B | C | D | E |
|---|---|---|---|---|---|
| Profit | 100 | 19 | 27 | 25 | 15 |
| Deadline | 2 | 1 | 2 | 1 | 3 |

- A → slot 2, C → slot 1, D ✗, B ✗, E → slot 3. Order C, A, E. Profit **142**.

---

## F. Dynamic programming

Solve small problems once, store the answers, and build up. It needs **overlapping subproblems** and **optimal substructure**. Top-down with a cache is **memoization**; bottom-up with a table is **tabulation**.

**34. 0/1 knapsack ★★★** Take an item whole or leave it.
- dp[i][w] = max(dp[i−1][w], value[i] + dp[i−1][w − weight[i]]). O(nW).
- With the numbers of 31, the answer is **220** (100 + 120). Greedy by ratio gives only 160. This is the standard proof that greedy fails here.

**35. Longest common subsequence (LCS) ★★** Same order, but gaps are allowed.
- Letters equal: 1 + diagonal. Not equal: max(up, left). O(mn).
- AGCAT and GAC → length **2**.

**36. Coin change ★★** Fewest coins: dp[x] = 1 + min over all coins c of dp[x − c].
- Coins 1, 3, 4, amount 6: greedy gives 4 + 1 + 1 = 3 coins. DP gives 3 + 3 = **2**.

**37. Matrix chain multiplication ★★** Find the cheapest place for the brackets. Try every split point k. O(n³).
- A 10×30, B 30×5, C 5×60: (AB)C = 1500 + 3000 = **4500**, but A(BC) = 9000 + 18000 = 27000.

**38. Longest increasing subsequence ★** [10, 9, 2, 5, 3, 7, 101, 18] → **4** (2, 3, 7, 18). O(n²), or O(n log n) with binary search.

**39. Edit distance ★** Fewest inserts, deletes and replacements to change one word into another. kitten → sitting = **3**. Used in spell checkers.

---

## G. Recursion, backtracking, branch and bound

**40. Tower of Hanoi ★** Move n − 1 disks to the spare peg, move the big one, move the n − 1 on top of it. Moves = **2ⁿ − 1**.

**41. N-Queens ★★** **Backtracking:** place one queen per row. If it is attacked, go back and try the next column. Same diagonal means |row difference| = |column difference|. For 4 queens there are 2 solutions; for 8 there are 92.

**42. Branch and bound ★★** Backtracking for "best answer" problems. Calculate a bound, and drop a branch that cannot beat the best found so far. Example: travelling salesman.

---

## H. Numbers

**43. GCD and LCM (Euclid) ★★★ 🎯** gcd(a, b) = gcd(b, a mod b) until b = 0.
- 48, 18 → 18, 12 → 12, 6 → 6, 0 → **6**. LCM = 48 × 18 ÷ 6 = **144**.

**44. Prime check and sieve ★★★ 📁** One number: divide by 2 up to √n. All primes up to n: **sieve of Eratosthenes**. For each prime p up to √n, cross out multiples starting from p². O(n log log n).

**45. Fast power ★** Square the base and halve the power. 3¹³ = 3⁸ × 3⁴ × 3¹ = 1594323. O(log n). RSA depends on it.

---

## I. Strings

**46. Naive matching ★★** Try the pattern at every position. O(nm).

**47. KMP ★★ 📁** Never move back in the text. The **LPS** table says how much of the match can be kept after a mismatch.
- LPS = longest prefix that is also a suffix. ABABC → [0, 0, 1, 2, 0]. AABAAB → [0, 1, 0, 1, 2, 3].
- O(n + m).

**48. Rabin-Karp ★ 📁** Compare **hashes** instead of letters, and slide the window with a rolling hash. When the hashes match, check the letters, because two texts can share a hash. Your double-hash snippet makes such collisions very rare.

---

## J. Theory

**49. Big-O, Big-Ω, Big-Θ ★★★** O = upper bound ("at most"), Ω = lower bound ("at least"), Θ = both (exact growth).

**50. Master theorem ★★** For T(n) = a T(n/b) + nᵏ, compare k with log_b a.

| Case | Result | Example |
|---|---|---|
| k is smaller | O(n^(log_b a)) | Strassen, 7T(n/2) + n² → n^2.81 |
| equal | O(nᵏ log n) | Merge sort, 2T(n/2) + n → n log n |
| k is larger | O(nᵏ) | 2T(n/2) + n² → n² |

**51. P, NP, NP-complete, NP-hard ★★★**
- **P:** solved quickly (polynomial time). Example: sorting.
- **NP:** an answer can be **checked** quickly. Example: a filled Sudoku.
- **NP-complete:** in NP, and every NP problem can be turned into it. Example: SAT, travelling salesman (decision form).
- **NP-hard:** at least as hard as every NP problem; it does not have to be in NP. Example: the halting problem.

---

## K. Algorithms from other subjects

**52. SJF and SRTF ★★★ 📁** Shortest job first: SJF does not interrupt, SRTF does. Here is the test case from your own two programs:

| Process | P1 | P2 | P3 | P4 | P5 |
|---|---|---|---|---|---|
| Arrival | 3 | 1 | 4 | 0 | 2 |
| Burst | 1 | 4 | 2 | 6 | 3 |

```
SJF:   | P4 0-6 | P1 6-7 | P3 7-9 | P5 9-12 | P2 12-16 |
SRTF:  | P4 0-1 | P2 1-3 | P1 3-4 | P2 4-6 | P3 6-8 | P5 8-11 | P4 11-16 |
```

- SJF: average waiting 4.8, average turnaround 8.0. SRTF: 3.8 and 7.0.
- Turnaround = finish − arrival. Waiting = turnaround − burst.

| No. | Algorithm | Idea in one line | More |
|---|---|---|---|
| 53 | Round robin ★★★ | Everyone gets a small time slice, then goes to the back of the queue | [OS note 07](../../04-Operating-System-Linux/notes/07-scheduling-rr-priority.md) |
| 54 | Banker's ★★★ 🎯 | Need = Max − Allocation. Find a process whose Need fits in Available, let it finish, take its resources back, repeat | [OS note 10](../../04-Operating-System-Linux/notes/10-bankers-algorithm.md) |
| 55 | Page replacement ★★★ | FIFO: oldest out. LRU: least recently used out. Optimal: the one needed latest out. FIFO can get worse with more frames (Belady's anomaly) | [OS note 14](../../04-Operating-System-Linux/notes/14-page-replacement.md) |
| 56 | Disk scheduling ★★★ | FCFS, SSTF (nearest first), SCAN (like a lift), C-SCAN (one direction only) | [OS note 15](../../04-Operating-System-Linux/notes/15-disk-scheduling.md) |
| 57 | RSA ★★★ | n = pq, φ = (p−1)(q−1), e × d mod φ = 1. Encrypt mᵉ mod n, decrypt cᵈ mod n. With p = 3, q = 11, e = 3, d = 7: 4 → 31 → 4 | Security day |
| 58 | Diffie-Hellman ★★★ 🎯 | Two people make a shared secret over an open line. g = 5, p = 23, secrets 6 and 15 → they send 8 and 19 → both get 2. Trap: nobody is authenticated, so a **man in the middle** can make one key with each side; signatures or certificates stop it | Security day |
| 59 | CRC ★★ | Add r zeros, divide by the generator using XOR, send the remainder. The receiver must get remainder 0 | Networking day |
| 60 | Hamming code ★★ | Parity bits at positions 1, 2, 4, 8. Need 2ʳ ≥ m + r + 1, so 4 data bits need 3 | Networking day |
| 61 | Distance vector and link state ★★★ | Distance vector (RIP) uses Bellman-Ford. Link state (OSPF) uses Dijkstra | Networking day |
| 62 | Leaky and token bucket ★ | Leaky: constant output rate. Token: allows short bursts if tokens are saved | Networking day |
| 63 | COCOMO 📁 ★★★ | Effort = a × (KLOC)ᵇ person-months. Three modes: organic, semi-detached, embedded | [SE notes](../../13-Software-Engineering/notes/01-software-engineering.md) |

---

## L. In your folder, but safe to skip for this exam 📁

None of these is on the plan or the syllabus. One line each, only so the names stay familiar.

| Algorithm | Idea |
|---|---|
| Segment tree | Range query and update in O(log n); each node stores the answer for a range |
| Fenwick tree (BIT) | Prefix sums with less code, moving by the lowest set bit, x & −x |
| Merge sort tree | A segment tree where each node keeps a sorted list |
| Z-function | At each position, the length of the match with the start of the string |
| LCA (binary lifting) | Jump up by powers of two to find the lowest common ancestor |
| Tree diameter | DFS to the farthest node, then DFS again from there |
| Centroid decomposition | Split a tree at its centre again and again |
| Heavy-light decomposition | Cut a tree into chains, so that a path crosses only O(log n) of them |
| Lyndon factorization | Duval's method: split a string into non-increasing Lyndon words |

---

## Which method for which question?

| The question says | Think of |
|---|---|
| Fewest edges, unweighted graph | BFS |
| Shortest path, no negative weights | Dijkstra |
| Shortest path, negative weights | Bellman-Ford |
| Shortest path between all pairs | Floyd-Warshall |
| Connect everything at the lowest cost | Kruskal or Prim |
| Tasks with prerequisites | Topological sort |
| Items can be divided | Greedy (fractional knapsack) |
| Take it or leave it, limited capacity | DP (0/1 knapsack) |
| Compress text | Huffman |
| Keep equal items in their old order | A stable sort: merge or insertion |
| Never worse than n log n, no extra memory | Heap sort |
| Find a word by its first letters | Trie |
| Try all, but stop early | Backtracking |
