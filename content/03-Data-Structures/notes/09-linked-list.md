# Linked List (written-exam focus, with C code)

Written exams ask linked lists in three ways: **"differentiate array and linked list"**, **"name and draw the types of linked list"**, and **"write a function to insert / delete / reverse / count"**. Write the code in C: it is the safest choice in a bank IT paper. All the C code in this note has been compiled and run.

---

## 1. What a linked list is

### What happens

An **array** keeps its items side by side in one block of memory. That makes reading item i instant (`a[i]`), but inserting in the middle means shifting every later item, and the size is fixed when you create it.

A **linked list** keeps each item in its own small block of memory called a **node**. Each node holds:
- the **data**, and
- a **pointer** (address) to the **next** node.

The nodes can be anywhere in memory; the pointers chain them together. The program keeps only a pointer to the first node, called **head**. The last node's next pointer is **NULL**, which marks the end.

```
head
 |
 v
+----+---+    +----+---+    +----+------+
| 10 | o-+--->| 20 | o-+--->| 30 | NULL |
+----+---+    +----+---+    +----+------+
 node 1        node 2        node 3
```

To reach the third node you must start at head and follow two pointers. There is no `list[2]`.

In C, a node is a **self-referential structure**: a struct that contains a pointer to its own type.

```c
struct Node {
    int data;
    struct Node *next;
};
```

Nodes are created at run time with `malloc`:

```c
struct Node *createNode(int x) {
    struct Node *n = (struct Node *)malloc(sizeof(struct Node));
    if (n == NULL) { printf("Memory full\n"); exit(1); }
    n->data = x;
    n->next = NULL;
    return n;
}
```

### Key points

- Node = data + pointer to the next node. head = pointer to the first node. Last node's next = NULL.
- Size grows and shrinks at run time; no shifting on insert or delete.
- No random access: reaching the k-th node takes k steps.
- Needs `#include <stdlib.h>` for `malloc` and `free`.

---

## 2. Array vs linked list

| Point | Array | Linked list |
|---|---|---|
| Memory | One contiguous block | Nodes scattered; linked by pointers |
| Size | Fixed at creation (static array) | Grows and shrinks at run time |
| Access the i-th item | O(1): `a[i]` | O(n): walk from head |
| Insert / delete at the start | O(n): shift everything | O(1): change head |
| Insert / delete in the middle | O(n): shift | O(1) once you are at the spot (finding it is O(n)) |
| Extra memory | None | One pointer per node (two in a doubly list) |
| Binary search | Works (if sorted) | Poor: no O(1) access to the middle |
| Cache performance | Good (items are neighbours) | Poor (nodes scattered) |
| Wasted space | Unused slots if over-allocated | None, apart from the pointers |

**One-line exam answer:** "Use an array when the size is known and fast random access is needed; use a linked list when the size changes often and there are many insertions and deletions."

---

## 3. Traversal, search and count

### What happens

Every operation that looks through the list uses the same pattern: a pointer `p` starts at head and moves with `p = p->next` until it becomes NULL.

```c
void printList(struct Node *head) {
    struct Node *p = head;
    while (p != NULL) {
        printf("%d -> ", p->data);
        p = p->next;
    }
    printf("NULL\n");
}

int search(struct Node *head, int x) {      /* returns position 1, 2, ... or -1 */
    int pos = 1;
    for (struct Node *p = head; p != NULL; p = p->next, pos++)
        if (p->data == x) return pos;
    return -1;
}

int count(struct Node *head) {
    int c = 0;
    for (struct Node *p = head; p != NULL; p = p->next) c++;
    return c;
}
```

**Never move head itself** while traversing; use a separate pointer `p`, or you lose the start of the list.

---

## 4. Insertion

The functions return the (possibly new) head, and the caller writes `head = insertAtHead(head, 5);`. This is the simplest correct style in C.

### 4.1 At the head: O(1)

