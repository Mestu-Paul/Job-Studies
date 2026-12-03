# Data Structures & Algorithms — MCQ Set 03: Graphs, shortest paths, MST, SCC & AI search

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** What is the maximum number of edges in a simple undirected graph with 10 vertices?
- a) 90
- b) 45
- c) 100
- d) 55

**2.** A tree has 25 vertices. How many edges does it have?
- a) 25
- b) 26
- c) 24
- d) 50

**3.** What is the maximum number of edges in a simple directed graph (no self-loops, no parallel edges) with 6 vertices?
- a) 15
- b) 36
- c) 12
- d) 30

**4.** An iterative (non-recursive) depth-first search is implemented with a:
- a) Queue
- b) Priority queue
- c) Stack
- d) Hash table

**5.** In an unweighted graph, which traversal finds a path with the fewest edges from the source to every reachable vertex?
- a) Breadth-first search
- b) Depth-first search
- c) Inorder traversal
- d) Postorder traversal

**6.** Dijkstra's algorithm may give wrong shortest-path results when the graph has:
- a) negative edge weights
- b) cycles
- c) undirected edges
- d) more than one connected component

**7.** What is the time complexity of the Bellman-Ford algorithm on a graph with V vertices and E edges?
- a) O(V + E)
- b) O(VE)
- c) O(V²)
- d) O(E log V)

**8.** A directed weighted graph has the edges below. What is the length of the shortest path from A to D?

```
A -> B : 4
A -> C : 1
C -> B : 2
B -> D : 1
C -> D : 5
```

- a) 5
- b) 6
- c) 4
- d) 3

**9.** Kruskal's algorithm checks whether adding an edge would form a cycle by using a:
- a) Stack
- b) Queue
- c) BFS tree
- d) Disjoint-set (union-find) structure

**10.** An undirected graph on vertices A, B, C, D has these edge weights. What is the total weight of its minimum spanning tree?

```
A-B : 1    B-C : 2    C-D : 3
A-D : 4    A-C : 5    B-D : 6
```

- a) 6
- b) 7
- c) 10
- d) 8

**11.** A minimum spanning tree of a connected graph with 12 vertices contains how many edges?
- a) 12
- b) 66
- c) 10
- d) 11

**12.** Which statement about Prim's and Kruskal's algorithms is true?
- a) Prim's algorithm may hold several disconnected trees midway
- b) Kruskal's algorithm sorts the edges and may hold a forest of several trees midway
- c) Both algorithms fail if any edge weight is negative
- d) Kruskal's algorithm must start from vertex 0

**13.** Which algorithm finds the strongly connected components of a directed graph?
- a) Prim's algorithm
- b) Dijkstra's algorithm
- c) Kruskal's algorithm
- d) Kosaraju's algorithm

**14.** How does Kosaraju's algorithm work?
- a) Two DFS passes: the second runs on the reversed (transposed) graph in decreasing finish-time order
- b) One BFS pass from every vertex
- c) Sorting edges by weight and adding them one by one
- d) Relaxing every edge V − 1 times

**15.** A topological ordering exists only for a:
- a) complete graph
- b) directed acyclic graph (DAG)
- c) undirected tree
- d) directed graph containing a cycle

**16.** A DAG has the edges A→B, A→C, B→D, C→D, D→E. Which of the following is a valid topological order?
- a) A B D C E
- b) B A C D E
- c) A C B D E
- d) A B C E D

**17.** An undirected graph has 12 edges. What is the sum of the degrees of all its vertices?
- a) 12
- b) 6
- c) 24
- d) 144

**18.** For a large sparse graph (E much smaller than V²), which representation uses the least memory?
- a) Adjacency matrix
- b) Incidence matrix
- c) V × V boolean array
- d) Adjacency list

**19.** The Floyd-Warshall algorithm computes:
- a) a minimum spanning tree
- b) single-source shortest paths with negative-cycle detection
- c) a topological order
- d) shortest paths between all pairs of vertices

**20.** What is the time complexity of BFS on a graph stored as adjacency lists?
- a) O(V²) always
- b) O(V + E)
- c) O(VE)
- d) O(E log V)

**21.** How is a cycle detected in a directed graph using DFS?
- a) A back edge to a vertex still on the current recursion stack is found
- b) A cross edge between two finished vertices is found
- c) The graph has more edges than vertices
- d) Some vertex has in-degree zero

**22.** A connected undirected graph with n vertices (n ≥ 3) has exactly n − 1 edges. The graph must be a:
- a) complete graph
- b) graph containing exactly one cycle
- c) tree
- d) disconnected forest

