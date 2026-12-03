# Cloud Computing & Data Center — MCQ Set 02: RAID, storage, backup, DR & data center operations

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which RAID level stripes data across disks with no redundancy, giving the best performance but no fault tolerance?
- a) RAID 1
- b) RAID 5
- c) RAID 6
- d) RAID 0

**2.** RAID 1 provides redundancy through:
- a) Striping
- b) Mirroring
- c) Distributed parity
- d) Hamming code

**3.** RAID 5 uses block-level striping with:
- a) Mirroring only
- b) A dedicated parity disk
- c) Double distributed parity
- d) Distributed parity, needing at least 3 disks

**4.** How many simultaneous disk failures can a RAID 6 array survive without losing data?
- a) 0
- b) 1
- c) 2
- d) 3

**5.** Five 4 TB disks are configured as RAID 5. What is the usable capacity?
- a) 20 TB
- b) 16 TB
- c) 12 TB
- d) 10 TB

**6.** Six 2 TB disks are configured as RAID 6. What is the usable capacity?
- a) 10 TB
- b) 6 TB
- c) 12 TB
- d) 8 TB

**7.** Eight 1 TB disks are configured as RAID 10. What is the usable capacity?
- a) 4 TB
- b) 7 TB
- c) 6 TB
- d) 8 TB

**8.** What is the storage efficiency (usable ÷ raw capacity) of a RAID 5 array built from 4 identical disks?
- a) 50%
- b) 66.7%
- c) 100%
- d) 75%

**9.** A RAID 10 array has four disks. D1 and D2 form mirror pair A; D3 and D4 form mirror pair B; the two pairs are striped. Which simultaneous two-disk failure causes data loss?
- a) D1 and D3
- b) D2 and D4
- c) D1 and D2
- d) D2 and D3

**10.** In one stripe of a RAID array, the data blocks and parity are:

```
D1 = 1011
D2 = 0110
P  = D1 XOR D2
```

What is the parity block P?
- a) 1101
- b) 0010
- c) 1111
- d) 0110

**11.** A clerk accidentally deletes a folder on a file server that uses RAID 1. Why can't the RAID array bring the folder back?
- a) RAID 1 copies the deletion to both disks immediately; RAID protects against disk failure, not against deletion
- b) RAID 1 has no redundancy
- c) The parity disk has failed
- d) RAID 1 needs at least 4 disks to recover files

**12.** Which backup type takes the longest to create but gives the fastest, simplest restore?
- a) Full
- b) Incremental
- c) Differential
- d) Snapshot

**13.** An incremental backup copies:
- a) All selected data every time
- b) Only data changed since the last full backup
- c) Only operating-system files
- d) Only data changed since the last backup of any type

**14.** Which backup type copies all data changed since the last full backup, so each day's backup grows larger until the next full backup?
- a) Incremental
- b) Differential
- c) Mirror
- d) Synthetic full

**15.** A server gets a full backup on Sunday night and an incremental backup every night from Monday to Thursday. It fails on Thursday afternoon, before that night's backup. How many backup sets are needed to restore the latest data?
- a) 1
- b) 2
- c) 4
- d) 5

**16.** The same server instead gets a full backup on Sunday night and a differential backup every night from Monday to Thursday. It fails on Thursday afternoon, before that night's backup. How many backup sets are needed to restore the latest data?
- a) 2
- b) 4
- c) 3
- d) 1

**17.** A storage snapshot is best described as:
- a) An off-site copy on tape
- b) A point-in-time copy of a volume's or VM's state
- c) A RAID level
- d) Continuous replication to a DR site

**18.** A bank's policy says no more than 15 minutes of transaction data may be lost after a disaster. This 15-minute figure is the:
- a) RTO
- b) MTTR
- c) RPO
- d) MTBF

**19.** The core banking system must be back in service within 2 hours of any outage. This 2-hour figure is the:
- a) RPO
- b) RTO
- c) MTBF
- d) PUE

**20.** Which disaster-recovery site is fully equipped, with data replicated in near real time, so it can take over within minutes to hours at the highest cost?
- a) Cold site
- b) Warm site
- c) Hot site
- d) Mobile site

**21.** A DR facility that has only floor space, power, cooling and network cabling, with no ready servers, is a:
- a) Hot site
- b) Warm site
- c) Mirrored site
- d) Cold site

**22.** Which data center tier is fault tolerant, with a commonly cited availability of 99.995%?
- a) Tier I
- b) Tier II
- c) Tier III
- d) Tier IV

**23.** Which data center tier is "concurrently maintainable" — any component can be taken down for maintenance without shutting down IT equipment — but is not fully fault tolerant?
- a) Tier III
- b) Tier I
- c) Tier II
- d) Tier IV

