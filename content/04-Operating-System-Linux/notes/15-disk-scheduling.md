# 15. Disk Scheduling

A hard disk (HDD) has a **head** that moves from track to track. Like a lift: the less it moves, the faster it serves. **Disk scheduling** decides which request to serve next.

Head at 50, queue 30, 85, 10, 60, tracks 0–99, head moving upward:

| Algorithm | Rule | Path | Total head movement |
|---|---|---|---|
| FCFS | First come, first served | 50→30→85→10→60 | 20+55+75+50 = **200** |
| SSTF | Shortest seek time first: nearest request next | 50→60→85→30→10 | **110** |
| SCAN | Lift (elevator): go to the end of the disk, then reverse | 50→60→85→**99**→30→10 | **138** |
| C-SCAN | Go to the end, jump back to the start, go up again | 50→60→85→99→**0**→10→30 | **178** |
| LOOK | Like SCAN, but turn at the last **request**, not the disk end | 50→60→85→30→10 | **110** |
| C-LOOK | Like C-SCAN, but only up to the last request | 50→60→85→10→30 | **130** |

- With SSTF, far-away requests can **starve**.
- C-SCAN gives everyone a more uniform waiting time.
- Some books do not count C-SCAN's 99→0 return jump. In the exam, write a note: "the return jump is counted".
- **An SSD has no head**, so disk scheduling is not needed for it.

## In depth

### Hard disk structure

- **Platters:** circular disks coated with magnetic material; both surfaces store data. A **read-write head** floats just above each surface, attached to a **disk arm** that moves all heads together.
- **Track:** one concentric circle on a surface. **Sector:** the smallest unit the disk reads/writes (traditionally **512 bytes**, now often **4 KB** "Advanced Format").
- **Cylinder:** the set of tracks at the same arm position on all surfaces.
- The disk is addressed as a one-dimensional array of **logical blocks** (**LBA**, logical block addressing); block 0 is the first sector of the first track on the outermost cylinder. The older scheme was **CHS** (cylinder–head–sector).
- **Head crash:** the head touches the surface, damaging it; usually unrepairable.

**Capacity = surfaces × tracks per surface × sectors per track × bytes per sector**
Example: 4 platters (8 surfaces), 1,000 tracks per surface, 500 sectors per track, 512 B per sector → 8 × 1000 × 500 × 512 = 2,048,000,000 B ≈ **2.05 GB** (≈ 1.91 GiB).

### Disk access time

**Access time = seek time + rotational latency + transfer time**
- **Seek time:** time to move the arm to the right cylinder. The largest part, and the part disk scheduling reduces.
- **Rotational latency:** time for the wanted sector to rotate under the head. **Average = half a rotation.**
- **Transfer time:** time to actually read/write the data = data size / transfer rate.
- **Positioning time (random-access time)** = seek time + rotational latency.

Example: 7,200 RPM, average seek 5 ms, transfer rate 100 MB/s, read 4 KB:
- One rotation = 60 / 7200 s = 8.33 ms → average rotational latency = **4.17 ms**
- Transfer = 4,096 B / 100,000,000 B/s ≈ **0.04 ms**
- Access time ≈ 5 + 4.17 + 0.04 ≈ **9.21 ms**

So seek and rotation dominate; transferring the data itself is tiny. **Disk bandwidth** = total bytes transferred / total time from the first request to the end of the last transfer.

### More on disk scheduling

- **SSTF** is like SJF: it greatly reduces head movement but isn't optimal and can **starve** far requests.
- **SCAN** (elevator) and **C-SCAN** perform better under **heavy load** and avoid starvation. **C-SCAN** treats the cylinders as a circular list and gives a **more uniform wait time**.
- **LOOK / C-LOOK** are the practical versions of SCAN / C-SCAN.
- **N-step SCAN:** split the queue into sub-queues of length N and serve one sub-queue at a time with SCAN; new requests go into another sub-queue. Prevents **arm stickiness** (one area monopolizing the head). **F-SCAN:** two queues; while one is served, new requests fill the other.
- **Linux I/O schedulers:** **mq-deadline** (separate read and write queues with deadlines, avoids starvation), **BFQ** (budget fair queueing), **Kyber**, **none (NOOP)** — just FIFO, used for **SSDs and NVMe**, where there's no seek time. The older CFQ (completely fair queueing) was the default before.
- The OS usually schedules in software, but the disk controller also reorders requests internally (**NCQ**, native command queueing).

### SSD and NVM devices

- **SSD (solid-state drive)** = nonvolatile memory (**NAND flash**). No moving parts: no seek time, no rotational latency, much faster, less power, more expensive per GB.
- NAND can be **read and written in pages** but must be **erased in blocks** (many pages), and it can't overwrite in place.
- Each block wears out after a limited number of **program/erase (P/E) cycles**.
- **FTL (flash translation layer):** the controller maps logical blocks to physical pages, since data moves around.
- **Wear leveling:** spreads writes evenly over all blocks so none wears out early.
- **Garbage collection:** copies the valid pages out of a block so the block can be erased and reused. **Over-provisioning:** extra hidden space (≈ 20%) kept for this.
- **TRIM:** the OS tells the SSD which blocks are no longer used (deleted files), so garbage collection doesn't copy useless data.
- Interfaces: **SATA** (shared with HDDs, ~600 MB/s), **NVMe** over **PCIe** (directly on the PCIe bus, several GB/s, many parallel queues).

