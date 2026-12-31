# Graphs, BFS and DFS (written-exam focus)

Written exams ask graphs as **procedures shown step by step**: draw the adjacency matrix and adjacency list of a graph, then write the **BFS and DFS order** from a given vertex with the queue or stack at every step, and compare the two. This note explains the terms, works one 8-vertex example in full, and ends with practice problems.

---

## 1. Graph terms

### What happens

A **graph** is a set of points joined by lines. The points are **vertices** (or nodes) and the lines are **edges**. A bank's branch network is a graph: each branch is a vertex, and each network link between two branches is an edge.

| Term | Meaning | Example |
|---|---|---|
| Vertex (node) | A point | A branch |
| Edge | A line joining two vertices | A link between two branches |
| Undirected graph | Edges work both ways: A–B means A to B and B to A | A two-way network link |
| Directed graph (digraph) | Each edge has a direction: A → B does not mean B → A | "Task A must finish before task B" |
| Weighted graph | Each edge has a number (cost, distance, time) | Link cost or cable length |
| Adjacent | Two vertices joined by an edge | A and B are adjacent |
| Degree | Number of edges at a vertex (undirected) | deg(A) = 3 below |
| In-degree / out-degree | Edges coming in / going out (directed) | |
| Path | A sequence of vertices joined by edges | A → B → E → H |
| Cycle | A path that starts and ends at the same vertex, without repeating edges | A → B → E → C → A |
| Connected | Every vertex can reach every other vertex | |
| Tree | A connected graph with no cycle; it has exactly V − 1 edges | |

### Key points

- V = number of vertices, E = number of edges.
- **Handshake rule:** sum of all degrees = 2E (each edge adds 1 to the degree of both ends).
- Maximum edges in an undirected simple graph: V(V − 1)/2; in a directed one: V(V − 1).
- A graph with E close to the maximum is **dense**; with E close to V it is **sparse**.

---

## 2. The example graph used in this note

Eight branches, A to H, with 10 two-way links:

**Edges:** A–B, A–C, A–D, B–E, C–E, C–F, D–G, E–H, F–H, G–H

```
            A
          / | \
         B  C  D
         | / \  \
         |/   \  \
         E     F  G
          \    |  /
           \   | /
            \  |/
               H
```

Degrees: A 3, B 2, C 3, D 2, E 3, F 2, G 2, H 3. Sum = 20 = 2 × 10 edges, as the handshake rule says.

---

## 3. Storing a graph: adjacency matrix and adjacency list

### What happens

A program cannot "see" a drawing. It needs the edges in memory, and there are two standard ways.

**Adjacency matrix:** a V × V table. Cell [i][j] = 1 if there is an edge between i and j, otherwise 0. (In a weighted graph, put the weight instead of 1.) For an undirected graph the matrix is **symmetric**: [i][j] = [j][i].

|   | A | B | C | D | E | F | G | H |
|---|---|---|---|---|---|---|---|---|
| **A** | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| **B** | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| **C** | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 |
| **D** | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 |
| **E** | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 |
| **F** | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| **G** | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| **H** | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 |

The number of 1s in a row is the degree of that vertex.

**Adjacency list:** for each vertex, a list of its neighbours.

```
A → B → C → D
B → A → E
C → A → E → F
D → A → G
E → B → C → H
F → C → H
G → D → H
H → E → F → G
```

Each undirected edge appears **twice** (A–B is in A's list and in B's list), so the lists hold 2E = 20 entries in total.

### Key points

| Point | Adjacency matrix | Adjacency list |
|---|---|---|
| Space | O(V²), always | O(V + E) |
| Is there an edge i–j? | O(1): read one cell | O(degree of i): scan the list |
| List all neighbours of i | O(V): scan the whole row | O(degree of i) |
| Best for | Dense graphs, quick edge checks | Sparse graphs (most real networks) |
| Example: 1,000 branches, 3,000 links | 1,000,000 cells | about 7,000 entries |

---

## 4. Breadth-first search (BFS)

### What happens

BFS explores the graph **level by level**, like a ripple spreading out from a stone dropped in water. First it visits the start vertex, then **all** vertices one edge away, then all vertices two edges away, and so on.

To remember "who is next", BFS uses a **queue** (FIFO): vertices are visited in the order they were discovered.

**Algorithm:**
1. Mark the start vertex visited and put it in the queue.
2. While the queue is not empty:
   - remove the front vertex u and output it;
   - for each neighbour v of u (in **alphabetical order**, the tie rule used in this note), if v is not visited, mark it visited and add it to the rear of the queue.

Mark a vertex **when it enters the queue**, not when it leaves. Otherwise the same vertex can enter the queue twice.

### Worked example: BFS from A

