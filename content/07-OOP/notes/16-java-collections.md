# 16. Java Collections

## Understand first

The **Java Collections Framework** (`java.util`, Java 1.2) is a set of interfaces and classes for storing groups of objects: lists, sets, queues and maps.

### Hierarchy

```
Iterable
  └── Collection
        ├── List   → ArrayList, LinkedList, Vector → Stack
        ├── Set    → HashSet → LinkedHashSet
        │            SortedSet → TreeSet
        └── Queue  → PriorityQueue
                     Deque → ArrayDeque, LinkedList

Map (not a Collection) → HashMap → LinkedHashMap
                         SortedMap → TreeMap
                         Hashtable (legacy)
```

- **`Collection`** is the root **interface** for List, Set and Queue.
- **`Map` does not extend `Collection`**: it stores key–value pairs, not single elements.
- **`Collections`** (with an s) is a **utility class** of static methods: `sort()`, `reverse()`, `shuffle()`, `max()`, `synchronizedList()`, `unmodifiableList()`.
- `Arrays` is the utility class for arrays: `Arrays.sort()`, `Arrays.asList()` (fixed-size list).

### List: ordered, allows duplicates, index-based

| | ArrayList | LinkedList | Vector |
|---|---|---|---|
| Inside | Resizable **array** | **Doubly linked** list | Resizable array |
| `get(i)` | **O(1)** | O(n) | O(1) |
| Insert/delete in the middle | O(n) (shift elements) | O(1) once at the position (finding it is O(n)) | O(n) |
| Add at end | O(1) amortized | O(1) | O(1) amortized |
| Thread-safe | No | No | **Yes** (synchronized, legacy) |
| Growth | 1.5× (default capacity 10) | Node by node | 2× |
| Best for | Frequent reading by index | Frequent insert/remove at ends | Old code only |

`LinkedList` also implements `Deque`, so it works as a queue or stack. `Stack` (extends Vector) is legacy; use `ArrayDeque` for a stack.

### Set: no duplicates

| | HashSet | LinkedHashSet | TreeSet |
|---|---|---|---|
| Order | None | **Insertion** order | **Sorted** (natural or Comparator) |
| Inside | HashMap | Hash table + linked list | **Red-black tree** |
| add / contains | O(1) average | O(1) average | **O(log n)** |
| null | One null allowed | One null allowed | **No null** (NullPointerException) |

A Set decides "duplicate" with `equals()` and `hashCode()` (HashSet) or `compareTo()`/`compare()` (TreeSet). `add()` returns `false` for a duplicate.

### Map: key → value, unique keys

| | HashMap | LinkedHashMap | TreeMap | Hashtable |
|---|---|---|---|---|
| Order | None | Insertion (or access) order | Sorted by key | None |
| null | **One null key**, many null values | Same as HashMap | No null key | **No null key or value** |
| Thread-safe | No | No | No | **Yes** (legacy) |
| get / put | O(1) average | O(1) average | O(log n) | O(1) average |

- `put` with an existing key **replaces** the old value (and returns it).
- **How HashMap works:** an array of **buckets** (default capacity **16**). `hashCode()` of the key picks the bucket; `equals()` finds the key inside the bucket. Different keys in the same bucket = **collision**, stored as a linked list, which Java 8 turns into a **red-black tree** when a bucket gets more than 8 entries. When size exceeds capacity × **load factor 0.75**, the table **doubles** and entries are rehashed.
- `LinkedHashMap` in access order is the standard way to build an **LRU cache**.
- **`ConcurrentHashMap`** is the modern thread-safe map: locks small parts (bins), allows concurrent reads, allows no null keys or values. Prefer it to `Hashtable` and `Collections.synchronizedMap()`.

### Queue and Deque

- **`PriorityQueue`**: a **binary heap**; `poll()` removes the **smallest** element (natural order) first, or by a Comparator. Not FIFO.
- **`ArrayDeque`**: resizable double-ended queue; faster than `Stack` and `LinkedList` for stack/queue use.
- Queue methods: `offer`/`add` (insert), `poll`/`remove` (take head), `peek`/`element` (look at head). The first of each pair returns null/false on failure; the second throws an exception.

