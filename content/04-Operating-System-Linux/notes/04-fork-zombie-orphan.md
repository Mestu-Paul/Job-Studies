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

## In depth

### Process creation

- Processes form a **tree**: each process (parent) can create children, which create their own children. Every process has a unique **PID**; `getppid()` gives the parent's PID. In Linux the root of the tree is **systemd/init (PID 1)**; `pstree` shows the tree.
- **Resource sharing options:** the child shares all, some, or none of the parent's resources.
- **Execution options:** the parent continues concurrently with the child, or waits (`wait()`) until the child terminates.
- **Address space options:** the child is a duplicate of the parent (`fork()`), or loads a new program (`fork()` then `exec()`).
- **exec family:** `execl`, `execlp`, `execle`, `execv`, `execvp`, `execve` (the real system call; the rest are library wrappers). On success **exec never returns**, because the calling code is gone. It keeps the PID and open file descriptors.
- **Copy-on-write (COW):** `fork()` doesn't really copy memory. Parent and child share the same pages, marked read-only; a page is copied only when one of them **writes** to it. This makes `fork()` fast, especially when `exec()` follows immediately.
- `vfork()`: older, faster variant; the child borrows the parent's memory and the parent is suspended until the child calls `exec()` or `_exit()`.
- Windows has no fork; `CreateProcess()` creates a process and loads the program in one call.

The shell runs a command like this: `fork()` → the child calls `exec("ls")` → the parent `wait()`s (unless the command ends with `&`).

### Process termination

- **Normal:** the process calls `exit(status)`. Its resources are freed; the exit status goes to the parent through `wait()` / `waitpid()`.
- **Abnormal:** killed by a signal (SIGKILL, SIGSEGV), or by the parent (`kill()`, Windows `TerminateProcess()`) because the child used too many resources, its task is no longer needed, or the parent is exiting.
- **Cascading termination:** some systems don't allow a child to exist without its parent, so when a parent terminates, all its children (and their children) are terminated too.
- Exit status convention: **0 = success**, non-zero = error (`echo $?` in the shell).

### Independent vs cooperating processes

- **Independent:** cannot affect or be affected by other processes; shares no data.
- **Cooperating:** can affect or be affected by others, e.g. by sharing data. Reasons: information sharing, computation speed-up (split a task), modularity, convenience.
- Cooperating processes need **IPC (interprocess communication)**.

### IPC (interprocess communication)

Two basic models:

| | Shared memory | Message passing |
|---|---|---|
| How | A memory region is mapped into both processes; they read/write it directly | Processes exchange messages via `send()` / `receive()` through the kernel |
| Speed | **Faster**: system calls only to set up the region | Slower: a system call (kernel involvement) for every message |
| Synchronization | Programmer must handle it (semaphores, mutexes) | Built in |
| Best for | Large amounts of data, same machine | Small messages, also across machines (distributed systems) |
| Linux / POSIX | `shmget`/`shmat` (System V), `shm_open` + `mmap` (POSIX) | Pipes, message queues (`msgget`, `mq_open`), sockets |

**Message-passing design choices**
- **Direct communication:** name the process: `send(P, msg)`, `receive(Q, msg)`. **Indirect communication:** send to a **mailbox / port**: `send(A, msg)`; any process sharing mailbox A can receive.
- **Blocking (synchronous)** send waits until the message is received; blocking receive waits until a message arrives. **Non-blocking (asynchronous)** send/receive return immediately. Blocking send + blocking receive = **rendezvous**.
- **Buffering** (queue of messages): **zero capacity** (sender must wait for the receiver: rendezvous), **bounded capacity** (sender waits when the queue is full), **unbounded capacity** (sender never waits).

**IPC mechanisms**

| Mechanism | Remember |
|---|---|
| **Ordinary (anonymous) pipe** | `pipe(fd)`: fd[0] = read end, fd[1] = write end. **Unidirectional**, only between **related processes** (parent–child). Exists only while the processes run. Shell `|` uses it |
| **Named pipe (FIFO)** | Has a name in the file system (`mkfifo myfifo`); unrelated processes can use it; stays until deleted. Half-duplex in UNIX |
| **Message queue** | Linked list of messages in the kernel; messages can have types/priorities |
| **Shared memory** | Fastest IPC |
| **Signal** | Small notification number (SIGINT, SIGKILL) sent to a process; carries no data |
| **Socket** | Endpoint = **IP address + port** (e.g. 192.168.1.5:80). Works across a network; TCP (connection-oriented) or UDP (connectionless). **UNIX domain sockets** for the same machine |
| **RPC (remote procedure call)** | Call a function on another machine as if it were local. A **stub** on each side packs the parameters (**marshalling**) into a message, often using **XDR** (external data representation) so different machines agree on data format |
| **Semaphore** | Used for synchronization between processes, not to carry data |

Windows uses ALPC (advanced local procedure call) for local message passing.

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

IPC methods: shared memory (fast, needs sync) and message passing (pipes, message queues, sockets, signals). Ordinary pipe = one-way, related processes only; named pipe (FIFO) = has a file name, unrelated processes. Socket = IP + port. RPC uses stubs and marshalling.

| Term | Remember |
|---|---|
| Copy-on-write | Parent and child share pages until one writes; makes fork() cheap |
| exec success | Never returns; same PID |
| Cascading termination | Parent ends → its children are ended too |
| Exit status | 0 = success; read with `wait()` / `$?` |

## Self-check (without looking)

- [ ] With 3 fork() calls in a row, how many processes are there in total?
- [ ] What does fork() return in the child?
- [ ] What is the difference between a zombie and an orphan?
- [ ] What is copy-on-write, and why does it make fork() fast?
- [ ] Shared memory vs message passing: which is faster, and why?
- [ ] Ordinary pipe vs named pipe (FIFO): two differences.
- [ ] What are the parts of a socket address?
- [ ] What is cascading termination?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 20–22
- [ ] Written: [written-01](../written-01.md) Q2

---

[← Process, State, PCB](03-process.md) · [Index](../README.md) · [Thread →](05-thread.md)