| Step | Remove from queue | Unvisited neighbours added | Queue after (front → rear) | Output so far |
|---|---|---|---|---|
| 0 | — | start: A | A | |
| 1 | A | B, C, D | B C D | A |
| 2 | B | E (A is visited) | C D E | A B |
| 3 | C | F (A, E are visited) | D E F | A B C |
| 4 | D | G | E F G | A B C D |
| 5 | E | H (B, C are visited) | F G H | A B C D E |
| 6 | F | none (C, H are visited) | G H | A B C D E F |
| 7 | G | none | H | A B C D E F G |
| 8 | H | none | empty | A B C D E F G H |

**BFS order: A B C D E F G H**

**BFS tree** (the edge used to discover each vertex):

```
Level 0:            A
                 /  |  \
Level 1:        B   C   D
                |   |   |
Level 2:        E   F   G
                |
Level 3:        H
```

Tree edges: A–B, A–C, A–D, B–E, C–F, D–G, E–H. The level of each vertex is its **fewest number of edges from A**: H is 3 links away from A.

### Key points

- Data structure: **queue**.
- Visits vertices in order of distance (in edges) from the start.
- Gives the **shortest path in an unweighted graph** (fewest hops). Follow the tree edges back from the target: H ← E ← B ← A, so the route is A → B → E → H.
- Time O(V + E) with an adjacency list; O(V²) with a matrix.

---

## 5. Depth-first search (DFS)

### What happens

DFS goes **as deep as possible** along one path before backing up. At each vertex it takes the first unvisited neighbour and keeps going; when a vertex has no unvisited neighbour left, it **backtracks** to the previous vertex and tries its next neighbour. It explores like someone in a maze who keeps going forward and turns back only at a dead end.

DFS uses a **stack**: either the program's call stack (recursion) or an explicit stack.

**Recursive algorithm:**

```
DFS(u):
    mark u visited; output u
    for each neighbour v of u (alphabetical order):
        if v is not visited:
            DFS(v)
```

### Worked example: DFS from A

The "stack" column is the chain of calls still open (bottom → top).

| Step | At vertex | Its neighbours (alphabetical) | Action | Stack after | Output so far |
|---|---|---|---|---|---|
| 1 | A | B, C, D | visit A, go to B | A | A |
| 2 | B | A, E | A visited → go to E | A B | A B |
| 3 | E | B, C, H | B visited → go to C | A B E | A B E |
| 4 | C | A, E, F | A, E visited → go to F | A B E C | A B E C |
| 5 | F | C, H | C visited → go to H | A B E C F | A B E C F |
| 6 | H | E, F, G | E, F visited → go to G | A B E C F H | A B E C F H |
| 7 | G | D, H | go to D | A B E C F H G | A B E C F H G |
| 8 | D | A, G | both visited → dead end | A B E C F H G D | A B E C F H G D |
| 9 | | | backtrack: D, G, H, F, C, E, B, A all have no unvisited neighbours left | empty | |

**DFS order: A B E C F H G D**

**DFS tree:** A–B, B–E, E–C, C–F, F–H, H–G, G–D. Here it is one long chain, because each vertex always had an unvisited neighbour until the very end.

The three edges **not** in the tree (A–C, A–D, E–H) are **back edges**: each one leads to a vertex that is already visited and is not the parent. In an undirected graph, finding a back edge means the graph has a **cycle**. For example, A–C closes the cycle A → B → E → C → A.

**With an explicit stack** (no recursion): push A. Repeatedly pop a vertex; if it is not visited, visit it and push its unvisited neighbours in **reverse** alphabetical order (so the smallest is on top and is popped first). Skip any popped vertex that is already visited. This gives the same order A B E C F H G D.

### Key points

- Data structure: **stack** (or recursion).
- Goes deep first, then backtracks.
- Does **not** give shortest paths.
- Uses: cycle detection, topological sort, finding connected components, maze and puzzle solving, path existence.
- Time O(V + E) with an adjacency list; O(V²) with a matrix.

---

## 6. BFS vs DFS

| Point | BFS | DFS |
|---|---|---|
| Strategy | Level by level, nearest first | One path as deep as possible, then backtrack |
| Data structure | Queue (FIFO) | Stack (LIFO) or recursion |
| Order on our graph from A | A B C D E F G H | A B E C F H G D |
| Shortest path (unweighted) | **Yes**, fewest edges | No |
| Memory | Can be large: a whole level sits in the queue | Proportional to the depth of the path |
| Tree shape | Wide and shallow | Long and deep |
| Typical uses | Fewest-hop route, finding all nodes within k hops, web crawlers by level, social "friends of friends" | Cycle detection, topological sort, mazes, connected components |
| Time | O(V + E) | O(V + E) |

