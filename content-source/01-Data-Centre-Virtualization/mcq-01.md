# Data Centre and Virtualization — MCQ Set 01

> 20 questions · ~14 minutes · write your answers on the line at the bottom, then open the key.

**1.** A load needs six cooling units to run. The site installs seven. This redundancy is called:
- a) 2N
- b) N+1
- c) N
- d) 2(N+1)

**2.** A technician must replace a power path while all servers stay on. What is the lowest tier designed for this?
- a) Tier I
- b) Tier II
- c) Tier III
- d) Tier IV

**3.** A facility draws 1200 kW, of which 800 kW reaches the IT equipment. Its PUE is:
- a) 0.67
- b) 1.20
- c) 1.33
- d) 1.50

**4.** In a cold aisle, which sides of the racks face each other?
- a) The fronts of both rows
- b) The backs of both rows
- c) One front and one back
- d) The side panels of both rows

**5.** Which device keeps servers powered while the generator is still starting?
- a) ATS
- b) PDU
- c) UPS
- d) CRAC

**6.** Six 2 TB disks are configured as RAID 6. The usable capacity is:
- a) 12 TB
- b) 10 TB
- c) 6 TB
- d) 8 TB

**7.** In a RAID 5 stripe the data blocks are 1010 and 0111. The parity block is:
- a) 1101
- b) 0010
- c) 1111
- d) 0101

**8.** RAID 5 spreads parity over all disks, unlike RAID 4, mainly to:
- a) Survive a second disk failure
- b) Avoid a parity disk bottleneck
- c) Increase the usable capacity
- d) Remove the need for rebuilds

**9.** A database performs many small random writes and must survive a disk failure. The best choice is:
- a) RAID 0
- b) RAID 5
- c) RAID 6
- d) RAID 10

**10.** Five 3 TB disks are used: four in a RAID 5 array and one as hot spare. The usable capacity is:
- a) 9 TB
- b) 12 TB
- c) 15 TB
- d) 6 TB

**11.** A server sees remote storage as a raw local disk and formats it itself. The storage is a:
- a) NAS using NFS
- b) NAS using SMB
- c) SAN using iSCSI
- d) Web share using HTTP

**12.** Full backup on Friday, incremental every other night. The disk fails on Tuesday morning. How many backup sets are needed to restore?
- a) 2
- b) 3
- c) 4
- d) 5

**13.** With the same schedule but **differential** backups, how many sets are needed?
- a) 2
- b) 3
- c) 4
- d) 5

**14.** Which backup type leaves the archive bit set after copying a file?
- a) Full only
- b) Incremental only
- c) Differential only
- d) Both full and incremental

**15.** A bank can accept losing at most 15 minutes of transactions. This statement defines the:
- a) RTO
- b) RPO
- c) MTTR
- d) MTBF

**16.** A site has racks, power and cooling but no servers installed. It is a:
- a) Hot site
- b) Warm site
- c) Mirror site
- d) Cold site

**17.** Two servers, each 90% available, run in parallel and either can serve users. The combined availability is:
- a) 81%
- b) 90%
- c) 99%
- d) 99.9%

**18.** The link between two cluster nodes breaks and both become active. This condition is called:
- a) Failback
- b) Split brain
- c) VM sprawl
- d) Heartbeat

**19.** Which of these is a Type 2 hypervisor?
- a) Oracle VirtualBox
- b) VMware ESXi
- c) Microsoft Hyper-V
- d) Citrix XenServer

**20.** Containers usually start faster than virtual machines because they:
- a) Use a Type 1 hypervisor
- b) Always run from memory
- c) Contain a smaller kernel
- d) Share the host's kernel

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | N = 6, plus one spare unit |
| 2 | c | Tier III is concurrently maintainable; Tier IV also does it but is not the lowest |
| 3 | d | 1200 ÷ 800 = 1.5 |
| 4 | a | Servers draw cool air in at the front |
| 5 | c | The UPS supplies battery power; the ATS only switches the source |
| 6 | d | (6 − 2) × 2 = 8 TB |
| 7 | a | 1010 XOR 0111 = 1101 |
| 8 | b | With a dedicated parity disk, every write has to update that one disk |
| 9 | d | No parity calculation: write penalty 2, against 4 for RAID 5 and 6 for RAID 6 |
| 10 | a | (4 − 1) × 3 = 9 TB; the hot spare adds nothing |
| 11 | c | Block access = SAN; NAS gives file access |
| 12 | c | Friday full + Saturday, Sunday and Monday incrementals |
| 13 | a | Friday full + Monday differential |
| 14 | c | Full and incremental clear the bit; differential leaves it set |
| 15 | b | RPO = acceptable data loss, measured in time |
| 16 | d | Only space, power and cooling are ready |
| 17 | c | 1 − (0.1 × 0.1) = 0.99 |
| 18 | b | A quorum prevents it |
| 19 | a | VirtualBox runs on a host operating system; the others are bare metal |
| 20 | d | No operating system has to boot; a container has no kernel of its own |

</details>
