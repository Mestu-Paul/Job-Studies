# Dijkstra's Shortest Path (written-exam focus)

Written exams give a weighted graph and ask: **find the shortest distance from a source to every vertex using Dijkstra's algorithm, show the distance table at each step, and write the shortest path to one vertex**. They also ask why Dijkstra fails with negative edges. This note explains the idea, traces one graph in full, and ends with practice problems.

---

## 1. The problem: single-source shortest path

### What happens

A bank's network has links with different delays (in milliseconds). Head Office wants the **fastest route to every branch**. The fastest route is not always the one with the fewest links: two short links can be quicker than one slow one.

This is the **single-source shortest path** problem: from **one source** vertex, find the minimum total weight to reach **every** other vertex in a weighted graph. Dijkstra's algorithm solves it when **all edge weights are zero or positive**.

### Key points

- Input: a weighted graph (directed or undirected) and a source.
- Output: dist[v], the shortest distance from the source to each v, and prev[v], the vertex just before v on that path (used to rebuild the path).
- Condition: **no negative edge weights**.
- For an unweighted graph, BFS already gives shortest paths (see [BFS and DFS](12-bfs-dfs.md)); Dijkstra is the weighted version.

---

## 2. Relaxation: the one operation Dijkstra repeats

### What happens

**Relaxing an edge u → v** (weight w) means asking: "Is it shorter to reach v by going through u?"

```
if dist[u] + w < dist[v]:
    dist[v] = dist[u] + w
    prev[v] = u
```

Example: dist[A] = 4 (direct from S). Then we learn dist[B] = 2 and there is an edge B → A of weight 1. Going through B costs 2 + 1 = 3, which is less than 4, so dist[A] becomes 3 and prev[A] becomes B. The old estimate was "relaxed" to a better one.

---

## 3. The algorithm

1. Set dist[source] = 0 and dist of every other vertex = ∞. Nothing is finalised yet.
2. Repeat until every vertex is finalised:
   - pick the **unfinalised vertex with the smallest dist**; call it u, and **finalise** it (its distance will never change again);
   - **relax** every edge leaving u to an unfinalised vertex.

**Why picking the smallest is safe:** when u has the smallest tentative distance, any other route to u would have to pass through some other unfinalised vertex, whose distance is already at least as large. With no negative edges, adding more edges can only make that route longer, so dist[u] is final. (This is exactly the step that breaks when negative edges exist; see section 6.)

Dijkstra is a **greedy** algorithm: it always commits to the closest vertex.

---

## 4. Worked example

Six vertices; S is Head Office, T is the farthest branch. Directed edges (delay in ms):

| Edge | Weight | Edge | Weight |
|---|---|---|---|
| S → A | 4 | B → D | 10 |
| S → B | 2 | A → C | 5 |
| B → A | 1 | C → D | 2 |
| B → C | 8 | C → T | 6 |
| | | D → T | 2 |

```
         4            5            6
    S ───────> A ───────> C ───────────> T
    │        ↗          ↗ │            ↗
   2│      1/        8/   │2         2/
    v     /        /      v         /
    B ─────────────────10──────> D ─┘
```

(The edge list is the exact graph; the drawing is a guide. B has three outgoing edges: to A, to C and to D.)

### Distance table

Each row shows the state **after** finalising the vertex in the "Pick" column and relaxing its edges. A **bold** value changed in that row. ✔ marks a finalised vertex.

| Step | Pick (smallest unfinalised) | Finalised set | S | A | B | C | D | T | Relaxations that improved |
|---|---|---|---|---|---|---|---|---|---|
| 0 | — | { } | 0 | ∞ | ∞ | ∞ | ∞ | ∞ | start |
| 1 | S (0) | {S} | 0 ✔ | **4** | **2** | ∞ | ∞ | ∞ | S→A: 0+4; S→B: 0+2 |
| 2 | B (2) | {S, B} | 0 ✔ | **3** | 2 ✔ | **10** | **12** | ∞ | B→A: 2+1 = 3 < 4; B→C: 2+8; B→D: 2+10 |
| 3 | A (3) | {S, B, A} | 0 ✔ | 3 ✔ | 2 ✔ | **8** | 12 | ∞ | A→C: 3+5 = 8 < 10 |
| 4 | C (8) | {S, B, A, C} | 0 ✔ | 3 ✔ | 2 ✔ | 8 ✔ | **10** | **14** | C→D: 8+2 = 10 < 12; C→T: 8+6 |
| 5 | D (10) | {S, B, A, C, D} | 0 ✔ | 3 ✔ | 2 ✔ | 8 ✔ | 10 ✔ | **12** | D→T: 10+2 = 12 < 14 |
| 6 | T (12) | all | 0 ✔ | 3 ✔ | 2 ✔ | 8 ✔ | 10 ✔ | 12 ✔ | none |

