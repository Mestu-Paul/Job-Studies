# Stack and Queue (written-exam focus)

Written exams ask stacks and queues as **procedures shown step by step**: convert an infix expression to postfix with a stack table, evaluate a postfix expression, check balanced brackets, build a queue from two stacks, and handle a circular queue. This note explains each one, works an example in a table, and ends with practice problems.

---

## 1. Stack

### What happens

A **stack** is a list where you add and remove items **only at one end**, called the **top**. The last item put in is the first one taken out: **LIFO** (last in, first out). Think of the "Undo" button: the most recent action is undone first.

Operations, all O(1):
- **push(x):** put x on top.
- **pop():** remove and return the top item.
- **peek() / top():** look at the top item without removing it.
- **isEmpty(), isFull()**

```
push 10, push 20, push 30, pop → returns 30

   |    |        |    |
   | 30 | ← top  |    |
   | 20 |        | 20 | ← top
   | 10 |        | 10 |
   +----+        +----+
   before pop    after pop
```

**Errors:** popping an empty stack is **underflow**; pushing onto a full (array) stack is **overflow**.

### Array implementation in C

```c
#define MAX 100
int stack[MAX];
int top = -1;                 /* -1 means empty */

void push(int x) {
    if (top == MAX - 1) { printf("Overflow\n"); return; }
    stack[++top] = x;
}

int pop(void) {
    if (top == -1) { printf("Underflow\n"); return -1; }
    return stack[top--];
}
```

A **linked-list stack** pushes and pops at the head of the list; it has no fixed size, so no overflow (until memory runs out).

### Key points

- LIFO; one open end (top).
- **Uses:** function calls and recursion (the call stack), undo/redo, browser back button, expression conversion and evaluation, bracket matching, DFS in graphs, backtracking.

---

## 2. Infix to postfix

### What happens

- **Infix:** operator between operands: A + B. Humans write this, but it needs precedence rules and brackets.
- **Postfix (reverse Polish):** operator after operands: A B +. No brackets and no precedence rules are needed, so a computer can evaluate it in one left-to-right pass with a stack.
- **Prefix (Polish):** operator before operands: + A B.

**Precedence:** ^ (highest) > * and / > + and − (lowest). Operators of equal precedence are applied **left to right**, except ^, which is applied **right to left** (2 ^ 3 ^ 2 = 2 ^ 9).

### The algorithm

