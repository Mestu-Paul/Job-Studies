# Minimum Spanning Tree: Kruskal and Prim (written-exam focus)

Written exams give a weighted graph and ask: **find the minimum spanning tree using Kruskal's (or Prim's) algorithm, show each step, and give the total cost**. Often they ask both and a comparison. This note explains the idea, solves one graph with both algorithms, and ends with practice problems.

---

## 1. Spanning tree and minimum spanning tree

### What happens

A bank wants to connect six branches with fibre cable. Several routes are possible, and each has a different cost. The bank needs **every branch connected** (directly or through other branches), but it does not need redundant routes, and it wants the **lowest total cost**.

- A **spanning tree** of a connected graph is a set of edges that connects **all** vertices with **no cycle**. A cycle would be a redundant link: removing one edge of it still leaves everything connected.
- A spanning tree of V vertices always has exactly **V − 1 edges**.
- A **minimum spanning tree (MST)** is a spanning tree whose total edge weight is the smallest possible.

So the bank's problem is exactly "find the MST".

### Key points

- MST: connects all V vertices, V − 1 edges, no cycle, minimum total weight.
- A graph can have many spanning trees; if all edge weights are **different**, the MST is **unique**.
- Both Kruskal and Prim are **greedy** algorithms: at every step they take the cheapest safe edge, and for the MST problem this greedy choice is always correct.
- Uses: network and cable design, power grids, road planning, clustering.

---

## 2. The example graph

Six branches A to F; the numbers are cable costs (lakh Tk).

```
   A --------1-------- C --------8-------- E
   |                 / |                 / |
   |               /   |               /   |
   4             3     5             6     9
   |           /       |           /       |
   |         /         |         /         |
   B --------2-------- D --------7-------- F
```

**Edges:** A–B 4, A–C 1, B–C 3, B–D 2, C–D 5, C–E 8, D–E 6, D–F 7, E–F 9 (9 edges, 6 vertices, so the MST will have 5 edges).

---

## 3. Kruskal's algorithm

### What happens

Kruskal looks at the **edges**, cheapest first, and ignores where they are in the graph.

1. Sort all edges by weight, smallest first.
2. Go through the sorted list. For each edge:
   - if it joins two vertices that are **not yet connected** to each other, **accept** it;
   - if its two ends are **already connected** (through accepted edges), **reject** it, because it would form a **cycle**.
3. Stop when V − 1 edges are accepted.

**How to tell if two vertices are "already connected": union-find in plain words.** Keep every vertex in a group; at the start each vertex is its own group. Accepting an edge **merges** the two groups of its ends into one. An edge whose two ends are in the **same** group would make a cycle, so it is rejected. (In code these two operations are called **find**, "which group is this vertex in?", and **union**, "merge two groups".)

### Worked example

Sorted edges: A–C 1, B–D 2, B–C 3, A–B 4, C–D 5, D–E 6, D–F 7, C–E 8, E–F 9.

| Step | Edge | Weight | Groups of its ends | Decision | Groups after |
|---|---|---|---|---|---|
| start | | | | | {A} {B} {C} {D} {E} {F} |
| 1 | A–C | 1 | different | **Accept** | {A, C} {B} {D} {E} {F} |
| 2 | B–D | 2 | different | **Accept** | {A, C} {B, D} {E} {F} |
| 3 | B–C | 3 | different ({B, D} and {A, C}) | **Accept** | {A, B, C, D} {E} {F} |
| 4 | A–B | 4 | same group | **Reject**: A and B are already joined through C (cycle A–C–B–A) | unchanged |
| 5 | C–D | 5 | same group | **Reject**: C and D are already joined through B (cycle C–B–D–C) | unchanged |
| 6 | D–E | 6 | different | **Accept** | {A, B, C, D, E} {F} |
| 7 | D–F | 7 | different | **Accept** | {A, B, C, D, E, F} |

Five edges accepted (V − 1 = 5), so stop. C–E 8 and E–F 9 are never needed.

**MST edges:** A–C 1, B–D 2, B–C 3, D–E 6, D–F 7
**Total cost = 1 + 2 + 3 + 6 + 7 = 19**

```
   A --------1-------- C                   E
                     /                   /
                   3                   6
                 /                   /
   B --------2-------- D --------7-------- F
```

(Read the drawing as: A–C, C–B, B–D, D–E, D–F.)

### Key points

- Works on the **edge list**; the partial result can be a **forest** (several separate pieces) until the end.
- Time: **O(E log E)**, dominated by sorting the edges (union-find operations are almost constant time).
- Good for **sparse** graphs (few edges).

---

## 4. Prim's algorithm

### What happens

Prim grows **one tree** from a starting vertex, like a network spreading out from Head Office.

1. Start the tree with one vertex.
2. Look at every edge with **one end inside the tree and the other end outside**. These are the candidate edges.
3. Add the **cheapest** candidate edge and its outside vertex to the tree.
4. Repeat until all vertices are in the tree.

Edges with both ends already in the tree are never candidates, so Prim never makes a cycle and needs no union-find.

### Worked example: start at A

| Step | Tree so far | Candidate edges (one end in, one end out) | Chosen | Running cost |
|---|---|---|---|---|
| 1 | {A} | A–C 1, A–B 4 | **A–C 1** | 1 |
| 2 | {A, C} | B–C 3, A–B 4, C–D 5, C–E 8 | **B–C 3** | 4 |
| 3 | {A, B, C} | B–D 2, C–D 5, C–E 8 | **B–D 2** | 6 |
| 4 | {A, B, C, D} | D–E 6, D–F 7, C–E 8 | **D–E 6** | 12 |
| 5 | {A, B, C, D, E} | D–F 7, E–F 9 | **D–F 7** | 19 |
| end | {A, B, C, D, E, F} | | all vertices in | **19** |

