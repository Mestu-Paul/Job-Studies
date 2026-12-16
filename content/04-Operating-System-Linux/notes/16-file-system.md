# 16. File System

**File allocation:** how are a file's blocks placed on the disk?

| Method | As cinema seats | Good | Bad |
|---|---|---|---|
| Contiguous | Everyone sits side by side | Fast, direct access | External fragmentation, hard to grow a file |
| Linked | Each person knows where the next one sits | No external fragmentation | Slow direct access; one broken link loses the rest |
| Indexed | One list holds everyone's seat number | Direct access, no fragmentation | Extra space for the index block |

**FAT** = a table version of linked allocation. **UNIX/ext4 inode** = indexed.

**What an inode holds:** size, owner, permissions, timestamps, addresses of the data blocks. **It does not hold the file name**; the name is stored in the directory. That is why one file can have two names (hard links).

| | Hard link | Soft (symbolic) link |
|---|---|---|
| What it is | Another name for the same inode | A small file that stores a path |
| If the original is deleted | Data remains | The link breaks |
| Across file systems | No | Yes |

| File system | Where it is used |
|---|---|
| FAT32 | Pen drives; max file size 4 GB |
| NTFS | Windows; permissions, journaling |
| ext4 | Linux; journaling |

**Journaling** = before making a change, write "I am about to do this" in a diary (the journal). If the power fails in the middle, the system checks the journal and repairs itself.

## In depth

### File concept

A **file** is a named collection of related information stored on secondary storage; to the user, it's the smallest unit of storage.

**File attributes:** name, **identifier** (unique number, e.g. inode number), type, location (on the device), size, protection (who can read/write/execute), timestamps (created, last modified, last accessed), owner. Stored in the directory entry or the **FCB (file control block)**, which is the inode in UNIX.

**File operations:** create, open, read, write, reposition within a file (**seek**), delete, truncate (erase contents but keep attributes), append, rename, close.

**Open-file table:** `open()` searches the directory once and copies the file's entry into an in-memory table, so later operations don't search again. The OS keeps:
- a **system-wide** open-file table (location on disk, size, **open count** of how many processes have it open), and
- a **per-process** table (current **file pointer** position, access rights).
- `open()` returns an index into this table: a **file descriptor** (UNIX) or **file handle** (Windows).

**File locking:** **shared lock** (several readers at once) vs **exclusive lock** (one writer). **Mandatory** locking (Windows: the OS enforces it) vs **advisory** locking (UNIX: programs must check locks voluntarily).

**File types:** shown by extension (Windows: `.exe`, `.docx`) or by a **magic number** at the start of the file (UNIX: `#!` for scripts, `\x7fELF` for executables). The `file` command identifies files by magic number.

### Access methods

| Method | How | Example |
|---|---|---|
| **Sequential access** | Records processed in order, one after another; read moves the pointer forward; can rewind | Editors, compilers, tape |
| **Direct (relative) access** | Fixed-length logical records read or written in **any order** by block number (`read n`) | Databases, airline reservations |
| **Indexed (index-sequential) access** | An **index** holds pointers to blocks; search the index first, then go directly to the record. Large files use multilevel indexes | IBM ISAM, databases |

### Directory structure

A directory maps file names to their directory entries (FCBs). Operations: search, create, delete, list, rename, traverse the file system.

| Structure | Idea | Problems |
|---|---|---|
| **Single-level** | One directory for all files of all users | **Name collisions** (unique names needed), hard to organize |
| **Two-level** | Separate **user file directory (UFD)** for each user under a **master file directory (MFD)** | Solves name collisions between users; users can't easily share or group files |
| **Tree-structured** | Arbitrary depth of subdirectories; **absolute path** (from root, `/home/rahim/a.txt`) and **relative path** (from the current directory, `docs/a.txt`) | No sharing of a file between two directories |
| **Acyclic-graph** | Subdirectories and files can be **shared** (links), but **no cycles** | A file has several names (aliasing); deleting needs care (**dangling pointers**; keep a reference count) |
| **General graph** | Links may create **cycles** | Searches may loop forever; deletion needs **garbage collection**. Avoided by allowing links only to files, not directories |

Linux/Windows use a tree with links (acyclic graph). Hard links to directories aren't allowed, to prevent cycles.

### Mounting and sharing