**24.** A data center draws 1,800 kW in total, of which 1,200 kW goes to IT equipment. What is its PUE?
- a) 0.67
- b) 1.5
- c) 600
- d) 3.0

**25.** Which UPS type always powers the load through its inverter (AC → DC → AC), giving zero transfer time when mains power fails?
- a) Offline (standby)
- b) Line-interactive
- c) Online double-conversion
- d) Ferroresonant

**26.** A service promises 99.99% availability. What is the maximum downtime per year?
- a) About 8.76 hours
- b) About 52.6 minutes
- c) About 5.26 minutes
- d) About 3.65 days

**27.** A load balancer sends each new request to the server that currently has the fewest active sessions. Which algorithm is this?
- a) Round robin
- b) IP hash
- c) Least connections
- d) Weighted round robin

**28.** Two database servers are configured so that one handles all traffic while the other stays on standby and takes over when the first stops sending heartbeats. This is:
- a) An active–passive failover cluster
- b) An active–active cluster
- c) RAID 0
- d) Horizontal scaling

**29.** Which storage provides block-level access over a dedicated network using Fibre Channel or iSCSI, so that servers see it as local disks?
- a) NAS
- b) SAN
- c) DAS
- d) Object storage

**30.** Branch staff need shared folders on a storage device attached to the existing Ethernet LAN, accessed through SMB/NFS. Which storage type fits?
- a) NAS
- b) SAN
- c) DAS
- d) CDN

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | d | RAID 0 = striping only: fastest, 100% capacity, zero failures tolerated |
| 2 | b | RAID 1 writes identical data to two (or more) disks |
| 3 | d | RAID 5 spreads parity across all disks (min 3). A dedicated parity disk is RAID 3/4; double parity is RAID 6 |
| 4 | c | RAID 6 keeps two independent parity blocks per stripe → survives any 2 failures |
| 5 | b | (N − 1) × S = (5 − 1) × 4 = 16 TB |
| 6 | d | (N − 2) × S = (6 − 2) × 2 = 8 TB. (10 = RAID 5, 6 = RAID 10, 12 = RAID 0) |
| 7 | a | Half the disks hold mirror copies: 8 / 2 × 1 = 4 TB |
| 8 | d | (N − 1) / N = 3/4 = 75% |
| 9 | c | D1 and D2 are the same mirror pair, so both copies of that half of the data are gone. One failure in each pair (a, b, d) is survivable |
| 10 | a | Bitwise XOR: 1⊕0 = 1, 0⊕1 = 1, 1⊕1 = 0, 1⊕0 = 1 → 1101. Any lost block = XOR of the remaining ones |
| 11 | a | RAID is not backup: mirroring replicates deletions, corruption and ransomware instantly |
| 12 | a | Full backup copies everything (slow, large) but restore needs only that one set |
| 13 | d | Incremental = since the last backup of any type (full or incremental). b describes differential |
| 14 | b | Differential = cumulative since last full; restore needs full + latest differential |
| 15 | c | Sunday full + Monday + Tuesday + Wednesday incrementals = 4 sets (Thursday's backup never ran) |
| 16 | a | Sunday full + Wednesday's differential (it already contains Monday–Wednesday changes) = 2 sets |
| 17 | b | Snapshot = point-in-time image, usually copy-on-write; quick rollback, but normally on the same storage, so not a substitute for off-site backup |
| 18 | c | RPO = maximum tolerable data loss measured in time; it drives backup/replication frequency |
| 19 | b | RTO = maximum tolerable downtime before service is restored |
| 20 | c | Hot site = ready to run with current data; most expensive, fastest recovery |
| 21 | d | Cold site = empty facility with basic infrastructure; cheapest, slowest (days to weeks). Warm site has some hardware |
| 22 | d | Tier IV: fault tolerant, 2N redundancy, multiple active paths, ~99.995% (≈ 26 min/year) |
| 23 | a | Tier III: N + 1, multiple paths with one active, ~99.982%. Concurrently maintainable but a fault can still cause downtime |
| 24 | b | PUE = total facility power / IT power = 1800 / 1200 = 1.5 (ideal is 1.0; 0.67 is DCiE) |
| 25 | c | Online UPS continuously converts power, so the load never sees a switchover |
| 26 | b | 0.0001 × 525,600 min ≈ 52.6 min. 99.9% ≈ 8.76 h, 99.999% ≈ 5.26 min, 99% ≈ 3.65 days |
| 27 | c | Least connections tracks active connections per server. IP hash pins a client to a server |
| 28 | a | Active–passive: standby idle until heartbeat loss triggers failover. Active–active: both serve traffic |
| 29 | b | SAN = block-level over FC/iSCSI, presented as LUNs. NAS is file-level; DAS is attached to one server |
| 30 | a | NAS = file-level sharing over the existing IP LAN using SMB/CIFS or NFS |

</details>