Scan the infix expression from left to right:
1. **Operand** (letter or number) → write it to the output.
2. **(** → push it.
3. **)** → pop operators to the output until the matching **(**; discard both brackets.
4. **Operator** → while the stack top is an operator with **higher precedence, or equal precedence and left-associative**, pop it to the output. Then push the new operator.
5. At the end, pop everything left on the stack to the output.

### Worked example 1: A + B * C − D / E

| Symbol | Stack (bottom → top) | Output | Why |
|---|---|---|---|
| A | | A | Operand → output |
| + | + | A | Stack empty → push |
| B | + | A B | |
| * | + * | A B | * is higher than + → just push |
| C | + * | A B C | |
| − | − | A B C * + | Pop * (higher), then + (equal, left to right); push − |
| D | − | A B C * + D | |
| / | − / | A B C * + D | / is higher than − → push |
| E | − / | A B C * + D E | |
| end | | **A B C * + D E / −** | Pop the rest |

### Worked example 2, with brackets: (A + B) * (C − D) / E

| Symbol | Stack | Output |
|---|---|---|
| ( | ( | |
| A | ( | A |
| + | ( + | A |
| B | ( + | A B |
| ) | | A B + |
| * | * | A B + |
| ( | * ( | A B + |
| C | * ( | A B + C |
| − | * ( − | A B + C |
| D | * ( − | A B + C D |
| ) | * | A B + C D − |
| / | / | A B + C D − * |
| E | / | A B + C D − * E |
| end | | **A B + C D − * E /** |

At "/": the top is * with equal precedence, so * is popped first (left to right), then / is pushed.

### Worked example 3 (a common long one): A + B * (C ^ D − E) ^ (F + G * H) − I

| Symbol | Stack | Output |
|---|---|---|
| A | | A |
| + | + | A |
| B | + | A B |
| * | + * | A B |
| ( | + * ( | A B |
| C | + * ( | A B C |
| ^ | + * ( ^ | A B C |
| D | + * ( ^ | A B C D |
| − | + * ( − | A B C D ^ |
| E | + * ( − | A B C D ^ E |
| ) | + * | A B C D ^ E − |
| ^ | + * ^ | A B C D ^ E − |
| ( | + * ^ ( | A B C D ^ E − |
| F | + * ^ ( | A B C D ^ E − F |
| + | + * ^ ( + | A B C D ^ E − F |
| G | + * ^ ( + | A B C D ^ E − F G |
| * | + * ^ ( + * | A B C D ^ E − F G |
| H | + * ^ ( + * | A B C D ^ E − F G H |
| ) | + * ^ | A B C D ^ E − F G H * + |
| − | − | A B C D ^ E − F G H * + ^ * + |
| I | − | A B C D ^ E − F G H * + ^ * + I |
| end | | **A B C D ^ E − F G H * + ^ * + I −** |

At the final "−", every operator on the stack (^, *, +) has higher or equal precedence, so all three are popped before − is pushed.

### Infix to prefix (short method)

1. Reverse the infix expression and swap ( with ).
2. Convert it to postfix (with the rule for equal precedence reversed: pop only on strictly higher, except for ^).
3. Reverse the result.

Example: A + B * C → prefix **+ A * B C**. For small expressions, bracket fully and move each operator in front of its bracket: (A + (B * C)) → + A * B C.

---

## 3. Evaluating a postfix expression

### The algorithm

Scan left to right:
1. **Operand** → push it.
2. **Operator** → pop the top two items: the **first pop is the right operand (B)**, the **second pop is the left operand (A)**. Compute A op B and push the result.
3. At the end, the single item on the stack is the answer.

The order matters for − and /: for "8 2 /" you pop 2 then 8 and compute 8 / 2, not 2 / 8.

### Worked example: 6 2 3 + − 3 8 2 / + * 2 ^ 3 +

| Symbol | Action | Stack (bottom → top) |
|---|---|---|
| 6 | push | 6 |
| 2 | push | 6 2 |
| 3 | push | 6 2 3 |
| + | 2 + 3 = 5 | 6 5 |
| − | 6 − 5 = 1 | 1 |
| 3 | push | 1 3 |
| 8 | push | 1 3 8 |
| 2 | push | 1 3 8 2 |
| / | 8 / 2 = 4 | 1 3 4 |
| + | 3 + 4 = 7 | 1 7 |
| * | 1 * 7 = 7 | 7 |
| 2 | push | 7 2 |
| ^ | 7 ^ 2 = 49 | 49 |
| 3 | push | 49 3 |
| + | 49 + 3 = 52 | 52 |

**Answer: 52.**

---

## 4. Balanced brackets

### What happens

Code such as `{ a[ (b + c) ] }` must have every opening bracket closed by the **same kind** of bracket, in the **reverse order** of opening. A stack fits exactly: the most recently opened bracket must close first.

**Algorithm:**
1. Scan left to right; ignore everything except brackets.
2. Opening bracket ( [ { → push it.
3. Closing bracket ) ] } → if the stack is empty, **unbalanced**. Otherwise pop; if the popped bracket is not the matching kind, **unbalanced**.
4. At the end, the stack must be **empty**; if not, **unbalanced**.

### Worked examples

**{ [ ( ) ] }** (balanced)

| Symbol | Action | Stack |
|---|---|---|
| { | push | { |
| [ | push | { [ |
| ( | push | { [ ( |
| ) | pop ( → matches | { [ |
| ] | pop [ → matches | { |
| } | pop { → matches | empty |
| end | stack empty | **Balanced** |

**{ [ ( ] ) }** (not balanced)

| Symbol | Action | Stack |
|---|---|---|
| { | push | { |
| [ | push | { [ |
| ( | push | { [ ( |
| ] | pop ( → **does not match ]** | **Unbalanced**, stop |

The three ways to fail: a wrong kind (above), a closing bracket with an empty stack, as in `())`, and leftover openings at the end, as in `(()`.

---

## 5. Queue

### What happens

A **queue** adds items at one end (the **rear**) and removes them from the other (the **front**). The first item in is the first out: **FIFO**. A line at a bank counter works this way: the first customer to arrive is served first.

Operations, all O(1):
- **enqueue(x):** add x at the rear.
- **dequeue():** remove the front item.
- **front() / peek()**, **isEmpty()**, **isFull()**

### Why a simple array queue wastes space

With an array, `front` and `rear` both only move forward. After a few enqueues and dequeues:

```
index:  0   1   2   3   4
       [ ] [ ] [ ] [40][50]       front = 3, rear = 4
```

`rear` is at the last index, so the queue reports **full**, though slots 0–2 are empty. The **circular queue** fixes this.

### Circular queue

The array is treated as a ring: after the last index, the next index is 0. Every move uses **mod n**:

- enqueue: `rear = (rear + 1) % n; q[rear] = x;`
- dequeue: `front = (front + 1) % n;`

To tell **full** from **empty**, the common textbook method keeps one slot unused:
- **Empty:** front == rear
- **Full:** (rear + 1) % n == front

(Another common method keeps a `count` variable; then full is count == n.)

**Circular queue in C** (compiled and run; it reproduces the worked example below):

```c
#define N 5
int q[N];
int front = 0, rear = 0;          /* empty when front == rear */

int isEmpty(void) { return front == rear; }
int isFull(void)  { return (rear + 1) % N == front; }

void enqueue(int x) {
    if (isFull()) { printf("Queue full, %d refused\n", x); return; }
    rear = (rear + 1) % N;        /* move rear forward, wrapping round */
    q[rear] = x;
}

int dequeue(void) {
    if (isEmpty()) { printf("Queue empty\n"); return -1; }
    front = (front + 1) % N;      /* move front forward, wrapping round */
    return q[front];
}
```

With N = 5 the queue holds at most **4** items, because one slot is kept empty to tell full from empty. A linked-list queue (front and rear pointers) has no such limit: see [linked list](09-linked-list.md), section 9.

**Worked example** (n = 5, front = rear = 0, one slot kept empty, front points to the slot **before** the first item):

| Operation | front | rear | Array (0–4) | Note |
|---|---|---|---|---|
| start | 0 | 0 | — — — — — | Empty (front == rear) |
| enqueue 10 | 0 | 1 | — 10 — — — | |
| enqueue 20 | 0 | 2 | — 10 20 — — | |
| enqueue 30 | 0 | 3 | — 10 20 30 — | |
| enqueue 40 | 0 | 4 | — 10 20 30 40 | Full: (4 + 1) % 5 = 0 = front |
| dequeue → 10 | 1 | 4 | — — 20 30 40 | |
| enqueue 50 | 1 | 0 | 50 — 20 30 40 | rear wraps round to 0 |
| enqueue 60 | | | | **Full**: (0 + 1) % 5 = 1 = front, refused |

### Kinds of queue

| Kind | Rule | Use |
|---|---|---|
| Simple (linear) queue | Insert at rear, delete at front | Basic FIFO |
| Circular queue | Rear wraps round to the start | CPU round-robin scheduling, buffers |
| Deque (double-ended) | Insert and delete at **both** ends | Undo with a limit, sliding windows |
| Priority queue | The item with the highest priority leaves first, not the oldest | Emergency handling, Dijkstra; usually built with a **heap** |

**Uses of queues:** CPU and printer scheduling, request queues in web servers, keyboard buffers, BFS in graphs, message queues between systems (for example payment requests waiting to be processed).

---

## 6. Queue using two stacks

### What happens

A queue needs FIFO, but a stack gives LIFO. Reversing a stack twice gives back the original order, and that is the trick.

- **Stack S1** receives every enqueue.
- **Stack S2** serves every dequeue.
- **Dequeue:** if S2 is empty, pop **everything** from S1 and push it onto S2 (this reverses the order, so the oldest item ends up on top of S2). Then pop from S2.

### Worked example

| Operation | S1 (bottom → top) | S2 (bottom → top) | Returned |
|---|---|---|---|
| enqueue 1 | 1 | | |
| enqueue 2 | 1 2 | | |
| enqueue 3 | 1 2 3 | | |
| dequeue | | 3 2 1 → pop 1 → 3 2 | **1** |
| enqueue 4 | 4 | 3 2 | |
| dequeue | 4 | 3 | **2** |
| dequeue | 4 | | **3** |
| dequeue | | (move 4) → pop | **4** |

The output 1, 2, 3, 4 is FIFO, as a queue must be.

**Cost:** each item is pushed and popped at most twice, so each operation is **O(1) amortized** (on average), though a single dequeue can take O(n) when it has to move everything.

(The reverse, a **stack using two queues**, works similarly: to pop, move all but the last item from one queue to the other, and take the last one.)

---

## 7. Stack vs queue

| Point | Stack | Queue |
|---|---|---|
| Order | LIFO | FIFO |
| Ends used | One (top) | Two (front and rear) |
| Insert / delete names | push / pop | enqueue / dequeue |
| Pointers | top | front and rear |
| Full condition (array) | top == MAX − 1 | (rear + 1) % n == front (circular) |
| Graph search | DFS | BFS |
| Examples | Undo, call stack, bracket matching | Printer jobs, CPU scheduling, bank counter |

---

## Practice problems

1. Convert to postfix with a stack table: **A * (B + C) − D / (E − F)**
2. Convert to postfix: **A − B + C * D ^ E ^ F**
3. Convert to prefix: **(A + B) * C − D**
4. Evaluate the postfix expression **5 3 + 8 2 − \*** with a stack table.
5. Evaluate **2 3 4 * + 5 −**.
6. Check with a stack table whether **[ ( { } ) ] ( )** and **( [ ) ]** are balanced.
7. A circular queue has n = 4 (one slot kept empty), front = rear = 0. Do: enqueue A, enqueue B, enqueue C, dequeue, enqueue D, enqueue E. Show front, rear and the array after each step; which operation fails?
8. With a queue built from two stacks, do: enqueue 5, enqueue 6, dequeue, enqueue 7, dequeue, dequeue. Show S1 and S2 after each step.

<details>
<summary>Answers</summary>

**1.** **A B C + * D E F − / −**
Key steps: ( B + C ) gives B C +; * is popped when − arrives (higher); ( E − F ) gives E F −; / sits on top of − until the end.

**2.** **A B − C D E F ^ ^ * +**
At the first +, − is popped (equal precedence, left to right). ^ is right-associative, so the second ^ is pushed on top of the first instead of popping it.

**3.** **− * + A B C D**
Bracket fully: ((A + B) * C) − D. Move operators to the front: − (* (+ A B) C) D.

**4.**

| Symbol | Stack |
|---|---|
| 5 | 5 |
| 3 | 5 3 |
| + | 8 |
| 8 | 8 8 |
| 2 | 8 8 2 |
| − | 8 6 |
| * | 48 |

Answer **48**.

**5.** 2, 3, 4 pushed; * → 3 × 4 = 12 → stack 2 12; + → 14; 5 pushed; − → 14 − 5 = **9**.

**6.** [ ( { } ) ] ( ): push [, (, {; } pops {, ) pops (, ] pops [; ( pushed, ) pops it; stack empty → **balanced**.
( [ ) ]: push (, [; ) pops [ → mismatch → **unbalanced**.

**7.** n = 4, front = rear = 0.

| Operation | front | rear | Array 0–3 |
|---|---|---|---|
| enqueue A | 0 | 1 | — A — — |
| enqueue B | 0 | 2 | — A B — |
| enqueue C | 0 | 3 | — A B C (full: (3 + 1) % 4 = 0 = front) |
| dequeue → A | 1 | 3 | — — B C |
| enqueue D | 1 | 0 | D — B C (rear wraps to 0) |
| enqueue E | | | **fails**: (0 + 1) % 4 = 1 = front, full |

**8.**

| Operation | S1 | S2 | Returned |
|---|---|---|---|
| enqueue 5 | 5 | | |
| enqueue 6 | 5 6 | | |
| dequeue | | 6 5 → pop → 6 | **5** |
| enqueue 7 | 7 | 6 | |
| dequeue | 7 | | **6** |
| dequeue | | 7 → pop | **7** |

</details>
