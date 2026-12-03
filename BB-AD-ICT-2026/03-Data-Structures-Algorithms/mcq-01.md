# Data Structures & Algorithms — MCQ Set 01: Stacks, queues, linked lists, arrays & hashing

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which data structure follows the Last In, First Out (LIFO) principle?
- a) Queue
- b) Stack
- c) Linked list
- d) Binary tree

**2.** Which data structure does a running program use to keep track of active function calls during recursion?
- a) Queue
- b) Hash table
- c) Stack
- d) Graph

**3.** Evaluate the postfix expression below with A = 2, B = 3, C = 4, D = 5.

```
A B C * + D -
```

- a) 9
- b) 15
- c) 1
- d) 20

**4.** What is the postfix form of the infix expression `A + B * C - D`?
- a) A B + C * D -
- b) A B C + * D -
- c) + A - * B C D
- d) A B C * + D -

**5.** Which data structure is most suitable for checking whether the brackets in `{[()()]}` are balanced?
- a) Stack
- b) Queue
- c) Priority queue
- d) Hash table

**6.** Print jobs sent to a shared printer at a bank branch must be printed strictly in the order they arrive. Which structure fits best?
- a) Stack
- b) Queue
- c) Binary search tree
- d) Hash table

**7.** A circular queue is stored in an array of size 6 (indices 0–5). Currently front = 4 and rear = 5. Three elements are inserted and none are deleted. What is the value of rear now?
- a) 8
- b) 0
- c) 2
- d) 3

**8.** A circular queue uses an array of size 8 (indices 0–7). front points to the first element and rear to the last element. If front = 6 and rear = 1, how many elements are in the queue?
- a) 3
- b) 4
- c) 5
- d) 7

**9.** A deque (double-ended queue) allows:
- a) insertion at the rear and deletion at the front only
- b) insertion and deletion at both ends
- c) deletion according to priority only
- d) insertion in the middle only

**10.** An input-restricted deque allows:
- a) insertion at one end only, deletion at both ends
- b) deletion at one end only, insertion at both ends
- c) insertion and deletion at the same single end only
- d) removal of elements in priority order

**11.** What is the time complexity of inserting a new node at the head of a singly linked list of n nodes?
- a) O(n)
- b) O(log n)
- c) O(1)
- d) O(n log n)

**12.** A singly linked list of n nodes is kept in ascending order. What is the worst-case time to insert a new value so the list stays sorted?
- a) O(1)
- b) O(log n)
- c) O(n log n)
- d) O(n)

**13.** Why is binary search inefficient on a singly linked list even when the list is sorted?
- a) A linked list cannot be sorted
- b) There is no O(1) random access to the middle element
- c) Each node stores two pointers
- d) Binary search works only on hashed data

**14.** A singly linked list keeps both a head and a tail pointer. What is the time complexity of deleting the last node?
- a) O(1)
- b) O(log n)
- c) O(n)
- d) O(n²)

**15.** A complete binary tree is stored in an array with the root at index 0. What is the index of the left child of the node at index i?
- a) 2i
- b) 2i + 2
- c) i / 2
- d) 2i + 1

**16.** In the same zero-based array representation, what is the index of the parent of the node at index 9?
- a) 4
- b) 5
- c) 3
- d) 8

**17.** A heap is stored in an array with the root at index 1. What is the index of the right child of the node at index 5?
- a) 10
- b) 12
- c) 11
- d) 6

**18.** An integer array `A[10][20]` (zero-based, row-major order, 4 bytes per element) starts at address 1000. What is the address of `A[3][5]`?
- a) 1220
- b) 1236
- c) 1300
- d) 1260

**19.** Starting from an empty stack, the operations below are performed. In what order are elements popped?

```
push(1); push(2); push(3); pop();
push(4); pop(); pop();
```

- a) 3, 4, 2
- b) 3, 2, 4
- c) 1, 2, 4
- d) 4, 3, 2

**20.** The numbers 1, 2, 3, 4 are pushed onto a stack in that order; pops may happen at any time. Which output sequence is impossible?
- a) 1 2 3 4
- b) 3 2 4 1
- c) 4 1 2 3
- d) 2 1 4 3

**21.** A hash table has 7 slots (0–6), uses h(k) = k mod 7 and linear probing. The keys 10, 17 and 24 are inserted in that order into the empty table. In which slot is 24 stored?
- a) 3
- b) 4
- c) 5
- d) 6

**22.** A hash table with 50 slots currently holds 40 keys. What is its load factor?
- a) 0.8
- b) 1.25
- c) 0.4
- d) 10