Notice how estimates keep improving: A went 4 → 3, C went 10 → 8, D went 12 → 10, and T went 14 → 12.

### Final distances and the "previous" table

| Vertex | S | A | B | C | D | T |
|---|---|---|---|---|---|---|
| dist | 0 | 3 | 2 | 8 | 10 | 12 |
| prev | — | B | S | A | C | D |

### Rebuilding the path to T

Follow prev backwards from T until you reach S, then reverse:

T ← D ← C ← A ← B ← S

**Shortest path S → B → A → C → D → T, length 2 + 1 + 5 + 2 + 2 = 12 ms.**

The direct-looking route S → A → C → T costs 4 + 5 + 6 = 15, so the longer-looking route with more links is faster.

---

## 5. Complexity

| Implementation | Time | Best for |
|---|---|---|
| Array (scan all vertices to find the smallest each time) | **O(V²)** | Dense graphs, small exams by hand |
| Binary heap (priority queue) with adjacency lists | **O((V + E) log V)** | Sparse graphs (most real networks) |

Example: 1,000 branches and 3,000 links. The array version does about 1,000,000 steps; the heap version about (1,000 + 3,000) × 10 = 40,000.

---

## 6. Why Dijkstra fails with negative edges

### What happens

Dijkstra finalises a vertex as soon as it is the closest, assuming no later path can be shorter. A negative edge breaks that assumption: a path that looks longer at first can become shorter after a negative edge.

**Counterexample** (directed): A → B weight 2, A → C weight 3, C → B weight **−2**. Source A.

```
        2
   A ───────> B
   │          ^
  3│          │ −2
   v          │
   C ─────────┘
```

| Step | Pick | dist A | dist B | dist C |
|---|---|---|---|---|
| 1 | A (0) | 0 ✔ | 2 | 3 |
| 2 | B (2) | 0 ✔ | **2 ✔ (finalised)** | 3 |
| 3 | C (3) | 0 ✔ | 2 ✔ | 3 ✔ |

At step 3, the edge C → B offers 3 + (−2) = **1**, which is shorter than 2, but B is already finalised, so Dijkstra never updates it. **Dijkstra says dist[B] = 2; the true shortest distance is 1 (A → C → B).**

For graphs with negative edges, use **Bellman-Ford** (see [Bellman-Ford](08-bellman-ford.md)), which relaxes every edge V − 1 times and can also detect a negative cycle.

---

## 7. Dijkstra vs Bellman-Ford vs Floyd-Warshall

| Point | Dijkstra | Bellman-Ford | Floyd-Warshall |
|---|---|---|---|
| Finds | Shortest paths from **one source** | Shortest paths from **one source** | Shortest paths between **all pairs** |
| Negative edges | **Not allowed** | Allowed | Allowed |
| Detects a negative cycle | No | **Yes** (a V-th round still improves something) | Yes (a negative value on the diagonal) |
| Method | Greedy: finalise the closest vertex | Relax all edges V − 1 times | Dynamic programming over intermediate vertices |
| Time | O(V²) or O((V + E) log V) | O(V × E) | O(V³) |
| Use when | Non-negative weights, one source: routing, maps | Negative weights possible, e.g. some cost models | Small graphs where all pairs are needed |

Routing protocols use the same ideas: **OSPF** (link-state) runs Dijkstra; **RIP** (distance-vector) is based on Bellman-Ford.

---

## 8. How to write the answer in the exam

1. Redraw the graph and write the edge list with weights; state the source.
2. Write the starting row: source 0, all others ∞.
3. Make the distance table: one row per step, with the picked vertex, the finalised set, every vertex's current distance, and which relaxations improved. Mark finalised values with ✔.
4. Write the final dist and prev table.
5. Rebuild the asked path by following prev backwards, and add up the weights to check.
6. Close with one line: "Dijkstra is greedy, O(V²) with an array; it needs non-negative weights."

---

## Practice problems

