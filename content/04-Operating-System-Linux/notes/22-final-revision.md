# 22. Final Revision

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
- [ ] Preemptive and non-preemptive priority Gantt charts; MLQ vs MLFQ; HRRN formula
- [ ] Priority inversion and priority inheritance
- [ ] Amdahl's law calculation
- [ ] Banker's resource-request steps on a 5-process example
- [ ] Segment-table translation, two-level paging split, inverted page table
- [ ] Page-fault EAT, working set, proportional frame allocation
- [ ] Clock (second chance) trace
- [ ] Disk access time, RAID levels with capacity
- [ ] Inode maximum file size, free-space methods
- [ ] DMA vs interrupt vs polling; blocking vs non-blocking vs async I/O
- [ ] Access matrix, ACL vs capability list, DAC/MAC/RBAC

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
- Exam priority: lower number = higher priority (Windows is the opposite).
- HRRN and RR never starve; SJF, SRTF, priority and MLQ can.
- MLQ: processes fixed in a queue. MLFQ: processes move.
- Amdahl: max speedup = 1 / serial fraction.
- First readers–writers problem starves writers.
- Semaphore value −3 = 3 processes waiting.
- Banker's: Request > Need = error; Request > Available = wait.
- Detection algorithm uses Request, not Need.
- Buddy system → internal fragmentation; slab → none.
- Inverted page table: one entry per **frame**, not per page.
- LRU and Optimal are stack algorithms → no Belady's anomaly.
- Average rotational latency = half a rotation.
- RAID 0 has no redundancy; RAID 5 needs 3 disks, RAID 6 needs 4 and survives 2 failures.
- FAT32 max file size is 4 GB.
- NAS = file-level over LAN; SAN = block-level, dedicated network.
- Buffer may hold the only copy; cache holds a copy of data stored elsewhere.
- ACL = per object (column); capability list = per domain (row).
- Type 1 hypervisor = bare metal (ESXi, Hyper-V); type 2 = hosted (VirtualBox).
- Containers share the host kernel; VMs have their own.

## Practice

- [ ] [written-01](../written-01.md) Q1–Q17, 6 minutes each
- [ ] Redo the MCQs you got wrong in all 4 sets

---

[← Protection and Security](21-protection-security.md) · [Index](../README.md)
