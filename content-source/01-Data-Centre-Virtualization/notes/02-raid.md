# 2. RAID

## Why RAID exists

### What happens

A server with one disk has two problems. If the disk fails, the data is gone, and every read and write must wait for that one disk. **RAID** (Redundant Array of Independent Disks) makes several disks act as one logical disk, to improve speed, survive disk failure, or both.

RAID uses three techniques. **Striping** splits data into blocks and spreads them over several disks, so the disks work in parallel. **Mirroring** writes the same data to two disks. **Parity** stores a calculated value from which a lost block can be worked out again.

### Key points

- Striping gives speed but no protection. Mirroring gives protection at the cost of half the space. Parity gives protection for less space, with slower writes.
- **RAID is not a backup.** If a user deletes a file or ransomware encrypts it, the change is applied to every disk at once.

## How parity recovers data

### What happens

Parity is the **XOR** of the data blocks in a stripe. XOR gives 1 when the number of 1s is odd.

Take three data blocks: A = 1011, B = 0110, C = 1100.

1. A XOR B = 1101.
2. 1101 XOR C = 0001. This is the parity block, P.

Now the disk holding B fails. XOR everything that is left: A XOR C = 0111, and 0111 XOR P = 0110. That is exactly B. The controller does this for every stripe to rebuild the failed disk onto a new one.

With one parity block there is one equation, so only one missing block can be found. That is why RAID 5 survives one failure. RAID 6 stores a second, independent parity value, so it can solve for two missing blocks.

### Key points

- One parity block per stripe tolerates one failed disk; two tolerate two.
- During a rebuild, all remaining disks are read in full. This is slow on large disks, and a second failure in that time destroys a RAID 5 array.

## The levels

### What happens

**RAID 0** stripes data with no redundancy. Losing any disk loses the array, so more disks make failure more likely.

**RAID 1** mirrors. Reads can be served by either disk, while each write goes to both.

**RAID 5** stripes data and spreads the parity blocks across all disks. If parity sat on one dedicated disk (as in RAID 4), every write would have to update that disk and it would become a bottleneck.

A small write in RAID 5 needs four disk operations: read the old data, read the old parity, write the new data, write the new parity. This is the **write penalty** of 4.

**RAID 6** works like RAID 5 with a second parity block, so its write penalty is 6.

**RAID 10** first mirrors disks in pairs and then stripes across the pairs. There is no parity to calculate, so writes are fast. It survives several failures as long as no pair loses both of its disks.

### Key points

For *n* disks of size *S*:

| Level | Technique | Min. disks | Usable capacity | Failures survived | Write penalty |
|---|---|---|---|---|---|
| 0 | Striping | 2 | n × S | 0 | 1 |
| 1 | Mirroring | 2 | S (two disks) | 1 | 2 |
| 5 | Striping + distributed parity | 3 | (n − 1) × S | 1 | 4 |
| 6 | Striping + double parity | 4 | (n − 2) × S | 2 | 6 |
| 10 | Mirrored pairs, then striped | 4 | (n ÷ 2) × S | 1 guaranteed, up to one per pair | 2 |

- If the disks differ in size, the smallest one sets *S*.
- A **hot spare** is an idle disk that the controller starts rebuilding onto automatically. It adds nothing to usable capacity.

## Worked example

Eight 4 TB disks are available.

- RAID 0: 8 × 4 = 32 TB
- RAID 5: 7 × 4 = 28 TB
- RAID 6: 6 × 4 = 24 TB
- RAID 10: 4 × 4 = 16 TB
- RAID 5 with one hot spare: 7 disks are in the array, so 6 × 4 = 24 TB

## Choosing a level

- Transaction database with many small writes: **RAID 10**.
- File server or archive with mostly reads: **RAID 5**, or **RAID 6** when the disks are large.
- Operating system disk of a server: **RAID 1**.
- Temporary data that can be created again: **RAID 0**.
