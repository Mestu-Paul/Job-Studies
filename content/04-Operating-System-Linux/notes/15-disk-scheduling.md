# 15. Disk Scheduling

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## How a hard disk is built

### What happens

A hard disk drive (HDD) stores data on **platters**: flat, round disks coated with magnetic material. A drive usually has several platters stacked on one spindle, and data is stored on **both surfaces** of each platter. The platters spin all the time, typically 5,400 or 7,200 times a minute (**RPM**, rotations per minute).

For each surface there's a **read-write head**, which floats a tiny distance above the surface without touching it. All the heads are attached to one **disk arm**, so they all move together, in and out across the platters.

Each surface is divided into rings called **tracks**, one inside the other, like the rings of a tree. Each track is divided into small pieces called **sectors**. A sector is the smallest amount the disk can read or write at once. Traditionally a sector is **512 bytes**; newer disks use **4 KB** sectors (called "Advanced Format").

Because the heads move together, when the arm is at one position, each head is over the same track number on its own surface. The set of all tracks at one arm position is called a **cylinder**.

![Top view of a platter with tracks, a sector, the read-write head and the disk arm; side view of three stacked platters with one head per surface and a cylinder marked](../images/disk-structure.svg)

To read a sector, two things must happen: the arm must move the head to the right track, and the platter must turn until the right sector passes under the head.

The OS doesn't deal with cylinders and sectors directly. The disk presents itself as a simple numbered list of blocks: block 0, block 1, block 2, and so on. This is **LBA (logical block addressing)**. Block 0 is the first sector of the first track on the outermost cylinder, and the disk controller translates each block number to the physical location. The older scheme, where the OS gave the cylinder, head and sector numbers itself, was **CHS**.

If a head ever touches the spinning surface, it scrapes off the magnetic coating. This is a **head crash**, and the damaged data usually can't be recovered.

### Working out capacity

The capacity is simply the number of surfaces × tracks per surface × sectors per track × bytes per sector.

Example: 4 platters, so 8 surfaces. Each surface has 1,000 tracks, each track has 500 sectors, and each sector holds 512 bytes.
- 8 × 1,000 = 8,000 tracks in total.
- 8,000 × 500 = 4,000,000 sectors.
- 4,000,000 × 512 = 2,048,000,000 bytes, about **2.05 GB** (or about 1.91 GiB, if you count 1 GiB as 2³⁰ bytes).

### Key points

- **Platter** surfaces hold data; one **read-write head** per surface; all heads on one **disk arm**.
- **Track** = one ring on a surface. **Sector** = smallest unit read/written (512 B, or 4 KB). **Cylinder** = the tracks at the same arm position on all surfaces.
- **LBA:** the disk appears as a numbered list of blocks. The older scheme was **CHS** (cylinder–head–sector).
- **Head crash:** the head touches the surface; usually unrecoverable.
- **Capacity = surfaces × tracks per surface × sectors per track × bytes per sector.** 8 × 1000 × 500 × 512 ≈ **2.05 GB**.

## How long a disk access takes

### What happens

Reading one block from an HDD takes three steps, one after another:

1. **Seek time:** the arm moves the head to the right cylinder. This is the slowest part, several milliseconds, because the arm is a physical object that has to speed up, move and stop.
2. **Rotational latency:** the head is over the right track, but it has to wait for the right sector to spin round under it. Sometimes the sector is just arriving, sometimes it has just passed and needs almost a full turn. On **average**, the wait is **half a rotation**.
3. **Transfer time:** the sector passes under the head and the data is read. This takes the size of the data ÷ the transfer rate.

So **access time = seek time + rotational latency + transfer time**. Seek time plus rotational latency together are also called the **positioning time** (or random-access time).

Example: a 7,200 RPM disk, average seek time 5 ms, transfer rate 100 MB/s, reading 4 KB.
- The disk turns 7,200 times a minute, which is 120 times a second, so one rotation takes 1 ÷ 120 s = 8.33 ms. The average rotational latency is half of that: **4.17 ms**.
- Transfer: 4,096 bytes ÷ 100,000,000 bytes per second ≈ **0.04 ms**.
- Access time ≈ 5 + 4.17 + 0.04 = **9.21 ms**.