```c
struct Node *insertAtHead(struct Node *head, int x) {
    struct Node *n = createNode(x);
    n->next = head;
    return n;                      /* new node is the new head */
}
```

```
Before:  head → [10] → [20] → NULL
Step 1:  [5] → [10] → [20] → NULL      (n->next = head)
Step 2:  head → [5] → [10] → [20] → NULL
```

### 4.2 At the tail: O(n)

Walk to the last node (the one whose next is NULL) and link the new node after it.

```c
struct Node *insertAtTail(struct Node *head, int x) {
    struct Node *n = createNode(x);
    if (head == NULL) return n;    /* empty list: new node is the head */
    struct Node *p = head;
    while (p->next != NULL) p = p->next;
    p->next = n;
    return head;
}
```

Keeping an extra **tail** pointer makes this O(1).

### 4.3 After a given node: O(n) to find, O(1) to link

Insert 25 after the node holding 20.

```c
struct Node *insertAfter(struct Node *head, int key, int x) {
    struct Node *p = head;
    while (p != NULL && p->data != key) p = p->next;
    if (p == NULL) { printf("%d not found\n", key); return head; }
    struct Node *n = createNode(x);
    n->next = p->next;             /* 1: new node points to p's old next */
    p->next = n;                   /* 2: p points to the new node */
    return head;
}
```

```
Before:   [20] → [30]
Step 1:   [25] → [30]        (n->next = p->next)
          [20] → [30]
Step 2:   [20] → [25] → [30] (p->next = n)
```

**The order of the two lines matters.** If you do step 2 first, `p->next` already points to the new node, and the address of [30] is lost: the rest of the list is cut off.

---

## 5. Deletion

### What happens

To delete a node you need the node **before** it (`prev`), so that `prev->next` can skip over it. The head has no node before it, so it is a special case. Always `free` the removed node, or the memory leaks.

```c
struct Node *deleteValue(struct Node *head, int x) {
    if (head == NULL) return NULL;           /* empty list */
    if (head->data == x) {                   /* case 1: deleting the head */
        struct Node *t = head;
        head = head->next;
        free(t);
        return head;
    }
    struct Node *prev = head;                /* case 2: find the node before x */
    while (prev->next != NULL && prev->next->data != x) prev = prev->next;
    if (prev->next == NULL) { printf("%d not found\n", x); return head; }
    struct Node *t = prev->next;
    prev->next = t->next;                    /* bypass the node */
    free(t);
    return head;
}
```

```
Delete 25:
Before:  [20] → [25] → [30]
                  t
After:   [20] ──────→ [30]      (prev->next = t->next), then free(t)
```

### Key points

| Case | What changes |
|---|---|
| Delete the head | head = head->next |
| Delete a middle or last node | prev->next = t->next |
| Value not present | List unchanged; report it |
| Empty list | Nothing to delete (underflow) |

---

## 6. Reversing a list (a favourite written question)

### What happens

Turn every arrow around. Three pointers walk along the list:
- `prev`: the part already reversed (starts as NULL);
- `curr`: the node being turned around;
- `nextNode`: remembers the rest of the list before the arrow is changed.

```c
struct Node *reverse(struct Node *head) {
    struct Node *prev = NULL, *curr = head, *nextNode;
    while (curr != NULL) {
        nextNode = curr->next;     /* 1: remember the rest */
        curr->next = prev;         /* 2: turn the arrow back */
        prev = curr;               /* 3: move prev forward */
        curr = nextNode;           /* 4: move curr forward */
    }
    return prev;                   /* prev is the new head */
}
```

### Trace: reverse 10 → 20 → 30 → NULL

| Round | Before the round: prev, curr | Arrow changed | After the round: prev, curr | Reversed part |
|---|---|---|---|---|
| 1 | NULL, 10 | 10 → NULL | 10, 20 | 10 → NULL |
| 2 | 10, 20 | 20 → 10 | 20, 30 | 20 → 10 → NULL |
| 3 | 20, 30 | 30 → 20 | 30, NULL | 30 → 20 → 10 → NULL |

