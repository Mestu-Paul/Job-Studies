# 21. Final Revision

Do this after finishing all the other notes. If you get stuck on a point, go back to that note.

## Can you say these without looking?

- [ ] The 2 impossible process-state transitions, and why
- [ ] What threads share and what they do not
- [ ] SRTF and RR Gantt charts in 5 minutes
- [ ] The 4 deadlock conditions, and a way to break each
- [ ] In Banker's, what is added to Available
- [ ] Logical address to physical address
- [ ] FIFO, LRU, Optimal traces
- [ ] Difference between SCAN and LOOK
- [ ] What an inode does not hold

## Common traps

- Waiting → Running and Ready → Waiting are **not** valid transitions.
- Threads share heap but **not** stack.
- n forks → 2ⁿ processes, 2ⁿ − 1 children.
- "Speed assumption" is **not** a critical-section requirement.
- Requesting all resources up-front breaks **hold and wait**, not circular wait.
- Unsafe ≠ deadlocked. Cycle in RAG with multiple instances ≠ deadlock.
- Paging → internal fragmentation; segmentation → external.
- Optimal = future; LRU = past; FIFO = Belady.
- `kill` without number = SIGTERM, not SIGKILL.
- `df` = filesystem free space; `du` = directory usage.
- `>` overwrites, `>>` appends.
- Passwords (hashed) are in `/etc/shadow`, not `/etc/passwd`.
- `ps` = snapshot, `top` = live.
- `ipconfig /flushdns` (DNS cache) vs `nbtstat -R` (NetBIOS name cache).

## Practice

- [ ] [written-01](../written-01.md) Q1–Q17, 6 minutes each
- [ ] Redo the MCQs you got wrong in all 4 sets

---

[← Windows Commands and Shortcuts](20-windows-commands.md) · [Index](../README.md)