**23.** In separate chaining, keys that hash to the same index are:
- a) moved to the next free slot
- b) stored together in a linked list at that index
- c) rehashed with a second hash function
- d) rejected

**24.** Primary clustering is a well-known problem of which collision-resolution method?
- a) Separate chaining
- b) Double hashing
- c) Quadratic probing
- d) Linear probing

**25.** In an open-addressing (linear probing) hash table, why is a deleted key replaced by a special "deleted" marker instead of simply emptying the slot?
- a) An empty slot would stop later searches early and hide keys placed further along the probe sequence
- b) The marker reduces the load factor to zero
- c) The marker converts the table into separate chaining
- d) Emptying a slot is not allowed by the mod function

**26.** The "Undo" feature of a text editor is usually implemented with a:
- a) Queue
- b) Stack
- c) Circular queue
- d) Hash table

**27.** A queue is implemented with a singly linked list. Which design gives O(1) enqueue and O(1) dequeue?
- a) Head pointer only; enqueue and dequeue both at the head
- b) Head pointer only; dequeue from the tail
- c) Front and rear pointers; enqueue at the rear, dequeue at the front
- d) Front and rear pointers; enqueue at the front, dequeue at the rear

**28.** Round-robin CPU scheduling keeps ready processes in a:
- a) Stack
- b) Circular queue
- c) Binary search tree
- d) Hash table

**29.** Calling pop() on an empty stack causes:
- a) Overflow
- b) Deadlock
- c) Garbage collection
- d) Underflow

**30.** Why is a circular queue preferred over a simple linear array queue?
- a) It supports priorities
- b) It allows insertion at both ends
- c) It makes searching faster
- d) It reuses the slots freed at the front after deletions

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | Stack = LIFO; queue = FIFO. |
| 2 | c | Each call pushes an activation record on the call stack; return pops it. |
| 3 | a | B×C = 3×4 = 12; A + 12 = 14; 14 − D = 14 − 5 = 9. |
| 4 | d | * binds tighter: A (B C *) + then − D → A B C * + D −. Option b computes (B + C) first. |
| 5 | a | Push each opening bracket, pop and match on each closing bracket; stack must end empty. |
| 6 | b | First come, first served = FIFO = queue. |
| 7 | c | rear = (5 + 3) mod 6 = 2 (slots 0, 1, 2 used; 5 elements total, no overflow). |
| 8 | b | (rear − front + 8) mod 8 + 1 = (1 − 6 + 8) mod 8 + 1 = 4 → slots 6, 7, 0, 1. |
| 9 | b | Deque = double-ended: insert/delete at front and rear. |
| 10 | a | Input-restricted: insertion restricted to one end. Option b is output-restricted. |
| 11 | c | New node points to old head; head moves to new node — no traversal. |
| 12 | d | Must walk the list to find the position: O(n). |
| 13 | b | Reaching the middle node costs O(n) traversal, so the log n advantage is lost. |
| 14 | c | Trap: the tail pointer does not help; the second-last node must be found by traversal to update its next pointer. |
| 15 | d | Zero-based: left = 2i + 1, right = 2i + 2. |
| 16 | a | Parent = ⌊(9 − 1)/2⌋ = 4 (node 4 has children 9 and 10). |
| 17 | c | One-based: left = 2i, right = 2i + 1 = 11. |
| 18 | d | 1000 + (3 × 20 + 5) × 4 = 1000 + 65 × 4 = 1260. |
| 19 | a | [1,2,3] pop 3 → [1,2] push 4 → pop 4 → pop 2. Popped: 3, 4, 2. |
| 20 | c | To pop 4 first, 1, 2, 3 are all inside with 3 on top; 1 cannot come out next. |
| 21 | c | 10 → 3; 17 → 3 taken → 4; 24 → 3, 4 taken → 5. |
| 22 | a | α = n/m = 40/50 = 0.8. |
| 23 | b | Chaining keeps a list per slot; α may exceed 1. |
| 24 | d | Linear probing builds long runs of occupied slots; quadratic probing gives secondary clustering. |
| 25 | a | Searches stop at an empty slot; a tombstone tells them to keep probing. |
| 26 | b | Most recent action is undone first: LIFO. |
| 27 | c | Removing at the rear of a singly linked list needs the predecessor (O(n)), so dequeue must be at the front. |
| 28 | b | Each process gets a time slice and goes back to the rear of a circular ready queue. |
| 29 | d | Pop on empty = underflow; push on full = overflow. |
| 30 | d | In a linear array queue, slots before front are wasted; circular indexing (mod N) reuses them. |

</details>