**Bank example:** to find the route with the fewest network hops from Head Office to a branch, use **BFS**. To check whether the branch network has any loop (a redundant link), use **DFS** and look for a back edge.

---

## 7. Topological sort (brief)

In a **directed acyclic graph** (DAG), a topological order lists the vertices so that every edge goes from an earlier vertex to a later one: every task comes after the tasks it depends on.

Example, a loan process:

```
Apply ──> Verify KYC ──> Approve ──> Disburse
   \                      ^
    └──> Credit check ────┘
```

One valid order: **Apply, Credit check, Verify KYC, Approve, Disburse**.

Two ways to get it:
- **Kahn's method (BFS-like):** repeatedly output a vertex with in-degree 0 and delete its outgoing edges.
- **DFS method:** run DFS; when a vertex finishes (all its neighbours done), push it on a stack. The final stack, read from top to bottom, is the order.

If the graph has a cycle, no topological order exists.

---

## 8. How to write the answer in the exam

1. Draw the graph and write the **tie rule** you use: "neighbours are visited in alphabetical order".
2. For BFS: a table with the vertex removed, the vertices added, and the **queue after each step**.
3. For DFS: a table with the current vertex, the action (go to / backtrack) and the **stack after each step**.
4. Write the final order on its own line, and draw the BFS or DFS tree.
5. Close with one line: "BFS uses a queue and gives the fewest-edge path; DFS uses a stack; both are O(V + E)."

If the question does not give a tie rule, any order of neighbours is correct as long as you state it and follow it.

---

## Practice problems

1. Graph with vertices 1 to 6 and edges 1–2, 1–3, 2–4, 2–5, 3–5, 4–6, 5–6. Write BFS and DFS from 1 (smaller number first), with the queue/stack at each step.
2. For the example graph in section 2, write the BFS and DFS orders starting from **E** (alphabetical tie rule).
3. For the graph in problem 1, draw the adjacency matrix and the adjacency list, give each vertex's degree, and check the handshake rule.
4. Using the BFS from A in section 4, what is the fewest-hop route from A to G? From A to H? How many links does each use?
5. Which traversal would you use, and why?
   (a) the route with the fewest hops between two branches;
   (b) checking whether the branch network contains a loop;
   (c) listing every branch within 2 hops of Head Office;
   (d) ordering software modules so each is built after the modules it depends on.

<details>
<summary>Answers</summary>

**1.** Adjacency (sorted): 1: 2, 3 · 2: 1, 4, 5 · 3: 1, 5 · 4: 2, 6 · 5: 2, 3, 6 · 6: 4, 5.

BFS from 1:

| Remove | Added | Queue after |
|---|---|---|
| 1 | 2, 3 | 2 3 |
| 2 | 4, 5 | 3 4 5 |
| 3 | none (5 already visited) | 4 5 |
| 4 | 6 | 5 6 |
| 5 | none | 6 |
| 6 | none | empty |

**BFS: 1 2 3 4 5 6.**

DFS from 1: 1 → 2 → 4 → 6 → 5 (6's neighbours: 4 visited, 5 not) → 3 (5's neighbours: 2, 3, 6; 3 is unvisited) → backtrack all the way.
**DFS: 1 2 4 6 5 3.**

**2.** BFS from E: E's neighbours B, C, H → then A (from B), F (from C), G (from H), D (from A).
**BFS: E B C H A F G D.**
DFS from E: E → B → A → C → F → H → G → D.
**DFS: E B A C F H G D.**

**3.**

|   | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| **1** | 0 | 1 | 1 | 0 | 0 | 0 |
| **2** | 1 | 0 | 0 | 1 | 1 | 0 |
| **3** | 1 | 0 | 0 | 0 | 1 | 0 |
| **4** | 0 | 1 | 0 | 0 | 0 | 1 |
| **5** | 0 | 1 | 1 | 0 | 0 | 1 |
| **6** | 0 | 0 | 0 | 1 | 1 | 0 |

Degrees: 1 → 2, 2 → 3, 3 → 2, 4 → 2, 5 → 3, 6 → 2. Sum = 14 = 2 × 7 edges. ✔

**4.** G was discovered from D, and D from A: **A → D → G**, 2 links. H was discovered from E, E from B, B from A: **A → B → E → H**, 3 links. (Other 3-link routes to H exist, such as A → C → F → H; BFS returns the one its tie rule finds first.)

**5.** (a) **BFS**: it reaches vertices in order of hop count, so the first time it reaches the target is the fewest-hop route.
(b) **DFS**: a back edge (an edge to a visited vertex that is not the parent) shows a cycle. (BFS can also detect it.)
(c) **BFS**: stop after level 2.
(d) **Topological sort**, using DFS finishing order or Kahn's method.

</details>