- **Mounting:** attaching a file system (on a partition, USB or network share) to a directory of the existing tree, the **mount point**. Linux: `mount /dev/sdb1 /mnt/usb`; permanent mounts in `/etc/fstab`. Windows assigns a drive letter (`D:`).
- **Remote file systems:** **NFS** (Network File System, UNIX), **SMB/CIFS** (Windows); a **client–server** model.
- **Consistency semantics** (when other users see a write): **UNIX semantics** = writes are visible immediately to other users with the file open; **session semantics** (AFS) = visible only to sessions opened after the file is closed; **immutable shared files** = a shared file can't be changed.

### Protection

- **Types of access:** read, write, execute, append, delete, list.
- **Access-control list (ACL):** for each file, a list of users and their allowed operations. Flexible but long.
- **Owner / group / others** with rwx bits: a condensed form of ACL used by UNIX ([note 18](18-linux-permission-files.md)). Linux supports full ACLs too (`getfacl`, `setfacl`); Windows NTFS uses ACLs.
- **Password per file:** older method; too many passwords to remember.

### File-system implementation

**Layered file system** (top to bottom): application programs → **logical file system** (metadata, directories, FCBs, protection) → **file-organization module** (logical block → physical block, free-space management) → **basic file system** (generic block read/write commands, buffers and caches) → **I/O control** (device drivers, interrupt handlers) → devices.

**On-disk structures**
- **Boot control block:** information needed to boot the OS from that volume (**boot block** in UFS, **partition boot sector** in NTFS).
- **Volume control block:** number of blocks, block size, free-block count and pointers, free-FCB count. Called the **superblock** in UNIX/ext, part of the **master file table (MFT)** in NTFS.
- **Directory structure** to organize files.
- **Per-file FCB:** the **inode** in UNIX; in NTFS, a row of the **MFT**.

**In-memory structures:** mount table, directory cache, system-wide and per-process open-file tables, buffers.

**VFS (virtual file system):** an object-oriented layer that gives **one common interface** (`open`, `read`, `write`) for all file system types (ext4, NFS, FAT…). Programs don't need to know which file system is underneath. Linux VFS objects: **inode, file, superblock, dentry**.

**Directory implementation:**
- **Linear list** of file names with pointers to data blocks: simple, but searching is slow (linear search).
- **Hash table:** name hashed to find the entry quickly; needs collision handling and a fixed size (or rehashing).

### Allocation methods in more detail

**Contiguous:** the directory entry stores **start block and length**. Supports sequential and direct access (block i of a file starting at b is b + i). Problems: external fragmentation, and the file size must be known in advance. Modified by **extents**: a file is a set of contiguous chunks (ext4, NTFS, XFS).

**Linked:** the directory stores the **first and last block**; each block has a pointer to the next. With 512-byte blocks and 4-byte pointers, only 508 bytes per block hold data. Only **sequential access** is efficient; reaching block i needs i disk reads. A damaged pointer loses the rest of the file. **Clusters** (groups of blocks) reduce pointer overhead.

**FAT (file allocation table):** a variation of linked allocation that keeps all the "next" pointers in a **table at the start of the volume** (one entry per block; 0 = free, special value = end of file). The FAT can be cached in memory, which makes random access much faster than plain linked allocation.

**Indexed:** each file has an **index block**, an array of disk-block addresses; entry i points to block i. Direct access without external fragmentation, but the index block wastes space for small files. For large files: **linked scheme** (index blocks chained), **multilevel index**, or the **combined scheme** of UNIX inodes.

### UNIX inode: combined scheme

An ext2/ext3 inode has **15 block pointers**:
- **12 direct** pointers → point straight to data blocks.
- **1 single indirect** → points to a block full of pointers to data blocks.
- **1 double indirect** → points to a block of pointers to single-indirect blocks.
- **1 triple indirect** → one more level.

**Maximum file size** with 4 KB blocks and 4-byte pointers (each block holds 4096 / 4 = **1024 pointers**):

| Part | Blocks | Size |
|---|---|---|
| 12 direct | 12 | 48 KB |
| Single indirect | 1024 | 4 MB |
| Double indirect | 1024² | 4 GB |
| Triple indirect | 1024³ | 4 TB |
| **Total** | 12 + 1024 + 1024² + 1024³ | **≈ 4 TB** |

Small files use only the direct pointers, so they're fast to access. (ext4 replaced this scheme with extents.)

**General formula:** pointers per block = block size / pointer size; max file size = (direct + p + p² + p³) × block size.

### Free-space management

The **free-space list** tracks which blocks are free.