curr is NULL, so the loop stops; return prev (30). **Result: 30 → 20 → 10 → NULL.** Time O(n), extra space O(1).

---

## 7. Two more classic tricks

### Middle node: slow and fast pointers

`slow` moves one step, `fast` moves two. When fast reaches the end, slow is in the middle. One pass, O(n).

```c
struct Node *middle(struct Node *head) {
    struct Node *slow = head, *fast = head;
    while (fast != NULL && fast->next != NULL) {
        slow = slow->next;
        fast = fast->next->next;
    }
    return slow;          /* for an even count, this is the second middle */
}
```

For 30 → 20 → 10 → 40 (4 nodes), it returns **10**, the second of the two middle nodes.

### Detecting a loop (Floyd's cycle detection)

If some node's next points back to an earlier node, a traversal would never reach NULL. Run slow (1 step) and fast (2 steps): if they **ever meet**, there is a loop; if fast reaches NULL, there is none. It is the same idea as a faster runner lapping a slower one on a circular track.

---

## 8. Types of linked list

### 8.1 Singly linked list

Each node points only to the next one. Moves in one direction. Everything above is a singly list.

### 8.2 Doubly linked list

Each node has **two** pointers: `prev` and `next`. You can move both ways, and you can delete a node when you have only a pointer to it (no need to search for the previous node).

```
NULL ← [10] ⇄ [20] ⇄ [30] → NULL
```

```c
struct DNode {
    int data;
    struct DNode *prev, *next;
};

struct DNode *dInsertHead(struct DNode *head, int x) {
    struct DNode *n = malloc(sizeof(struct DNode));
    n->data = x;
    n->prev = NULL;
    n->next = head;
    if (head != NULL) head->prev = n;
    return n;
}

struct DNode *dDelete(struct DNode *head, struct DNode *t) {
    if (t->prev != NULL) t->prev->next = t->next;
    else head = t->next;                 /* t was the head */
    if (t->next != NULL) t->next->prev = t->prev;
    free(t);
    return head;
}
```

Cost: one extra pointer per node, and every insert or delete must update two links.

### 8.3 Circular linked list

The last node points back to the **first** node instead of NULL. There is no end, so a traversal stops when it comes back to where it started. A program often keeps a pointer to the **last** node, because last->next is the first node, so both ends are reachable in O(1).

```
   +-> [1] → [2] → [3] -+
   |                    |
   +--------------------+
```

```c
void printCircular(struct Node *last) {
    if (last == NULL) return;
    struct Node *p = last->next;         /* first node */
    do {
        printf("%d ", p->data);
        p = p->next;
    } while (p != last->next);           /* stop when back at the start */
    printf("\n");
}
```

A `do ... while` is used so the first node is printed before the stop test.

**Uses:** round-robin CPU scheduling (each process gets a turn, then back to the first), multiplayer turns, circular buffers.

### 8.4 Circular doubly linked list

Doubly linked, and the first and last nodes point to each other. Used for things like a music playlist with next/previous and repeat.

### Key points

| Type | Pointers per node | Direction | Last node points to | Typical use |
|---|---|---|---|---|
| Singly | 1 (next) | Forward only | NULL | Stack, simple lists |
| Doubly | 2 (prev, next) | Both | NULL | Browser back/forward, LRU cache, undo/redo |
| Circular singly | 1 | Forward, loops | First node | Round-robin scheduling |
| Circular doubly | 2 | Both, loops | First node | Playlists, Fibonacci heap |

---

## 9. Stack and queue with a linked list

- **Stack:** push = insert at head, pop = delete at head. Both O(1), and no overflow until memory runs out.
- **Queue:** keep **front** and **rear** pointers. Enqueue = insert at rear, dequeue = delete at front. Both O(1).

This is the standard answer to "how can you avoid the fixed size of an array stack or queue?"