1. **Undirected** graph with vertices 1 to 6 and edges 1–2 5, 1–3 8, 1–6 12, 2–3 2, 2–4 9, 3–4 6, 3–6 3, 4–5 4, 6–5 10. Run Dijkstra from 1 with a full distance table. Give the shortest path to 5.
2. **Directed** graph: A→B 10, A→C 3, C→B 4, B→D 2, C→D 8, C→E 2, D→E 7, E→D 9. Run Dijkstra from A. Give the dist and prev tables and the path to D.
3. In the worked example of section 4, the link **B → A breaks** (remove that edge). Recompute the shortest distances from S. Which vertices get a longer distance, and what is the new path to T?
4. Short answers:
   (a) Why can Dijkstra not be used on a graph with negative edge weights?
   (b) Which algorithm finds shortest paths between every pair of branches in a small network?
   (c) For a sparse graph with 1,000 vertices, which implementation of Dijkstra would you choose, and why?

<details>
<summary>Answers</summary>

**1.**

| Step | Pick | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| 0 | — | 0 | ∞ | ∞ | ∞ | ∞ | ∞ |
| 1 | 1 (0) | 0 ✔ | **5** | **8** | ∞ | ∞ | **12** |
| 2 | 2 (5) | ✔ | 5 ✔ | **7** | **14** | ∞ | 12 |
| 3 | 3 (7) | ✔ | ✔ | 7 ✔ | **13** | ∞ | **10** |
| 4 | 6 (10) | ✔ | ✔ | ✔ | 13 | **20** | 10 ✔ |
| 5 | 4 (13) | ✔ | ✔ | ✔ | 13 ✔ | **17** | ✔ |
| 6 | 5 (17) | ✔ | ✔ | ✔ | ✔ | 17 ✔ | ✔ |

Final: dist 2 = 5, 3 = 7, 4 = 13, 5 = 17, 6 = 10. prev: 2 ← 1, 3 ← 2, 4 ← 3, 5 ← 4, 6 ← 3.
Path to 5: **1 → 2 → 3 → 4 → 5**, length 5 + 2 + 6 + 4 = **17**. (The route through 6 costs 10 + 10 = 20.)

**2.**

| Step | Pick | A | B | C | D | E |
|---|---|---|---|---|---|---|
| 0 | — | 0 | ∞ | ∞ | ∞ | ∞ |
| 1 | A (0) | 0 ✔ | **10** | **3** | ∞ | ∞ |
| 2 | C (3) | ✔ | **7** | 3 ✔ | **11** | **5** |
| 3 | E (5) | ✔ | 7 | ✔ | 11 (E→D gives 14, no change) | 5 ✔ |
| 4 | B (7) | ✔ | 7 ✔ | ✔ | **9** | ✔ |
| 5 | D (9) | ✔ | ✔ | ✔ | 9 ✔ | ✔ |

dist: A 0, B 7, C 3, D 9, E 5. prev: B ← C, C ← A, D ← B, E ← C.
Path to D: **A → C → B → D**, length 3 + 4 + 2 = **9**.

**3.** Without B → A:

| Step | Pick | S | A | B | C | D | T |
|---|---|---|---|---|---|---|---|
| 1 | S (0) | 0 ✔ | 4 | 2 | ∞ | ∞ | ∞ |
| 2 | B (2) | ✔ | 4 | 2 ✔ | 10 | 12 | ∞ |
| 3 | A (4) | ✔ | 4 ✔ | ✔ | **9** | 12 | ∞ |
| 4 | C (9) | ✔ | ✔ | ✔ | 9 ✔ | **11** | **15** |
| 5 | D (11) | ✔ | ✔ | ✔ | ✔ | 11 ✔ | **13** |
| 6 | T (13) | ✔ | ✔ | ✔ | ✔ | ✔ | 13 ✔ |

New distances: A 4, B 2, C 9, D 11, T 13. A, C, D and T are each **1 ms longer** (B stays 2). New path to T: **S → A → C → D → T** = 4 + 5 + 2 + 2 = **13**.

**4.** (a) Dijkstra finalises the closest vertex and never revisits it; a negative edge found later can make a shorter path to an already-finalised vertex, so the answer can be wrong (section 6). (b) **Floyd-Warshall** (O(V³), fine for a small network); or run Dijkstra from every vertex if all weights are non-negative. (c) The **binary-heap (priority queue)** version with adjacency lists: O((V + E) log V) is far less than O(V²) = 1,000,000 when E is small.

</details>