At step 3, A–B 4 is no longer a candidate: both A and B are already in the tree.

**Same MST, same total cost 19.** The edges were found in a different order (A–C, B–C, B–D, D–E, D–F) because Prim always stays connected to the growing tree, while Kruskal jumped to B–D early (step 2) before B or D was connected to anything.

Starting from a different vertex gives the **same** MST here (all weights differ), only found in a different order.

### Key points

- Grows a single connected tree from a start vertex; the partial result is always one tree.
- Time: **O(V²)** with an adjacency matrix (simple, good for dense graphs); **O(E log V)** with a binary heap (priority queue) and adjacency lists.
- Good for **dense** graphs.

---

## 5. Kruskal vs Prim

| Point | Kruskal | Prim |
|---|---|---|
| Works on | Edges, sorted by weight | Vertices, growing from a start vertex |
| Each step picks | The cheapest edge anywhere that makes no cycle | The cheapest edge leaving the current tree |
| Partial result | A forest (may be several pieces) | Always one connected tree |
| Cycle check | Needed (union-find) | Not needed |
| Start vertex | Not needed | Needed |
| Time | O(E log E) | O(V²) with a matrix; O(E log V) with a heap |
| Better for | Sparse graphs | Dense graphs |
| Same total cost? | Yes, both always find a minimum spanning tree | |

Both are greedy algorithms; Dijkstra's shortest path (see [Dijkstra](14-dijkstra.md)) looks similar to Prim but answers a different question: Prim minimises the **total cable**, Dijkstra the **distance from one source** to each vertex.

---

## 6. How to write the answer in the exam

1. Redraw the graph with weights and list all edges.
2. **Kruskal:** write the sorted edge list, then a table: edge, weight, accept/reject, and the reason for each reject ("forms a cycle"). Show the groups if there is space.
3. **Prim:** state the start vertex, then a table: tree so far, candidate edges, chosen edge.
4. Draw the final MST and write: "MST edges: ...; total cost = ...; V − 1 = 5 edges."
5. If both are asked, end with the comparison table (section 5) in 4–5 rows.

---

## Practice problems

1. Find the MST with **Kruskal**: vertices P, Q, R, S, T, U; edges P–Q 3, P–R 5, Q–R 4, Q–S 8, R–S 2, R–T 7, S–T 6, S–U 9, T–U 1. Show accepted and rejected edges and the total cost.
2. Find the MST of the same graph with **Prim**, starting from P. Show the candidate edges at each step.
3. Run Prim on the example graph of section 2, starting from **F**. In what order are edges added? Is the total still 19?
4. Short answers:
   (a) A bank has 10 branches. How many cable links does a minimum spanning tree use?
   (b) If all edge weights in a connected graph are different, how many MSTs can it have?
   (c) Can the heaviest edge of a graph ever be in its MST? Give a case.

<details>
<summary>Answers</summary>

**1.** Sorted: T–U 1, R–S 2, P–Q 3, Q–R 4, P–R 5, S–T 6, R–T 7, Q–S 8, S–U 9.

| Edge | Weight | Decision | Groups after |
|---|---|---|---|
| T–U | 1 | Accept | {T, U} |
| R–S | 2 | Accept | {R, S} {T, U} |
| P–Q | 3 | Accept | {P, Q} {R, S} {T, U} |
| Q–R | 4 | Accept | {P, Q, R, S} {T, U} |
| P–R | 5 | **Reject** (P and R already connected: cycle P–Q–R–P) | |
| S–T | 6 | Accept | {P, Q, R, S, T, U} |

Five edges, stop. **MST: T–U 1, R–S 2, P–Q 3, Q–R 4, S–T 6. Total = 16.**

**2.**

| Tree so far | Candidates | Chosen |
|---|---|---|
| {P} | P–Q 3, P–R 5 | P–Q 3 |
| {P, Q} | Q–R 4, P–R 5, Q–S 8 | Q–R 4 |
| {P, Q, R} | R–S 2, R–T 7, Q–S 8 | R–S 2 |
| {P, Q, R, S} | S–T 6, R–T 7, S–U 9 | S–T 6 |
| {P, Q, R, S, T} | T–U 1, S–U 9 | T–U 1 |

Total = 3 + 4 + 2 + 6 + 1 = **16**, the same as Kruskal.

**3.** From F: candidates D–F 7, E–F 9 → **D–F 7**. Tree {F, D}: B–D 2, C–D 5, D–E 6, E–F 9 → **B–D 2**. Tree {F, D, B}: B–C 3, A–B 4, C–D 5, D–E 6 → **B–C 3**. Tree {F, D, B, C}: A–C 1, ... → **A–C 1**. Tree {F, D, B, C, A}: D–E 6, C–E 8, E–F 9 → **D–E 6**.
Order: D–F, B–D, B–C, A–C, D–E. Total **19**, the same MST.

**4.** (a) V − 1 = **9** links. (b) Exactly **one** (the MST is unique). (c) **Yes**, when it is the only edge reaching some vertex (a bridge). Example: if branch F were linked only by E–F 9, the MST would have to include E–F even though it is the heaviest edge.

</details>