**23.** An undirected graph has edges A–B, A–C, B–D, C–D, C–E, D–F, E–F. A DFS starts at A and always visits unvisited neighbours in alphabetical order. What is the visiting order?
- a) A B C D E F
- b) A B D F E C
- c) A C E F D B
- d) A B D C E F

**24.** In A* search, nodes are expanded in increasing order of:
- a) f(n) = g(n) + h(n)
- b) g(n) only
- c) h(n) only
- d) g(n) × h(n)

**25.** A* tree search is guaranteed to return an optimal path when its heuristic h(n):
- a) sometimes overestimates the true remaining cost
- b) never overestimates the true remaining cost
- c) is always larger than the true remaining cost
- d) is chosen randomly at each step

**26.** What is the main practical drawback of breadth-first search in large AI state spaces?
- a) It is not complete
- b) It needs a heuristic function
- c) It cannot find the shallowest goal
- d) Its memory use grows exponentially with depth

**27.** A known weakness of hill-climbing search is that it:
- a) needs exponential memory
- b) requires the complete game tree
- c) can stop at a local maximum that is not the global best
- d) always backtracks to the start state

**28.** Alpha-beta pruning applied to minimax:
- a) reduces the number of nodes evaluated without changing the minimax decision
- b) changes the value chosen at the root
- c) works only for one-player games
- d) replaces the evaluation function with random values

**29.** Greedy best-first search expands the node with the lowest:
- a) g(n)
- b) g(n) + h(n)
- c) h(n)
- d) depth

**30.** Uniform-cost search always expands the node with the lowest:
- a) h(n)
- b) path cost g(n)
- c) depth
- d) number of children

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | n(n − 1)/2 = 10 × 9 / 2 = 45. |
| 2 | c | A tree with V vertices has V − 1 = 24 edges. |
| 3 | d | Directed: n(n − 1) = 6 × 5 = 30 (each ordered pair once). |
| 4 | c | DFS = LIFO = stack; BFS uses a queue. |
| 5 | a | BFS explores level by level, so the first time a vertex is reached is via the fewest edges. |
| 6 | a | Dijkstra finalises a vertex once; a later negative edge could have made it cheaper. Use Bellman-Ford. |
| 7 | b | V − 1 rounds, each relaxing all E edges. |
| 8 | c | A→C→B→D = 1 + 2 + 1 = 4. Others: A→B→D = 5, A→C→D = 6. |
| 9 | d | Union-find tells whether both endpoints are already in the same component. |
| 10 | a | Kruskal: take A-B (1), B-C (2), C-D (3) — no cycle, all 4 vertices joined → 6. |
| 11 | d | Any spanning tree on V vertices has V − 1 = 11 edges. |
| 12 | b | Kruskal picks globally cheapest safe edges (forest). Prim grows one tree. MSTs work with negative weights. |
| 13 | d | Kosaraju (and Tarjan) find SCCs; Prim/Kruskal = MST, Dijkstra = shortest paths. |
| 14 | a | DFS 1 records finish times; DFS 2 on the transpose, in decreasing finish time, peels off one SCC per tree. |
| 15 | b | A cycle makes a linear order impossible. |
| 16 | c | A before B and C; B and C before D; D before E. a has D before C, b has B before A, d has E before D. |
| 17 | c | Sum of degrees = 2E = 24 (handshaking lemma). |
| 18 | d | Adjacency list uses O(V + E) space; matrices use O(V²). |
| 19 | d | Floyd-Warshall: all-pairs shortest paths by DP in O(V³). Option b describes Bellman-Ford. |
| 20 | b | Each vertex enqueued once, each adjacency list scanned once. |
| 21 | a | An edge back to an ancestor on the current DFS path closes a cycle. |
| 22 | c | Connected + n − 1 edges ⇒ acyclic ⇒ tree. A complete graph with n ≥ 3 has more edges. |
| 23 | d | A → B → D; D's neighbours B (visited), C → visit C; C → E; E → F. Order A B D C E F. Option a is the BFS order. |
| 24 | a | g = cost so far, h = estimated cost to goal. |
| 25 | b | Admissible heuristic (never overestimates) ⇒ A* tree search is optimal. |
| 26 | d | BFS stores the whole frontier: O(bᵈ) memory. It is complete. |
| 27 | c | It only moves to a better neighbour, so it gets stuck on local maxima, plateaus and ridges. |
| 28 | a | Pruned branches cannot influence the result; the decision equals plain minimax. |
| 29 | c | Greedy best-first uses only the heuristic h(n). |
| 30 | b | UCS orders by g(n); it is optimal for non-negative step costs. |

</details>