---

## 10. Complexity summary (singly list, n nodes)

| Operation | Time |
|---|---|
| Insert / delete at head | O(1) |
| Insert at tail (no tail pointer) | O(n) |
| Insert at tail (with tail pointer) | O(1) |
| Delete the last node | O(n): you need the node before it (O(1) in a doubly list with a tail pointer) |
| Search, count, access k-th | O(n) |
| Reverse | O(n) time, O(1) extra space |

---

## 11. How to write a linked-list answer in the exam

1. Write the `struct Node` definition first.
2. Draw a small before-and-after diagram with boxes and arrows.
3. Write the function with a one-line comment on each key pointer change.
4. Handle the special cases: **empty list**, **head node**, **value not found**.
5. State the time complexity in one line.

---

## Practice problems

1. Draw the list after each step, starting from an empty list: insertAtTail 4, insertAtTail 7, insertAtHead 2, insertAfter(7, 9), deleteValue 4, insertAtHead 1.
2. Write a C function `int sumList(struct Node *head)` that returns the sum of all data values.
3. Trace `reverse` on 5 → 15 → 25 → 35 → NULL in a table like section 6.
4. In `insertAfter`, what goes wrong if the two lines `n->next = p->next;` and `p->next = n;` are swapped? Draw it.
5. Write a C function that deletes the **last** node of a singly linked list. Handle the cases of an empty list and a one-node list.
6. Give two advantages and two disadvantages of a doubly linked list compared with a singly linked list.
7. Which type of linked list would you use for (a) round-robin process scheduling, (b) a browser's back and forward buttons, (c) a stack? Give one reason each.

<details>
<summary>Answers</summary>

**1.**
- insertAtTail 4: 4 → NULL
- insertAtTail 7: 4 → 7 → NULL
- insertAtHead 2: 2 → 4 → 7 → NULL
- insertAfter(7, 9): 2 → 4 → 7 → 9 → NULL
- deleteValue 4: 2 → 7 → 9 → NULL
- insertAtHead 1: **1 → 2 → 7 → 9 → NULL**

**2.**
```c
int sumList(struct Node *head) {
    int sum = 0;
    for (struct Node *p = head; p != NULL; p = p->next)
        sum += p->data;
    return sum;
}
```

**3.**

| Round | prev, curr before | Arrow changed | prev, curr after | Reversed part |
|---|---|---|---|---|
| 1 | NULL, 5 | 5 → NULL | 5, 15 | 5 |
| 2 | 5, 15 | 15 → 5 | 15, 25 | 15 → 5 |
| 3 | 15, 25 | 25 → 15 | 25, 35 | 25 → 15 → 5 |
| 4 | 25, 35 | 35 → 25 | 35, NULL | 35 → 25 → 15 → 5 |

Result: **35 → 25 → 15 → 5 → NULL**.

**4.** After `p->next = n;`, the old address of p's next node is gone. Then `n->next = p->next;` makes n point to **itself**. The rest of the list is lost (a memory leak), and a traversal loops forever on n.

**5.**
```c
struct Node *deleteLast(struct Node *head) {
    if (head == NULL) return NULL;            /* empty list */
    if (head->next == NULL) {                 /* only one node */
        free(head);
        return NULL;
    }
    struct Node *p = head;
    while (p->next->next != NULL) p = p->next; /* p = second-last node */
    free(p->next);
    p->next = NULL;
    return head;
}
```
Time O(n).

**6.** Advantages: it can be traversed both ways; a node can be deleted in O(1) when you have a pointer to it, without searching for the previous node. Disadvantages: one extra pointer per node (more memory); every insert and delete must update two links, so the code is longer and easier to get wrong.

**7.** (a) **Circular** list: after the last process, the turn goes back to the first automatically. (b) **Doubly** list: back = prev, forward = next. (c) **Singly** list, inserting and deleting at the head: both are O(1) and only one pointer per node is needed.

</details>
