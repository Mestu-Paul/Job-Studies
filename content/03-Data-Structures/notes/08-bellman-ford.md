# Bellman-Ford (short note, from zero)

**What it does:** finds the shortest distance from **one source** to every node, even when some edges are **negative**. It can also tell you that a negative cycle exists.

**The one sentence to remember:** *relax every edge, V − 1 times.*

---

## 1. The idea

**Relax an edge u → v** means asking one question: "Is it cheaper to reach v by going through u?"

```
if dist[u] + weight < dist[v]
    dist[v] = dist[u] + weight
```

Dijkstra carefully chooses which node comes next. Bellman-Ford chooses nothing. It relaxes **all** edges, then all of them again, until V − 1 rounds are done.

**Why V − 1 rounds?** A shortest path never visits a node twice, so it has at most **V − 1 edges**. Each round makes at least one more edge of that path correct.

---

## 2. Worked example

```
  A ---4---> B ---2---> D
  |          ^
  5          |
  |         −3
  v          |
  C ---------+
```

Source A. V = 4, so **3 rounds**. I relax the edges in this order: B→D, C→B, A→B, A→C.

| Round | What improves | A | B | C | D |
|---|---|---|---|---|---|
| Start | | 0 | ∞ | ∞ | ∞ |
| 1 | A→B: 4. A→C: 5 | 0 | 4 | 5 | ∞ |
| 2 | B→D: 4 + 2 = 6. C→B: 5 − 3 = **2** | 0 | 2 | 5 | 6 |
| 3 | B→D: 2 + 2 = **4** | 0 | 2 | 5 | 4 |

**Answer:** A 0, B 2, C 5, D 4. The path to D is A → C → B → D.

- In round 1, B→D and C→B do nothing, because B and C are still ∞ at that moment.
- That path has 3 edges, and it needed all 3 rounds. I chose a bad edge order to show this. With the order A→C, A→B, C→B, B→D, one round is enough. **The final answer is the same for any order.**
- If a round changes nothing, you may stop early.

**In the exam:** write the edge order first, then this table.

---

## 3. Why not Dijkstra?

Dijkstra **fixes** the nearest node and never changes it again. Here it fixes B = 4 first. Later it finds C = 5 and the edge C→B of −3, but B is already closed.

| | B | D |
|---|---|---|
| Dijkstra | 4 ✗ | 6 ✗ |
| Bellman-Ford | **2** | **4** |

Dijkstra assumes that a longer path can never become cheaper. A negative edge breaks that.

---

## 4. Negative cycle

A **negative cycle** is a loop whose total weight is below 0. Each trip around it makes the path cheaper, so no shortest path exists.

**The check:** after V − 1 rounds, relax all edges **once more**. If anything still improves, a negative cycle can be reached from the source.

Add the edge D→C with weight −1 to the example. The loop C → B → D → C costs −3 + 2 − 1 = **−2**.

- After round 3: A 0, B 2, C 3, D 4.
- Round 4: C→B gives 3 − 3 = 0, which is less than 2. It still improves → **negative cycle**.

**Do not mix these up:** a negative *edge* is fine. Only a negative *cycle* is a problem. In an undirected graph one negative edge is already a negative cycle, because you can go back and forth on it.

---

## 5. Algorithm

```
BELLMAN-FORD(V, E, source)
    for each vertex v
        dist[v] = infinity
    dist[source] = 0

    repeat V - 1 times
        for each edge (u, v, weight)
            if dist[u] is not infinity and dist[u] + weight < dist[v]
                dist[v] = dist[u] + weight
                parent[v] = u

    for each edge (u, v, weight)
        if dist[u] is not infinity and dist[u] + weight < dist[v]
            report "negative cycle"
```

The main part in C:

```c
struct Edge { int from, to, weight; };

int bellmanFord(struct Edge edges[], int edgeCount, int vertexCount, int source, int dist[]) {
    for (int v = 0; v < vertexCount; v++)
        dist[v] = INT_MAX;
    dist[source] = 0;

    for (int round = 1; round <= vertexCount; round++) {
        int changed = 0;
        for (int i = 0; i < edgeCount; i++) {
            struct Edge e = edges[i];
            if (dist[e.from] != INT_MAX && dist[e.from] + e.weight < dist[e.to]) {
                dist[e.to] = dist[e.from] + e.weight;
                changed = 1;
            }
        }
        if (!changed)
            return 1;
    }
    return 0;
}
```

It returns 1 when the distances are final, and 0 when round V still changed something (negative cycle). It needs `#include <limits.h>` for `INT_MAX`.

**Time: O(V × E). Space: O(V).**

Your own snippet has no "is not infinity" test. That is fine for its job, finding a negative cycle anywhere in the graph. For shortest distances, keep the test.

---

## 6. Dijkstra and Bellman-Ford

| Point | Dijkstra | Bellman-Ford |
|---|---|---|
| Negative edges | No | **Yes** |
| Finds a negative cycle | No | **Yes** |
| Each step | Fixes the nearest node | Relaxes all edges |
| Method | Greedy | Dynamic programming |
| Time | O(E log V) with a heap | O(VE), slower |
| Network protocol | OSPF (link state) | RIP (distance vector) |

**Why routers can use it:** a router needs only its neighbours' distances, not the whole map. RIP works like this, with hop count as the cost.

### If they ask "Why Bellman-Ford when Dijkstra is faster?"

> Dijkstra fixes the nearest vertex permanently, so it can give wrong answers when an edge is negative. Bellman-Ford relaxes all edges V − 1 times, so it handles negative edges, and one more round detects a negative cycle. It also suits distributed routing such as RIP, where a node knows only its neighbours. The price is time: O(VE) instead of O(E log V).

Add the small A, B, C example from section 3 as proof.

---

## Practice

1. Source A. Relax in this order: A→B 6, A→C 4, C→B −1, B→D 2. Find the distances. After which round can you stop?
2. A cycle has weights 3, −4 and 2. Is it a negative cycle?
3. V = 6 and E = 9. How many times is an edge relaxed at most, without the final check?

<details>
<summary>Answers</summary>

**1.** Round 1: B = 6, C = 4, then B = 4 − 1 = 3, then D = 3 + 2 = 5. Round 2 changes nothing, so stop there. **A 0, B 3, C 4, D 5.**

**2.** No. 3 − 4 + 2 = **1**, which is above 0. It only contains a negative edge.

**3.** (6 − 1) × 9 = **45**. The check adds 9 more.

</details>

Back to the [algorithm recall sheet](06-algorithm-recall.md), entry 25.
