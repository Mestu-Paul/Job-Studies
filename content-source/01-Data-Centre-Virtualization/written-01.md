# Data Centre and Virtualization — Written Practice 01

5 questions, **10 marks** each. Write on paper first (10 minutes, later 6), then mark yourself with the marking points.

| Q | Topic | Score 1 | Score 2 |
|---|---|---|---|
| 1 | RAID comparison and calculation | | |
| 2 | Data centre tiers | | |
| 3 | Backup strategy | | |
| 4 | RPO, RTO and recovery sites | | |
| 5 | Hypervisors and containers | | |

---

## Q1. A server has six 2 TB disks. Compare RAID 0, 5, 6 and 10 by usable capacity and fault tolerance, and recommend one for a transaction database.

<details><summary>Answer</summary>

RAID combines several disks into one logical unit to improve performance, reliability or both.

| Level | Method | Usable capacity | Disk failures survived |
|---|---|---|---|
| RAID 0 | Striping | 6 × 2 = 12 TB | 0 |
| RAID 5 | Striping, distributed parity | 5 × 2 = 10 TB | 1 |
| RAID 6 | Striping, double parity | 4 × 2 = 8 TB | 2 |
| RAID 10 | Mirroring, then striping | 3 × 2 = 6 TB | 1 guaranteed, up to 3 if in different pairs |

**Recommendation: RAID 10.** A transaction database makes many small random writes. In RAID 5 each small write needs four disk operations and in RAID 6 it needs six, because parity must be read and rewritten. RAID 10 needs two. It also rebuilds quickly, by copying one mirror disk. Its disadvantage is that half the raw capacity is lost. RAID does not replace backup, since deletion or corruption reaches all disks.

**Marking points:** definition 1 · four capacities 4 · fault tolerance 2 · recommendation with write penalty 2 · drawback or backup remark 1

</details>

## Q2. Describe the four data centre tiers. How does Tier III differ from Tier IV?

<details><summary>Answer</summary>

The Uptime Institute tiers classify data centres by the redundancy of their power and cooling.

- **Tier I, basic capacity:** a single path and no redundant components. About 99.671% availability.
- **Tier II, redundant components:** spare components such as an extra UPS module, but still one path. About 99.741%.
- **Tier III, concurrently maintainable:** multiple paths with one active. Any component can be removed for planned work without stopping the servers. About 99.982%.
- **Tier IV, fault tolerant:** multiple active, physically separated paths. A single unplanned failure does not affect the servers. About 99.995%.

**Difference:** Tier III protects against *planned* maintenance, but an unexpected fault may still cause an outage. Tier IV protects against both. Tier IV costs considerably more, so many organisations choose Tier III together with a separate disaster recovery site.

**Marking points:** basis of classification 1 · four tiers 6 · planned vs unplanned 2 · cost or choice 1

</details>

## Q3. Distinguish full, incremental and differential backup. Design a weekly backup plan for a bank branch server.

<details><summary>Answer</summary>

- **Full:** copies all data. Slowest to take, simplest to restore.
- **Incremental:** copies changes since the last backup of any type. Fastest to take, but a restore needs the full and every incremental in order.
- **Differential:** copies changes since the last full. It grows each day, but a restore needs only the full and the latest differential.

**Plan**

1. Full backup every Friday night, when the branch is closed.
2. Differential backup on the other nights, so a restore needs only two sets.
3. Database transaction log backup every 15 minutes, to limit data loss during the day.
4. Follow 3-2-1: three copies, two media types, one off-site.
5. Encrypt the backups and keep one immutable or offline copy against ransomware.
6. Test a restore every month and record the result.

**Marking points:** three definitions 3 · restore comparison 2 · schedule 2 · 3-2-1 and off-site 1 · security 1 · restore testing 1

</details>

## Q4. Define RPO and RTO with an example. Which recovery site suits a core banking system?

<details><summary>Answer</summary>

**RPO** is the maximum acceptable data loss, measured in time. **RTO** is the maximum acceptable time to restore service.

**Example:** the last backup was at 10:00, the system failed at 11:30, and service returned at 13:30. The data loss was 1.5 hours and the downtime was 2 hours. If the RPO was 1 hour and the RTO was 4 hours, the RPO was missed and the RTO was met.

**Sites:** a cold site has only space, power and cooling, and takes days or weeks. A warm site has equipment but needs data restored, and takes hours or days. A hot site runs with nearly current data and takes over in minutes or hours.

**Choice: a hot site.** Core banking handles continuous transactions, so both RPO and RTO must be very small. Synchronous replication to a nearby site keeps data loss close to zero, and an asynchronous copy to a distant site protects against a regional disaster. Failover drills should be held regularly.

**Marking points:** two definitions 2 · worked example 3 · three sites 2 · justified choice 2 · replication or drills 1

</details>

## Q5. What is a hypervisor? Compare Type 1 with Type 2, and virtual machines with containers.

<details><summary>Answer</summary>

A **hypervisor** is software that creates and runs virtual machines and shares the physical CPU, memory, storage and network among them.

| Type 1 | Type 2 |
|---|---|
| Runs directly on hardware | Runs on a host operating system |
| Higher performance | Extra layer reduces performance |
| Used in data centres | Used for testing and learning |
| ESXi, Hyper-V, Xen | VirtualBox, VMware Workstation |

| Virtual machine | Container |
|---|---|
| Has its own operating system and kernel | Shares the host's kernel |
| Gigabytes in size, boots slowly | Megabytes in size, starts quickly |
| Stronger isolation | Weaker isolation |
| Can run a different operating system | Must match the host's kernel type |

VMs suit workloads that need strong separation or different operating systems. Containers suit microservices that are deployed and scaled often. The two are often combined by running containers inside VMs.

**Marking points:** definition 2 · Type 1 vs 2 with examples 3 · VM vs container 4 · when to use each 1

</details>