Notice that reading the data itself takes almost no time. Nearly all of the 9 ms is spent moving the arm and waiting for the platter. That's why the OS tries hard to reduce the arm's movement, which is what disk scheduling is about.

**Disk bandwidth** measures overall speed: the total number of bytes transferred, divided by the total time from the first request until the last transfer is finished.

### Key points

- **Access time = seek time + rotational latency + transfer time.**
- **Seek time:** moving the arm to the right cylinder. The largest part, and what disk scheduling reduces.
- **Rotational latency:** waiting for the sector to turn under the head. Average = **half a rotation**.
- **Transfer time** = data size ÷ transfer rate.
- **Positioning time** = seek + rotational latency.
- 7,200 RPM: one rotation 8.33 ms, average latency **4.17 ms**. With 5 ms seek and 4 KB at 100 MB/s, access ≈ **9.21 ms**.
- **Disk bandwidth** = total bytes ÷ total time from the first request to the end of the last transfer.

## Disk scheduling algorithms

### What happens

Many processes send read and write requests to the disk, and they wait in a queue. Each request is for a particular cylinder (in exam questions, usually called a "track"). The disk can only serve one at a time, and every time it moves the head from one track to another, that costs seek time. **Disk scheduling** decides **which request to serve next**, to keep the total head movement small.

We'll run every algorithm on the same example:
- The disk has tracks **0 to 99**.
- The head is at track **50**, and it was last moving **upward** (towards 99).
- The queue holds requests for tracks **30, 85, 10, 60**, in the order they arrived.

For each algorithm we add up the distance the head travels between stops. The distance between two tracks is just the difference between their numbers, for example from 50 to 30 is 20 tracks.

#### FCFS (First Come, First Served)

**Rule:** serve requests in the order they arrived.

The head goes 50 to 30 (20 tracks), then 30 to 85 (55), then 85 to 10 (75), then 10 to 60 (50). Total = 20 + 55 + 75 + 50 = **200** tracks.

It's fair and simple, but the head swings wildly back and forth across the disk.

#### SSTF (Shortest Seek Time First)

**Rule:** always go to the pending request **closest** to where the head is now.

- At 50, the distances are: 30 is 20 away, 85 is 35 away, 10 is 40 away, 60 is 10 away. The closest is **60** (10 tracks).
- At 60, the remaining ones are 30 (30 away), 85 (25 away) and 10 (50 away). The closest is **85** (25 tracks).
- At 85, the remaining are 30 (55 away) and 10 (75 away). Go to **30** (55 tracks).
- At 30, only 10 is left. Go to **10** (20 tracks).

Total = 10 + 25 + 55 + 20 = **110** tracks.

SSTF is like SJF in CPU scheduling. It cuts head movement a lot, but it's not always the best possible order. And it has a serious problem: if new requests keep arriving near the head's current position, a request far away keeps getting skipped and may wait forever. This is **starvation**.

#### SCAN (elevator algorithm)

**Rule:** the head keeps moving in one direction, serving every request it passes, until it reaches the **end of the disk**. Then it reverses and serves the requests on the way back. A lift (elevator) in a building works the same way, which is why it's also called the **elevator algorithm**.

The head is moving up from 50. Going up it serves 60, then 85, and keeps going to the end of the disk, track **99**. That's 50 to 99 = 49 tracks. Then it reverses and comes down, serving 30 and then 10. That's 99 to 10 = 89 tracks. Total = 49 + 89 = **138** tracks.

#### C-SCAN (Circular SCAN)

**Rule:** like SCAN, but the head serves requests **only while moving in one direction**. When it reaches the end of the disk, it **jumps straight back to the start** (track 0) without serving anything on the way, and starts moving up again.

The head goes up from 50, serving 60 and 85, to the end at 99: 49 tracks. Then it jumps from 99 back to 0: 99 tracks. Then it moves up again, serving 10 and then 30: 30 tracks. Total = 49 + 99 + 30 = **178** tracks.

Why do this? With SCAN, a request just behind the head when it turns around gets served quickly, while a request at the far end has to wait for a whole trip there and back. C-SCAN treats the tracks as a circle, so every request waits about the same amount of time. It gives a **more uniform waiting time**.