| Method | How | Pro / Con |
|---|---|---|
| **Bit vector (bitmap)** | One bit per block: **1 = free, 0 = allocated** (Silberschatz convention; some books use the opposite) | Easy to find the first free block or n consecutive free blocks; the bitmap itself takes space (1 TB disk with 4 KB blocks → 2²⁸ bits = 32 MB) |
| **Linked list** | Free blocks linked together; the first one's address kept in a special place | No wasted space, but traversing the list is slow (rarely needed, though) |
| **Grouping** | The first free block stores the addresses of n free blocks; the last of those stores the next n | Many free blocks found quickly |
| **Counting** | Store (address of first free block, number of contiguous free blocks after it) | Short list when free space comes in runs |
| **Space maps** (ZFS) | Per-region logs of allocation and freeing | Scales to huge volumes |

Bit vector example: blocks 2, 3, 4, 5, 8, 9 free → **001111001100…** First free block number = (bits per word × number of all-zero words) + offset of the first 1 bit.

### Consistency and recovery

- **Consistency checker:** compares directory data with the blocks on disk and fixes inconsistencies after a crash: `fsck` (Linux), `chkdsk` (Windows). Slow on large disks.
- **Log-structured / journaling file systems:** metadata changes are written to a **log (journal)** as **transactions** first, then applied. After a crash, only the log is replayed (completed transactions) or discarded (incomplete ones). Fast recovery: ext3/ext4, NTFS, XFS, JFS.
- **Copy-on-write file systems:** never overwrite blocks in place; write new blocks and update pointers, so the file system is always consistent and **snapshots** are cheap: ZFS, Btrfs, APFS.
- **Backup:** full, incremental (changes since the last backup of any kind), differential (changes since the last full backup).

### File systems to know

| File system | OS / use | Key facts |
|---|---|---|
| FAT12 / FAT16 | Floppies, old DOS | FAT16: volumes up to 2 GB (4 GB with 64 KB clusters) |
| **FAT32** | USB drives, memory cards | **Max file size 4 GB** (minus 1 byte); volume up to 2 TB in practice (Windows formats only up to 32 GB); no permissions or journaling |
| **exFAT** | Flash drives, SD cards (SDXC) | No 4 GB file limit; light; Windows, macOS and Linux support |
| **NTFS** | Windows | Journaling, ACL permissions, encryption (EFS), compression, quotas, **MFT** (master file table), large files and volumes |
| ReFS | Windows Server | Resilient FS: checksums, self-healing |
| ext2 / ext3 / **ext4** | Linux | ext2: no journal. ext3: adds journaling. ext4: **extents**, files up to 16 TB, volumes up to 1 EB (4 KB blocks), default on many distros |
| XFS | Linux (RHEL default) | High performance, large files, journaling |
| Btrfs | Linux | Copy-on-write, snapshots, checksums |
| ZFS | Solaris, FreeBSD, Linux | Copy-on-write, built-in RAID (RAID-Z), checksums |
| HFS+ / **APFS** | macOS / macOS, iOS | APFS (2017): copy-on-write, snapshots, encryption, optimized for SSDs |
| ISO 9660 / UDF | CD / DVD and Blu-ray | Optical media |
| tmpfs, procfs, sysfs | Linux | **Virtual** file systems in memory (`/tmp` sometimes, `/proc`, `/sys`) |
| swap | Linux | Not a file system for files; used for paging |

## Self-check (without looking)

- [ ] Give one weakness of each of the 3 allocation methods.
- [ ] What does an inode not hold?
- [ ] What is the difference between a hard link and a soft link?
- [ ] Name 6 file attributes and 6 file operations.
- [ ] Sequential vs direct vs indexed access: one example each.
- [ ] Which directory structure solves name collisions between users? Which allows sharing without cycles?
- [ ] What is a mount point?
- [ ] What does the superblock (volume control block) hold?
- [ ] What is the VFS, and why is it useful?
- [ ] 4 KB blocks, 4-byte pointers, 12 direct + single + double + triple indirect: max file size? (≈ 4 TB)
- [ ] Four free-space management methods.
- [ ] Why can't FAT32 store a 5 GB file? Which file system would you use on a USB drive instead?
- [ ] Journaling vs copy-on-write file systems.

## Practice

- [ ] Written: [written-01](../written-01.md) Q16
- [ ] MCQ: [set 5](../mcq-05.md) question 36–38

---

[← Disk Scheduling](15-disk-scheduling.md) · [Index](../README.md) · [I/O, Interrupt, System Call →](17-io-interrupt-system-call.md)