### Disk attachment

- **Host-attached storage:** connected directly through local I/O ports: SATA, SAS, USB, **NVMe**, Fibre Channel.
- **NAS (network-attached storage):** a storage device accessed **over a LAN** using file-level protocols: **NFS** (UNIX/Linux), **SMB/CIFS** (Windows). Looks like a shared folder.
- **SAN (storage-area network):** a **private, dedicated** high-speed network between servers and storage units, giving **block-level** access, using Fibre Channel or **iSCSI** (SCSI over IP). Looks like a local disk to the server.
- **Cloud storage:** accessed over the internet through APIs (Amazon S3, Google Drive).

### Disk management

- **Low-level (physical) formatting:** divides the disk into sectors with a header, data area and trailer (with an **ECC**, error-correcting code). Done at the factory.
- **Partitioning:** dividing the disk into one or more groups of blocks (MBR or GPT partition table, [note 02](02-boot-process.md)).
- **Logical formatting (making a file system):** writes the file-system structures (free-space map, empty root directory): `mkfs.ext4`, `format`.
- **Raw disk:** a partition used without a file system (some databases and swap use it).
- **Boot block:** holds the bootstrap loader (MBR on BIOS systems, EFI system partition on UEFI).
- **Bad blocks:** defective sectors. Handled by **sector sparing (forwarding)**: the controller replaces a bad sector with a spare one, or **sector slipping**: shift sectors down to free up the spare next to the bad one.
- **Swap-space management:** swap can be a file in a normal file system (easy, slower) or a separate **raw partition** (faster). Linux: swap partition or swap file (`swapon`, `mkswap`); Windows: `pagefile.sys`.

### RAID (Redundant Array of Independent Disks)

Combines several disks to improve **reliability** (redundancy) and/or **performance** (parallelism).
- **Striping:** spreading data across disks. **Bit-level** = each bit of a byte on a different disk; **block-level** = consecutive blocks on different disks. Improves throughput.
- **Mirroring:** writing every block to two disks. Improves reliability.
- **Parity:** an extra block computed with **XOR** of the data blocks; if one disk fails, its data is rebuilt by XORing the rest.

| Level | Technique | Min disks | Usable capacity (n disks of size C) | Survives | Notes |
|---|---|---|---|---|---|
| **RAID 0** | Block striping, **no redundancy** | 2 | n × C | **0 failures** | Fastest; one disk dies → all data lost |
| **RAID 1** | **Mirroring** | 2 | C (half of total) | 1 (per mirror pair) | Fast reads, simple; 50% space overhead |
| RAID 2 | Bit-level striping + Hamming code ECC | — | — | 1 | Obsolete |
| RAID 3 | Byte-level striping + **dedicated** parity disk | 3 | (n − 1) × C | 1 | Good for large sequential transfers |
| RAID 4 | Block-level striping + **dedicated** parity disk | 3 | (n − 1) × C | 1 | Parity disk is a write **bottleneck** |
| **RAID 5** | Block-level striping + **distributed** parity | **3** | (n − 1) × C | **1** | Most common balance of speed, capacity and safety |
| **RAID 6** | Like RAID 5 with **two** independent parity blocks (P + Q) | **4** | (n − 2) × C | **2** | Safer for large arrays; slower writes |
| **RAID 10 (1+0)** | **Mirror** pairs, then **stripe** across the pairs | **4** | n × C / 2 | 1 per mirror pair (up to n/2 if in different pairs) | Fast and reliable; databases |
| RAID 01 (0+1) | Stripe sets, then mirror the stripe sets | 4 | n × C / 2 | 1 (fragile) | Less robust than RAID 10 |

Examples: 4 disks of 2 TB → RAID 0 = 8 TB, RAID 1 (as two mirror pairs = RAID 10) = 4 TB, RAID 5 = 6 TB, RAID 6 = 4 TB.

- **Hot spare:** an idle disk that automatically replaces a failed one; the array then **rebuilds** onto it.
- RAID can be done in **hardware** (a RAID controller) or **software** (Linux `mdadm`, Windows Storage Spaces).
- **RAID is not a backup:** it doesn't protect against deleting a file, malware or fire.
- **MTBF / mean time to data loss:** with mirroring, data is lost only if the second disk fails before the first is replaced, so reliability rises dramatically.

## Self-check (without looking)

- [ ] What is the difference between SCAN and LOOK?
- [ ] Which algorithm can cause starvation?
- [ ] Why is disk scheduling not needed for an SSD?
- [ ] Write the access-time formula. A 7,200 RPM disk: what is the average rotational latency? (4.17 ms)
- [ ] 8 surfaces, 1,000 tracks, 500 sectors per track, 512 B per sector: capacity? (≈ 2.05 GB)
- [ ] What are wear leveling and TRIM?
- [ ] NAS vs SAN: file-level or block-level?
- [ ] 4 disks of 2 TB: usable space in RAID 0, 5, 6 and 10? (8, 6, 4, 4 TB)
- [ ] Which RAID level has no redundancy? Which survives two disk failures?
- [ ] Why is RAID 4 slower on writes than RAID 5?

## Practice

- [ ] Written: [written-01](../written-01.md) Q15
- [ ] MCQ: [set 5](../mcq-05.md) question 32–35

---

[← Page Replacement: FIFO, LRU, Optimal](14-page-replacement.md) · [Index](../README.md) · [File System →](16-file-system.md)