Some books don't count the return jump (99 to 0) as head movement, which would make the total 79. In an exam, write down which way you counted it, for example "the return jump is counted".

#### LOOK

**Rule:** like SCAN, but the head only goes as far as the **last request** in that direction, not to the end of the disk. It "looks" ahead, sees there's nothing more, and turns around.

The head goes up from 50, serving 60 and 85. There's nothing above 85, so it turns around there instead of going on to 99: 35 tracks. Then it comes down to 30 and 10: 85 to 10 = 75 tracks. Total = 35 + 75 = **110** tracks.

#### C-LOOK

**Rule:** like C-SCAN, but the head only goes up to the **last request**, then jumps back to the **lowest pending request**, not to track 0.

The head goes up from 50, serving 60 and 85: 35 tracks. It jumps from 85 down to 10, the lowest request: 75 tracks. Then it goes up to 30: 20 tracks. Total = 35 + 75 + 20 = **130** tracks.

### Other algorithms and real systems

**SCAN and C-SCAN** do better than the others when the disk is **heavily loaded**, and they don't cause starvation, because the head always sweeps over every track. **LOOK and C-LOOK** are the forms actually used, since there's no point travelling to the end of the disk when there are no requests there.

**N-step SCAN.** With SCAN, if a process keeps sending requests for the track the head is on, the head can get stuck in that area. This is called **arm stickiness**. N-step SCAN splits the queue into smaller queues of N requests each, and serves one small queue completely with SCAN before moving to the next. New requests go into a different small queue, so they can't keep the head stuck. **F-SCAN** is the same idea with exactly two queues: while one queue is being served, new requests go into the other.

**Linux** chooses an I/O scheduler for each disk:
- **mq-deadline** keeps separate queues for reads and writes and gives each request a deadline, so none starves.
- **BFQ** (budget fair queueing) shares disk time fairly between processes.
- **Kyber** is designed for fast devices.
- **none** (also called NOOP) just serves requests in arrival order. It's used for **SSDs and NVMe drives**, which have no head to move.
- The older **CFQ** (completely fair queueing) was the default before.

The disk itself also reorders the requests it receives, using **NCQ (native command queuing)**.

### Key points

- **Disk scheduling** decides which request to serve next, to reduce total head movement.
- Head at 50, queue 30, 85, 10, 60, tracks 0–99, moving up:

| Algorithm | Rule | Order served | Total |
|---|---|---|---|
| FCFS | Arrival order | 30, 85, 10, 60 | **200** |
| SSTF | Nearest request next | 60, 85, 30, 10 | **110** |
| SCAN | Sweep to the disk end, reverse | 60, 85, (99), 30, 10 | **138** |
| C-SCAN | Sweep to the end, jump to 0, sweep up again | 60, 85, (99), (0), 10, 30 | **178** |
| LOOK | Like SCAN, turn at the last request | 60, 85, 30, 10 | **110** |
| C-LOOK | Like C-SCAN, only up to the last request | 60, 85, 10, 30 | **130** |

- **SSTF** can cause **starvation**.
- **SCAN / C-SCAN:** good under heavy load, no starvation. **C-SCAN:** more uniform waiting time.
- **LOOK / C-LOOK** are the practical versions of SCAN / C-SCAN.
- **N-step SCAN** and **F-SCAN** prevent **arm stickiness**.
- Linux schedulers: **mq-deadline**, **BFQ**, **Kyber**, **none/NOOP** (for SSD and NVMe). Older default: CFQ.
- **An SSD has no head**, so it doesn't need disk scheduling.

## SSDs and flash storage

### What happens

An **SSD (solid-state drive)** stores data in **NAND flash** memory chips. It has no platters, no arm and no head: nothing moves. So there's no seek time and no rotational latency. An SSD is much faster than an HDD, uses less power and isn't harmed by being dropped, but it costs more per GB. Since there's no head to move, the order of requests doesn't matter much, and disk scheduling isn't needed.

Flash memory has some unusual rules, and the SSD's controller has to work around them:

