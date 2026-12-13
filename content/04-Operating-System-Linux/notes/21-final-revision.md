# 21. Final Revision

Shob note shesh korar por ei ta. Kono point e atke gele oi note e ferot jao.

## Na dekhe bolte paro?

- [ ] Process state er 2 ta impossible transition, ar keno
- [ ] Thread ki share kore, ki kore na
- [ ] 5 minute e SRTF ar RR er Gantt chart
- [ ] Deadlock er 4 ta shorto, ar protita bhangar upay
- [ ] Banker's e Available e ki jog hoy
- [ ] Logical address theke physical address
- [ ] FIFO, LRU, Optimal trace
- [ ] SCAN ar LOOK er difference
- [ ] Inode e ki nei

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

- [ ] [written-01](../written-01.md) er Q1–Q17, protita 6 minute e
- [ ] 4 ta MCQ set er bhul gula abar

---

[← Windows Commands ar Shortcut](20-windows-commands.md) · [Index](../README.md)
