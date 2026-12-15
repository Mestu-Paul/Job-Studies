# 04. fork(), Zombie, Orphan

## Understand first

### fork(): a photocopy of the process

`fork()` creates a copy of the calling process. The original is the **parent**, the copy is the **child**. Both continue running from **the line right after the fork()**. The child does not start the program again from the top.

The only difference is the value fork() returns:
- The **child** gets **0**.
- The **parent** gets the **child's PID** (a positive number).
- If fork() fails, it returns **−1** and no child is created.

```c
fork();
fork();
printf("X");
```
1 process → 2 after the first fork → 4 after the second, so X is printed 4 times. Rule: n fork() calls in a row = **2ⁿ processes**, of which 2ⁿ − 1 are new children.

But if there is an `if`, the rule does not work. Draw a tree instead:

```c
if (fork() == 0)
    fork();
printf("X");
```
- Fork #1 creates a child C. The `if` asks each process "am I the child?"
- Parent P: fork() returned C's PID, not 0 → the `if` is false → only prints → **1**
- Child C: fork() returned 0 → the `if` is true → calls fork #2, creating grandchild G
- G starts right after fork #2, so it goes straight to `printf`. It never re-checks the `if`, so it does not fork again.
- C and G both print → **2**
- Total **3**

```
P ──fork #1──> C ──fork #2──> G
│              │              │
X              X              X
```

Tricks: `if (fork() == 0)` → only the child enters. `if (fork() > 0)` or `if (fork())` → only the parent enters. A fork() inside a loop is not recursion: each child just runs the remaining loop rounds.

### Zombie vs orphan

- **Zombie:** the child has finished, but the parent has not called `wait()` to collect its exit status. Like a finished order whose bill is still open in the book. A zombie uses no CPU or RAM, only one entry in the process table.
- **Orphan:** the parent died first while the child is still running. init/systemd (PID 1) adopts it.

## Revision sheet

### fork() and friends

| Call | Remember |
|---|---|
| `fork()` | Returns **0 in child**, **child's PID in parent**, −1 on failure |
| n `fork()` calls in sequence | **2ⁿ processes total**, 2ⁿ − 1 new children |
| `exec()` | Replaces process image with new program (PID unchanged) |
| `wait()` | Parent waits for child to finish |
| Zombie | Child finished, parent has **not** called wait() — entry stays in process table |
| Orphan | Parent died first — adopted by init/systemd (PID 1) |
| Daemon | Background service process (sshd, crond) |

IPC methods: shared memory (fast, needs sync) and message passing (pipes, message queues, sockets, signals).

## Self-check (without looking)

- [ ] With 3 fork() calls in a row, how many processes are there in total?
- [ ] What does fork() return in the child?
- [ ] What is the difference between a zombie and an orphan?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 20–22
- [ ] Written: [written-01](../written-01.md) Q2

---

[← Process, State, PCB](03-process.md) · [Index](../README.md) · [Thread →](05-thread.md)