- Data is read and written in units called **pages** (a few KB each), but it can only be **erased** in much bigger units called **blocks** (many pages together).
- A page **can't be overwritten** in place. To change data, the new version has to be written to a fresh, empty page, and the old page is marked as invalid.
- Each block can only be erased a limited number of times before it wears out. These are called **program/erase (P/E) cycles**.

Because data keeps moving to new pages, the OS's block numbers can't map to fixed places in the chips. The SSD's controller keeps a map from each logical block number to the physical page where the data currently is. This map is the **FTL (flash translation layer)**.

The controller does three more things to keep the drive working:
- **Wear leveling:** it spreads writes evenly over all blocks, so that no block wears out much earlier than the others.
- **Garbage collection:** over time, blocks fill up with a mix of valid pages and invalid (old) pages. To reuse such a block, the controller copies its valid pages somewhere else and then erases the whole block. To always have room for this, the SSD keeps some extra space hidden from the user, often around 20%. This is **over-provisioning**.
- **TRIM:** when you delete a file, the file system just marks its blocks as free, and the SSD doesn't know. It would keep copying that deleted data during garbage collection. The **TRIM** command lets the OS tell the SSD which blocks are no longer in use, so it can skip them.

SSDs connect in two main ways:
- **SATA**, the same connection HDDs use, limited to about 600 MB/s.
- **NVMe**, which connects the SSD directly to the **PCIe** bus. It reaches several GB/s and supports many parallel request queues.

### Key points

- **SSD** = **NAND flash**; no moving parts, so **no seek time and no rotational latency**; faster, lower power, more expensive per GB.
- Read and write in **pages**, erase in **blocks**; **no overwrite in place**; blocks wear out after limited **P/E cycles**.
- **FTL:** maps logical blocks to physical pages.
- **Wear leveling:** spread writes evenly. **Garbage collection:** copy valid pages out, then erase the block. **Over-provisioning:** hidden spare space (about 20%).
- **TRIM:** the OS tells the SSD which blocks are no longer used.
- **SATA** (about 600 MB/s) vs **NVMe** over **PCIe** (several GB/s, many queues).

## How storage is attached

### What happens

There are several ways a computer can get to its storage:

- **Host-attached storage:** the disk is connected directly to the computer through a local port, such as SATA, SAS, USB, NVMe or Fibre Channel.
- **NAS (network-attached storage):** a storage box on the **ordinary local network (LAN)**. Computers ask it for **files**, using a file-sharing protocol: **NFS** on UNIX and Linux, **SMB/CIFS** on Windows. To the user it looks like a shared folder. Because it works at the **file level**, the NAS manages the file system itself.
- **SAN (storage-area network):** a **separate, private, high-speed network** used only to connect servers to storage. The servers ask for **blocks**, not files, using Fibre Channel or **iSCSI** (the SCSI disk commands sent over IP). To each server, its SAN storage looks like a **local disk**, and the server puts its own file system on it. This is **block-level** access.
- **Cloud storage:** storage reached **over the internet** through an API, such as Amazon S3 or Google Drive.

The key difference for exams: **NAS gives file-level access over the normal LAN; SAN gives block-level access over its own dedicated network.**

### Key points

- **Host-attached:** directly connected (SATA, SAS, USB, NVMe, Fibre Channel).
- **NAS:** over the **LAN**, **file-level**, using **NFS** or **SMB/CIFS**. Looks like a shared folder.
- **SAN:** **dedicated private network**, **block-level**, using **Fibre Channel** or **iSCSI**. Looks like a local disk.
- **Cloud storage:** over the internet through APIs (S3, Google Drive).

## Preparing and managing a disk

### What happens

A new disk goes through several steps before it can store files:

1. **Low-level (physical) formatting.** The disk is divided into sectors. Each sector gets a **header**, a **data area** and a **trailer**. The trailer holds an **ECC (error-correcting code)**, computed from the data; when the sector is read back, the ECC shows whether the data was damaged, and can often fix small errors. This is done at the **factory**.
2. **Partitioning.** The disk is divided into one or more separate parts, called **partitions**. The list of partitions is kept in a **partition table**, either **MBR** or **GPT** (see [note 02](02-boot-process.md)).
3. **Logical formatting.** A **file system** is created on a partition: the OS writes its empty structures there, such as the map of free space and an empty root directory. On Linux this is `mkfs.ext4`; on Windows, `format`.