### Iterating

- **`Iterator`**: `hasNext()`, `next()`, `remove()`. Forward only, for any Collection.
- **`ListIterator`**: for lists; moves **both ways** (`hasPrevious()`, `previous()`), can `add` and `set`.
- The **for-each** loop uses an Iterator.
- **Fail-fast** iterators (ArrayList, HashMap, HashSet) throw **`ConcurrentModificationException`** if the collection is structurally changed during iteration, except through the iterator's own `remove()`.
- **Fail-safe / weakly consistent** iterators (`CopyOnWriteArrayList`, `ConcurrentHashMap`) do not throw; they work on a copy or a snapshot view.
- `Enumeration` is the legacy iterator of `Vector` and `Hashtable`.

```java
List<Integer> list = new ArrayList<>(List.of(1, 2, 3));
for (Integer n : list) {
    if (n == 1) list.remove(n);
}
```

This throws `ConcurrentModificationException` on the next `next()` call. Use `iterator.remove()` or `list.removeIf(n -> n == 1)`. (Odd case: removing the **second-to-last** element doesn't throw, because the loop's `hasNext()` check ends the loop first; the last element is then silently skipped.)

### Comparable vs Comparator

| | Comparable | Comparator |
|---|---|---|
| Package | `java.lang` | `java.util` |
| Method | `compareTo(T other)` | `compare(T a, T b)` |
| Where | Implemented **by the class itself** | A **separate** class or lambda |
| Orders | One **natural** order | **Many** orders |
| Used by | `Collections.sort(list)`, `TreeSet` | `Collections.sort(list, comp)`, `list.sort(comp)` |

```java
accounts.sort(Comparator.comparing(Account::getBalance).reversed());
```

Return value: negative = first is smaller, 0 = equal, positive = first is bigger.

### Immutable and fixed-size lists

- `List.of(1, 2, 3)` (Java 9): **immutable**; `add` or `set` throws `UnsupportedOperationException`; no nulls.
- `Arrays.asList(arr)`: **fixed size** backed by the array; `set` works, `add`/`remove` throw `UnsupportedOperationException`.
- `Collections.unmodifiableList(list)`: a read-only **view** of another list.

## Revision sheet

| Item | Remember |
|---|---|
| Root interface | `Collection` (Iterable above it) |
| Map a Collection? | **No** |
| `Collections` | Utility class (sort, reverse, synchronizedList) |
| List / Set / Map | Ordered with duplicates / no duplicates / unique keys |
| ArrayList vs LinkedList | Array, O(1) get / doubly linked, cheap insert at ends |
| Legacy synchronized | Vector, Stack, Hashtable |
| HashSet / LinkedHashSet / TreeSet | No order / insertion / sorted (red-black tree, no null) |
| HashMap null | One null key, many null values |
| Hashtable null | None |
| HashMap defaults | Capacity 16, load factor 0.75, doubles; tree bucket after 8 (Java 8) |
| Thread-safe map today | ConcurrentHashMap |
| PriorityQueue | Min-heap, not FIFO |
| Fail-fast | ConcurrentModificationException |
| Fail-safe | CopyOnWriteArrayList, ConcurrentHashMap |
| Comparable / Comparator | compareTo, natural, in class / compare, many, external |
| `List.of` / `Arrays.asList` | Immutable / fixed size |

## Self-check (without looking)

- [ ] Draw the collection hierarchy; where does Map sit?
- [ ] Collection vs Collections.
- [ ] ArrayList vs LinkedList: 4 differences.
- [ ] HashMap vs Hashtable vs ConcurrentHashMap.
- [ ] Explain how `HashMap.put` finds the bucket and handles collisions.
- [ ] Which Set keeps insertion order? Which keeps sorted order?
- [ ] What is a fail-fast iterator?
- [ ] Comparable vs Comparator.

## Practice

- [ ] MCQ: [set 4](../mcq-04.md) question 20–28
- [ ] Written: [written-01](../written/written-01.md) Q15

---

[← String, Wrapper Classes, Object Class](15-string-wrapper-object.md) · [Index](../README.md) · [Java Threads →](17-java-threads.md)
