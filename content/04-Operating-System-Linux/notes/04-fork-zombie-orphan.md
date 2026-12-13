# 04. fork(), Zombie, Orphan

## Age bujho

### fork(): photocopy

`fork()` process er photocopy banay. Duita-i **fork er porer line** theke chole.
- Child pay **0**, parent pay **child er PID**.

```c
fork();
fork();
printf("X");
```
1 → 2 → 4 process, tai X 4 bar. Sutro: n ta fork porpor = **2ⁿ process**, notun child 2ⁿ − 1.

Kintu `if` thakle sutro cholbe na, tree aka lagbe:

```c
if (fork() == 0)
    fork();
printf("X");
```
- Parent: if false, shudhu print → 1
- Child: if true, abar fork → child + grandchild → 2
- Total **3**

### Zombie vs orphan

- **Zombie:** child er kaj shesh, kintu parent `wait()` kore result ney nai. Ranna shesh, kintu bill khatay ekhono ache. CPU ba RAM khay na, shudhu process table er ekta entry.
- **Orphan:** parent age more geche, child ekhono cholche. systemd (PID 1) take dottok ney.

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

## Na dekhe bolo

- [ ] 3 ta fork() porpor thakle total koyta process?
- [ ] Child e fork() ki return kore?
- [ ] Zombie ar orphan er difference?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 20–22
- [ ] Written: [written-01](../written-01.md) Q2

---

[← Process, State, PCB](03-process.md) · [Index](../README.md) · [Thread →](05-thread.md)