A partition can also be used **without** a file system, as a **raw disk**. Some databases do this to control exactly where their data goes, and swap space can use it too.

The **boot block** holds the small program that starts loading the OS when the computer is turned on. On BIOS systems this is in the **MBR**; on UEFI systems it's in the **EFI system partition**.

**Bad blocks.** Some sectors are defective from the start, and others fail later. The disk controller keeps some **spare sectors** for this. With **sector sparing** (also called **forwarding**), the controller quietly redirects every access to a bad sector to one of the spares. With **sector slipping**, the controller shifts all the sectors after the bad one down by one place, so that the spare at the end of the track gets used and the logical order stays continuous.

**Swap space** (note 13) can be either a **file** inside a normal file system, which is easy to create and resize but a little slower, or a separate **raw partition**, which is faster. Linux supports both (set up with `mkswap` and turned on with `swapon`). Windows uses a file called `pagefile.sys`.

### Key points

- **Low-level formatting:** creates sectors (header, data, trailer with **ECC**). Done at the factory.
- **Partitioning:** split the disk into partitions (MBR or GPT).
- **Logical formatting:** create the file system (`mkfs.ext4`, `format`).
- **Raw disk:** a partition without a file system (databases, swap).
- **Boot block:** the bootstrap loader (MBR on BIOS, EFI system partition on UEFI).
- **Bad blocks:** **sector sparing (forwarding)** redirects to a spare; **sector slipping** shifts sectors to use the spare.
- **Swap:** a file (easy, slower) or a raw partition (faster). Linux `mkswap`, `swapon`; Windows `pagefile.sys`.

## RAID (Redundant Array of Independent Disks)

### What happens

A single disk can fail, and when it does, its data is gone. A single disk also has a speed limit. **RAID** combines several disks so that the OS sees them as one disk, but with better **reliability**, better **performance**, or both. RAID uses three techniques.

**Striping.** Data is spread across several disks. With **block-level striping** on 4 disks, block 0 goes to disk 1, block 1 to disk 2, block 2 to disk 3, block 3 to disk 4, block 4 back to disk 1, and so on. Reading a large file then uses all 4 disks at the same time, so it's up to 4 times faster. (**Bit-level striping** does the same with individual bits of each byte; it's no longer used.) Striping alone gives speed, but no safety: if any one disk fails, every file loses some of its blocks.

**Mirroring.** Every block is written to **two** disks. If one disk fails, the other still has a complete copy. This gives safety, but uses twice the space.

**Parity.** Instead of a full copy, store one extra block calculated from the data blocks using **XOR**. For example, with data blocks A, B and C on three disks, a fourth disk stores P = A XOR B XOR C. If the disk holding B fails, B can be rebuilt by computing A XOR C XOR P. One extra disk protects the whole group against the failure of any one disk, which uses much less space than mirroring.

The different combinations are numbered as **RAID levels**:

- **RAID 0:** striping only, **no redundancy**. Needs at least 2 disks. All the space is usable, and it's the fastest, but if **any one** disk fails, all the data is lost.
- **RAID 1:** mirroring. Needs 2 disks. Only half the total space is usable. Survives one disk failure. Reads are fast because either copy can be read.
- **RAID 2:** bit-level striping with Hamming-code error correction. Obsolete.
- **RAID 3:** byte-level striping with one **dedicated** parity disk. Needs 3 disks. Good for large sequential transfers.
- **RAID 4:** block-level striping with one **dedicated** parity disk. Every write to any data disk also has to update the parity disk, so the parity disk becomes a **bottleneck** for writes.
- **RAID 5:** block-level striping with the parity blocks **spread over all the disks** (distributed parity), so there's no single parity disk to slow down writes. Needs at least **3** disks. One disk's worth of space is used for parity. Survives **one** disk failure. The most common balance of speed, space and safety.
- **RAID 6:** like RAID 5, but with **two** independent parity blocks for each stripe (called P and Q). Needs at least **4** disks. Two disks' worth of space go to parity. Survives **two** disk failures at once. Safer for large arrays, but writes are slower.
- **RAID 10 (1+0):** first make **mirrored pairs**, then **stripe** across the pairs. Needs at least **4** disks. Half the space is usable. Survives one failure in each pair. Fast and reliable, so it's popular for databases.
- **RAID 01 (0+1):** first make two **striped** sets, then **mirror** one set onto the other. Also 4 disks and half the space, but one disk failure breaks a whole striped set, so it's less robust than RAID 10.

**Working out usable space.** Take 4 disks of 2 TB each, 8 TB in total:
- **RAID 0:** everything is usable: 4 × 2 = **8 TB**.
- **RAID 1** (with 4 disks, set up as two mirrored pairs, which is RAID 10): half: **4 TB**.
- **RAID 5:** one disk's worth goes to parity: (4 − 1) × 2 = **6 TB**.
- **RAID 6:** two disks' worth go to parity: (4 − 2) × 2 = **4 TB**.

**Other points:**
- A **hot spare** is an extra disk that sits idle in the array. When a disk fails, the array automatically starts **rebuilding** the lost data onto the spare.
- RAID can be done in **hardware**, by a RAID controller card, or in **software**, by the OS (Linux `mdadm`, Windows Storage Spaces).
- **RAID is not a backup.** If you delete a file, or malware encrypts it, RAID faithfully does the same thing to every copy. And a fire destroys all the disks together.
- With mirroring, data is lost only if the **second** disk fails before the first one has been replaced. That's very unlikely, so the **mean time to data loss** is far higher than for one disk.

### Key points

| Level | Technique | Min disks | Usable space (n disks of size C) | Survives |
|---|---|---|---|---|
| **RAID 0** | Striping, **no redundancy** | 2 | n × C | **0** failures |
| **RAID 1** | **Mirroring** | 2 | half | 1 |
| RAID 2 | Bit-level striping + Hamming code | — | — | 1 (obsolete) |
| RAID 3 | Byte-level striping + **dedicated** parity | 3 | (n − 1) × C | 1 |
| RAID 4 | Block-level striping + **dedicated** parity (write bottleneck) | 3 | (n − 1) × C | 1 |
| **RAID 5** | Block-level striping + **distributed** parity | **3** | (n − 1) × C | **1** |
| **RAID 6** | Like RAID 5 with **two** parity blocks | **4** | (n − 2) × C | **2** |
| **RAID 10** | Mirror pairs, then stripe | **4** | n × C ÷ 2 | 1 per pair |
| RAID 01 | Stripe sets, then mirror | 4 | n × C ÷ 2 | 1 (less robust) |

- 4 disks of 2 TB: RAID 0 = 8 TB, RAID 10 = 4 TB, RAID 5 = 6 TB, RAID 6 = 4 TB.
- **Hot spare:** idle disk that replaces a failed one automatically.
- Hardware RAID (controller) or software RAID (`mdadm`, Storage Spaces).
- **RAID is not a backup.**

## Revision sheet

| Topic | Remember |
|---|---|
| Access time | Seek + rotational latency + transfer. Average latency = half a rotation (7,200 RPM → 4.17 ms) |
| Capacity | Surfaces × tracks × sectors × bytes per sector |
| FCFS | Arrival order; 50 / 30, 85, 10, 60 → **200** |
| SSTF | Nearest first → **110**; can **starve** |
| SCAN | Elevator, to the disk end → **138** |
| C-SCAN | One direction, jump back to 0 → **178** (state whether the jump is counted); uniform wait |
| LOOK / C-LOOK | Turn at the last request → **110** / **130** |
| N-step SCAN, F-SCAN | Split the queue; prevent arm stickiness |
| SSD | NAND flash, no seek or rotation, no disk scheduling needed; FTL, wear leveling, GC, TRIM |
| NAS vs SAN | NAS: LAN, file-level (NFS, SMB). SAN: dedicated network, block-level (Fibre Channel, iSCSI) |
| Formatting | Low-level (sectors, ECC) → partition (MBR/GPT) → logical (file system) |
| Bad blocks | Sector sparing (forwarding), sector slipping |
| RAID | 0 striping (no safety), 1 mirroring, 5 distributed parity (n − 1), 6 double parity (n − 2), 10 mirror + stripe (n ÷ 2) |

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
