# 16. File System

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## What a file is

### What happens

A disk is just a long numbered list of blocks (note 15). It doesn't know about "documents" or "photos". The **file system** is the part of the OS that builds files and folders on top of those blocks, so that you can say "open `report.docx`" instead of "read blocks 18,204 to 18,219".

A **file** is a named collection of related information stored on secondary storage (a disk or SSD). From the user's point of view, it's the smallest thing you can store: you can't write anything to disk without putting it in a file.

Besides its contents, every file has information **about** it, called its **attributes**:
- **Name:** the human-readable name, such as `report.docx`.
- **Identifier:** a unique number the file system uses internally, such as the inode number on Linux.
- **Type:** what kind of file it is.
- **Location:** where its blocks are on the device.
- **Size:** how big it is.
- **Protection:** who may read, write or execute it.
- **Timestamps:** when it was created, last modified and last accessed.
- **Owner:** which user it belongs to.

These attributes are kept in a structure called the **FCB (file control block)**. On UNIX and Linux, the FCB is called the **inode**.

### What you can do with a file

The OS provides these **file operations** as system calls: **create**, **open**, **read**, **write**, **reposition** within the file (also called **seek**: move to a different position without reading), **delete**, **truncate** (erase the contents but keep the file and its attributes), **append** (add to the end), **rename** and **close**.

### What happens when you open a file

Finding a file by name means searching through directories on disk, which is slow. Doing that on every single read would waste a lot of time. So a program first calls `open()`. The OS searches the directories **once**, finds the file's FCB, and copies it into a table in memory, the **open-file table**. After that, every read and write uses this table directly, with no more directory searching.

There are actually two levels of table:
- One **system-wide open-file table**, shared by all processes. It has one entry per open file, holding things that are the same for everyone: where the file is on disk, its size, and an **open count**, the number of processes that currently have it open. When the count drops to 0, the entry is removed.
- One **per-process open-file table** for each process. It holds things that are different for each process: the current **file pointer** (the position where the next read or write will happen) and the access rights this process opened the file with (read-only, read-write). Two processes reading the same file can be at different positions.

`open()` returns a small number that identifies the entry in the process's table. On UNIX this is called a **file descriptor**; on Windows, a **file handle**. The program passes it to every `read()` and `write()` afterwards.

### File locking

If two processes use the same file at once, they can get in each other's way. **File locks** prevent that:
- A **shared lock** can be held by several processes at once. It's used for **reading**: many readers can read together safely.
- An **exclusive lock** can be held by only one process. It's used for **writing**: no one else may read or write while it's held.

There are two ways an OS can treat locks:
- **Mandatory locking** (Windows): the OS **enforces** the lock. If one process has an exclusive lock, the OS refuses other processes' access.
- **Advisory locking** (UNIX): the OS only records the lock. Programs are expected to **check** for locks themselves, but a program that ignores them can still access the file.

### How the OS tells file types apart

- **Windows** uses the **extension**, the part of the name after the dot: `.exe` is a program, `.docx` is a Word document.
- **UNIX/Linux** mostly looks at the first few bytes **inside** the file, called a **magic number**. For example, a file starting with `#!` is a script, and a file starting with the bytes `\x7fELF` is an executable program. The `file` command uses magic numbers to tell you what a file is.

### Key points

- **File** = named collection of related information on secondary storage; the smallest unit of storage for the user.
- **Attributes:** name, identifier, type, location, size, protection, timestamps, owner. Kept in the **FCB** (the **inode** in UNIX).
- **Operations:** create, open, read, write, seek, delete, truncate, append, rename, close.
- `open()` searches the directory once and caches the entry in the **open-file table**.
- **System-wide table:** location, size, **open count**. **Per-process table:** **file pointer**, access rights.
- `open()` returns a **file descriptor** (UNIX) or **file handle** (Windows).
- **Shared lock** = many readers. **Exclusive lock** = one writer. **Mandatory** (Windows, enforced) vs **advisory** (UNIX, voluntary).
- File type: **extension** (Windows) or **magic number** (UNIX; `#!`, `\x7fELF`; the `file` command).

## Access methods

### What happens

Once a file is open, how does a program move through it? There are three ways.

**Sequential access.** The program reads records one after another, from the start to the end. Each read returns the next piece and moves the file pointer forward by that much. The program can also go back to the start (**rewind**). This is the most common way: text editors and compilers read files this way. It's also the only way a tape works.

**Direct (relative) access.** The file is seen as a list of fixed-length records, numbered 0, 1, 2 and so on. The program can read or write **any record directly** by its number, in any order: "read record 5,000", then "read record 12". This is what databases need: an airline reservation system that wants seat 23B on flight 417 shouldn't have to read every earlier booking first.

**Indexed (index-sequential) access.** A separate **index** is kept, like the index at the back of a book. It holds keys with pointers to the blocks where the matching records are. To find a record, the program searches the small index first, then goes directly to the right block. For very large files, the index itself gets too big, so an index of the index is kept (a **multilevel index**). IBM's **ISAM** and many databases work this way.

### Key points

| Method | How | Example |
|---|---|---|
| **Sequential** | In order, one after another; read moves the pointer forward; can rewind | Editors, compilers, tape |
| **Direct (relative)** | Fixed-length records read or written in **any order** by number | Databases, airline reservations |
| **Indexed** | Search an **index** first, then jump to the record; multilevel index for big files | IBM ISAM, databases |

## Directory structure

### What happens

A disk can hold millions of files. A **directory** (folder) is a table that maps file names to their FCBs, so files can be found by name. The operations on directories are: search for a file, create a file, delete a file, list the directory, rename a file, and go through the whole file system (traverse). The question is how to organize directories. The structures below are each a fix for a problem with the one before.

**Single-level directory.** There's just **one** directory for the whole system, and every file of every user is in it. It's simple, but two users can't both have a file called `notes.txt`, because every name must be unique. This is a **name collision**. And with thousands of files in one list, it's impossible to keep things organized.

**Two-level directory.** Each user gets their own directory, the **user file directory (UFD)**. A **master file directory (MFD)** lists the users and points to each one's UFD. Now Rahim and Karim can each have a `notes.txt`, because they're in different UFDs, which solves name collisions between users. But each user still has one flat list of files with no subfolders, and sharing a file between users is awkward.

**Tree-structured directory.** Directories can contain other directories, to any depth. This is the familiar folder tree. A file can be named in two ways:
- An **absolute path** starts from the root of the tree: `/home/rahim/docs/a.txt`.
- A **relative path** starts from the **current directory**. If you're in `/home/rahim`, the same file is `docs/a.txt`.

But in a pure tree, each file is in exactly one directory, so two users can't both have the same file in their own folders.

**Acyclic-graph directory.** This allows **sharing**: the same file or subdirectory can appear in more than one directory, using **links**. "Acyclic" means **no cycles** are allowed: you can never follow directories and come back to where you started. Two new problems appear. First, one file now has several names (**aliasing**). Second, deleting is tricky: if Rahim deletes the shared file while Karim still has a link to it, Karim's link points to nothing, a **dangling pointer**. The fix is to keep a **reference count** in the file: the number of links to it. Deleting a link lowers the count, and the file's data is only really removed when the count reaches 0.

**General-graph directory.** Here links may create **cycles**: directory A contains B, and B contains a link back to A. Then a program that searches through all directories can go round in circles forever. And a group of directories that only link to each other can keep non-zero reference counts even after nothing else can reach them, so they're never deleted. Finding and removing them needs **garbage collection**, which is slow.

The usual way to avoid cycles is to allow links only to **files**, never to directories. Linux and Windows use a tree with links (an acyclic graph), and don't allow hard links to directories, exactly to prevent cycles.

### Key points

| Structure | Idea | Problem |
|---|---|---|
| **Single-level** | One directory for everyone | **Name collisions**, no organization |
| **Two-level** | One **UFD** per user under a **MFD** | Fixes collisions between users; hard to share or group files |
| **Tree** | Subdirectories to any depth; **absolute** and **relative** paths | No sharing between directories |
| **Acyclic graph** | Sharing through links, **no cycles** | Aliasing; **dangling pointers** on delete (fix: reference count) |
| **General graph** | Links may form **cycles** | Infinite loops in searches; needs **garbage collection** |

- Linux and Windows: tree with links (acyclic graph); no hard links to directories.

## Mounting and sharing

### What happens

You plug a USB drive into a Linux computer. It has its own file system with its own root directory. To use it, the OS has to attach that file system somewhere in the existing directory tree. This is **mounting**, and the directory where it's attached is the **mount point**. For example, `mount /dev/sdb1 /mnt/usb` attaches the USB drive's file system at `/mnt/usb`, and from then on the drive's files appear inside that directory. File systems that should be mounted automatically at every boot are listed in `/etc/fstab`. Windows does the same job differently: it gives each file system a **drive letter**, such as `D:`.

A file system can also be on another computer. With a **remote file system**, one machine (the **server**) shares a directory, and other machines (the **clients**) mount it over the network. **NFS (Network File System)** is the UNIX/Linux way; **SMB/CIFS** is the Windows way.

When several users have the same shared file open, a question arises: if one of them writes to it, **when do the others see the change**? The rules for this are called **consistency semantics**:
- **UNIX semantics:** a write is visible **immediately** to every other user who has the file open.
- **Session semantics** (used by the AFS file system): changes are visible only to users who **open the file after** the writer has closed it. Users who already had it open keep seeing the old version.
- **Immutable shared files:** once a file is shared, it **can't be changed** at all, so the question never arises.

### Key points

- **Mounting:** attach a file system to a directory, the **mount point**. Linux `mount /dev/sdb1 /mnt/usb`, permanent in `/etc/fstab`. Windows uses drive letters.
- **Remote file systems:** client–server; **NFS** (UNIX), **SMB/CIFS** (Windows).
- **Consistency semantics:** **UNIX** = visible immediately; **session** (AFS) = visible after close, to later opens; **immutable** = shared files can't change.

## Protection

### What happens

The OS must control who can do what with each file. The kinds of access it controls are: **read**, **write**, **execute**, **append**, **delete** and **list** (see the names in a directory).

The most general way is an **access-control list (ACL)** for each file: a list of users, each with the operations they're allowed. For example: "Rahim: read, write. Karim: read. Everyone else: nothing." It's very flexible, but the lists can get long, and they must be checked on every access.

UNIX uses a short, fixed form of an ACL. Instead of listing every user, it sorts users into three groups: the file's **owner**, the file's **group**, and **others** (everyone else). For each of the three, it stores three bits: **r** (read), **w** (write) and **x** (execute). That's just 9 bits per file. This is covered in detail in [note 18](18-linux-permission-files.md). Linux also supports full ACLs when the 9 bits aren't enough (`getfacl` to see them, `setfacl` to change them), and Windows NTFS uses full ACLs.

An older method was to give each file its own **password**. It's rarely used now, because users can't remember a password for every file.

### Key points

- Types of access: read, write, execute, append, delete, list.
- **ACL:** a list of users and their allowed operations for each file. Flexible but long.
- **Owner / group / others** with **rwx** bits: a condensed ACL used by UNIX. Linux full ACLs: `getfacl`, `setfacl`. Windows NTFS uses ACLs.
- **Password per file:** old method; too many passwords.

## How a file system is built

### What happens

A file system is built in **layers**, each using the one below it. Follow a program reading a file from top to bottom:

1. The **application program** calls `read()` on a file.
2. The **logical file system** handles everything about the file as a named object: it looks up the directory, finds the file's FCB, and checks that the process is allowed to read.
3. The **file-organization module** knows how the file's blocks are laid out. It turns "block 3 of this file" into an actual disk block number, such as block 18,207. It also manages free space.
4. The **basic file system** sends generic "read block 18,207" commands, and keeps buffers and caches of recently used blocks.
5. **I/O control**, made of the **device drivers** and **interrupt handlers**, turns that into the specific commands the disk hardware understands.
6. The **device** (the disk) does the actual reading.

### What's stored on the disk

Each volume (formatted partition) holds:
- A **boot control block**, which has what's needed to boot an OS from this volume, if there is one. UFS calls it the **boot block**; NTFS calls it the **partition boot sector**.
- A **volume control block**, which describes the whole volume: total number of blocks, block size, number of free blocks and where they are, and number of free FCBs. On UNIX/ext file systems this is the **superblock**. In NTFS it's part of the **master file table (MFT)**.
- The **directory structure**, which organizes the files.
- One **FCB per file**. On UNIX it's the **inode**. In NTFS, each file is a row of the **MFT**.

### What's kept in memory

While the system runs, the OS keeps these in RAM for speed: the **mount table** (which file systems are mounted where), a cache of recently used directory entries, the system-wide and per-process open-file tables, and buffers holding disk blocks.

### VFS (Virtual File System)

A Linux machine might have an ext4 disk, a FAT32 USB stick and an NFS network share mounted all at once. Each works differently inside. But a program just calls `open()`, `read()` and `write()` the same way for all of them. This works because of the **VFS**: a layer that gives **one common interface** for every file system type. The program talks to the VFS, and the VFS calls the right code for the file system underneath. Linux's VFS is built around four kinds of objects: **inode** (one file), **file** (one open file), **superblock** (one mounted file system) and **dentry** (one directory entry, a name in a path).

### How a directory is stored

- As a **linear list** of file names, each with a pointer to the file's FCB or data. Simple, but finding a name means checking the entries one by one, which is slow in large directories.
- As a **hash table**: the file name is hashed to find its position directly, which is much faster. But two names can hash to the same position (a collision), which must be handled, and the table has a fixed size, so it may have to be rebuilt as the directory grows.

### Key points

- Layers, top to bottom: application → **logical file system** (directories, FCBs, protection) → **file-organization module** (logical to physical blocks, free space) → **basic file system** (generic block I/O, buffers) → **I/O control** (drivers, interrupt handlers) → device.
- On disk: **boot control block**, **volume control block** (**superblock** in UNIX, part of the **MFT** in NTFS), directory structure, one **FCB per file** (inode, or a row of the MFT).
- In memory: mount table, directory cache, open-file tables, buffers.
- **VFS:** one common interface for all file system types. Linux VFS objects: **inode, file, superblock, dentry**.
- Directory as a **linear list** (simple, slow search) or a **hash table** (fast, needs collision handling).

## How file blocks are placed on the disk

### What happens

A file of 5 blocks has to be stored somewhere on the disk. The file system must decide **which disk blocks** to use, and remember them so it can find the file again. There are three main methods.

### Contiguous allocation

The file gets **consecutive** blocks: for example, blocks 14, 15, 16, 17 and 18. The directory only needs to store two numbers: the **start block** (14) and the **length** (5).

This makes access very fast. To read the file in order, the disk head moves along one track with almost no seeking. To jump straight to block i of the file, just compute start + i: block 3 of this file is disk block 14 + 3 = 17. So both sequential and direct access are easy.

The problems are the same ones we saw with contiguous memory in note 11. Files are created and deleted, and the free space breaks into gaps of different sizes, so a new file may not find a big enough run of free blocks even when there's enough free space in total (**external fragmentation**). And files grow: if the file needs a 6th block but block 19 already belongs to another file, it can't grow in place. That's why the file size would need to be known in advance.

A modern variation is **extents**. A file is stored as a few contiguous chunks instead of one. Each chunk (an extent) is described by its start and length. If the file needs to grow and the next block is taken, it just gets a new extent somewhere else. ext4, NTFS and XFS use extents.

### Linked allocation

The file's blocks can be **anywhere** on the disk. Each block stores, at its end, a **pointer** to the next block of the file. The directory stores the **first** and **last** block. For example, the file might start at block 9, which points to block 16, which points to block 1, which points to block 10, which points to block 25, which has a special "end of file" marker.

Any free block can be used, so there's **no external fragmentation**, and a file can grow easily by linking in one more block.

But there are costs:
- Each block loses some space to the pointer. With 512-byte blocks and 4-byte pointers, only 508 bytes per block hold data.
- **Only sequential access is efficient.** To reach the 100th block of the file, the OS has to read blocks 1 to 99 first, one at a time, just to follow the pointers. That's 99 extra disk reads.
- If one pointer gets damaged, the OS can't find any of the blocks after it, and the rest of the file is lost.

Grouping several blocks into a **cluster** and linking clusters instead of single blocks reduces the space lost to pointers.

### FAT (File Allocation Table)

FAT is linked allocation with one important change: instead of storing the "next block" pointer inside each data block, all the pointers are collected into **one table at the start of the disk**, the **File Allocation Table**. The table has one entry for each block on the disk. Entry 9 holds 16 (the block after 9 is 16), entry 16 holds 1, and so on. The last block of a file has a special end-of-file value, and a free block has the value 0.

The directory entry gives the file's first block. To follow the file, the OS follows the chain in the table. The table is small enough to be **kept in memory**, so following the chain doesn't need disk reads. That makes direct access much faster than plain linked allocation: to find the 100th block, the OS follows 99 entries in RAM, not 99 disk blocks.

### Indexed allocation

Each file has its own **index block**: one disk block that holds a list of the addresses of all the file's data blocks. Entry 0 of the index block is the address of the file's first data block, entry 1 the second, and so on. The directory stores the address of the index block.

To read block i of the file, the OS reads the index block, looks at entry i and goes straight to that disk block. So direct access is fast, and since data blocks can be anywhere, there's no external fragmentation.

The cost is the index block itself. Even a tiny 1-block file needs a whole index block, which is mostly empty. And a very large file needs more addresses than one index block can hold. There are three ways to handle large files:
- **Linked scheme:** chain several index blocks together; the last entry of one index block points to the next.
- **Multilevel index:** a first-level index block points to second-level index blocks, which point to the data blocks.
- **Combined scheme:** what UNIX inodes use, described next.

### The UNIX inode: combined scheme

An ext2/ext3 inode holds **15 block pointers**, and they're used in different ways:
- The first **12** are **direct** pointers: each one points straight to a data block.
- The 13th is a **single indirect** pointer: it points to a block that holds nothing but pointers to data blocks.
- The 14th is a **double indirect** pointer: it points to a block of pointers, each pointing to a single-indirect block.
- The 15th is a **triple indirect** pointer: one more level.

The idea is that small files, which are the vast majority, use only the direct pointers and can be read without any extra index blocks. Only big files need the indirect levels.

**Working out the maximum file size.** Say blocks are 4 KB and each pointer is 4 bytes. Then one block can hold 4,096 ÷ 4 = **1,024 pointers**.
- The 12 direct pointers reach 12 blocks: 12 × 4 KB = **48 KB**.
- The single indirect block holds 1,024 pointers to data blocks: 1,024 × 4 KB = **4 MB**.
- The double indirect block points to 1,024 single-indirect blocks, each pointing to 1,024 data blocks: 1,024 × 1,024 = 1,024² blocks, which is **4 GB**.
- The triple indirect adds one more level: 1,024³ blocks, which is **4 TB**.
- Total: 12 + 1,024 + 1,024² + 1,024³ blocks, about **4 TB**.

In general: pointers per block (p) = block size ÷ pointer size, and the maximum file size = (number of direct pointers + p + p² + p³) × block size.

(ext4 replaced this scheme with extents.)

### Key points

| Method | Directory stores | Good | Bad |
|---|---|---|---|
| **Contiguous** | Start block + length | Fast; sequential and direct access (block i = start + i) | **External fragmentation**; hard to grow; size needed in advance |
| **Linked** | First and last block; each block points to the next | No external fragmentation; easy to grow | **Only sequential** access is efficient; pointer space; a broken pointer loses the rest |
| **FAT** | First block; the "next" pointers are in one table | Table cached in RAM, so direct access is much faster | Table must be kept safe |
| **Indexed** | Index block address | Direct access, no external fragmentation | Index block wasted on small files |

- **Extents** (ext4, NTFS, XFS): a file as a few contiguous chunks.
- **Clusters** reduce pointer overhead in linked allocation.
- **UNIX inode:** 12 direct + 1 single + 1 double + 1 triple indirect.
- 4 KB blocks, 4-byte pointers → 1,024 pointers per block → max file ≈ 48 KB + 4 MB + 4 GB + 4 TB ≈ **4 TB**.
- **Max size = (direct + p + p² + p³) × block size**, with p = block size ÷ pointer size.

## Inodes, names and links

### What happens

An inode holds a file's size, owner, permissions, timestamps and the addresses of its data blocks. But it does **not** hold the file's **name**. The name is stored in the **directory**: a directory entry is just a pair of a name and an inode number. For example, the directory `/home/rahim` might contain the entry "`a.txt`, inode 5021".

Because the name is separate from the inode, two different names can point to the **same** inode. That's a **hard link**. Running `ln a.txt b.txt` adds a second directory entry, "`b.txt`, inode 5021". Now `a.txt` and `b.txt` are not two files; they are two names for **one** file. A change through either name is seen through the other. The inode keeps a **link count**, which is now 2. Deleting `a.txt` only removes that name and lowers the count to 1. The data is still there, reachable as `b.txt`. Only when the count reaches 0 is the data really freed. Since an inode number only means something inside its own file system, a hard link **can't point to a file on another file system**. Hard links to directories are not allowed, to prevent cycles.

A **soft link** (or **symbolic link**) is different: it's a small, separate file whose content is a **path**, such as `/home/rahim/a.txt`. Running `ln -s /home/rahim/a.txt c.txt` creates one. When you open `c.txt`, the OS reads the path inside it and opens that file instead. If `a.txt` is deleted, `c.txt` still exists, but the path in it leads nowhere, so the link is **broken**. Because it only stores a path, a soft link **can** point to a file on another file system, and to a directory.

### Key points

- The **inode** holds size, owner, permissions, timestamps and block addresses. **It does not hold the name**; the name is in the directory entry (name + inode number).

| | Hard link | Soft (symbolic) link |
|---|---|---|
| What it is | Another name for the **same inode** | A small file that stores a **path** |
| If the original name is deleted | Data remains (link count > 0) | The link **breaks** |
| Across file systems | No | Yes |
| To a directory | No | Yes |
| Command | `ln a b` | `ln -s a b` |

## Free-space management

### What happens

To create or grow a file, the file system needs to find free blocks quickly. So it keeps a record of which blocks are free, called the **free-space list** (even when it isn't actually a list). There are several ways to keep it.

**Bit vector (bitmap).** One bit for every block on the disk. In the convention used by Silberschatz, **1 means free** and **0 means allocated** (some books use the opposite, so read the question). If blocks 2, 3, 4, 5, 8 and 9 are free and all others are used, the bitmap starts **0011110011** (block 0 is the first bit). Finding a free block is easy: the CPU can check a whole word of 32 or 64 bits at once, skip words that are all 0, and find the first 1 bit. The block number is then (number of bits per word × number of all-zero words skipped) + position of the first 1 bit in the next word. Finding several free blocks next to each other is also easy. The downside is the bitmap's own size: a 1 TB disk with 4 KB blocks has 2²⁸ blocks, so the bitmap needs 2²⁸ bits, which is **32 MB**.

**Linked list.** All the free blocks are linked together, each free block holding a pointer to the next free one. The file system only stores the address of the first free block. This uses no extra space, since the pointers are kept inside blocks that are free anyway. But going through the list means reading each block from disk. Fortunately the file system usually just needs **one** free block, the first one, so this is rarely a problem.

**Grouping.** An improvement on the linked list. The first free block holds the addresses of the next n free blocks. The last of those n blocks holds the addresses of another n free blocks, and so on. One disk read now finds many free blocks at once.

**Counting.** Free blocks often come in runs, because whole files are freed together. So instead of listing every free block, store pairs: the address of the first free block in a run, and how many free blocks follow it. For example, "block 2, count 4" means blocks 2, 3, 4 and 5 are free. The list is much shorter.

**Space maps** (used by ZFS). The disk is divided into regions, and for each region the file system keeps a log of allocations and frees. This scales to the huge volumes ZFS is designed for.

### Key points

| Method | How | Pro / con |
|---|---|---|
| **Bit vector (bitmap)** | One bit per block, **1 = free** (Silberschatz) | Easy to find free blocks; takes space (1 TB, 4 KB blocks → **32 MB**) |
| **Linked list** | Free blocks linked together | No extra space; slow to traverse (rarely needed) |
| **Grouping** | First free block holds the addresses of n free blocks | Many free blocks found at once |
| **Counting** | (first free block, number of free blocks after it) | Short list when free space comes in runs |
| **Space maps** (ZFS) | Per-region logs | Scales to huge volumes |

- Blocks 2, 3, 4, 5, 8, 9 free → **0011110011…**

## Consistency and recovery

### What happens

Creating a file changes several things on disk: the free-space map (a block is now used), the inode (a new file), and the directory (a new name). Suppose the power fails after the first change but before the last. Now the disk is **inconsistent**: a block is marked as used, but no file owns it. There are several ways to deal with this.

**Consistency checker.** After a crash, a program goes through the whole file system, compares the directories, inodes and free-space map, and fixes anything that doesn't match. On Linux this is `fsck`; on Windows, `chkdsk`. It works, but on a large disk it can take hours, because it has to check everything.

**Journaling (log-structured) file systems.** Before changing anything, the file system first writes a description of **all** the changes it's about to make into a special area called the **journal** (or **log**). This group of changes is a **transaction**. Only after the transaction is safely written to the journal does the file system make the real changes. After a crash, the OS doesn't have to check the whole disk. It just looks at the journal:
- A transaction that was **completely** written to the journal is **replayed**: its changes are applied again, so they're all done.
- A transaction that was **not** completely written is **thrown away**, and none of its changes were made.

Either way, the disk ends up consistent, and recovery takes seconds. ext3, ext4, NTFS, XFS and JFS all use journaling.

**Copy-on-write file systems.** These never overwrite a block in place. To change a block, they write the new version into a **new** block, then update the pointers to point at it. Until the last pointer is switched, the old version is still fully intact. So the file system is always consistent on disk. A bonus is that **snapshots** (a frozen copy of the whole file system at one moment) are cheap: just keep the old blocks instead of freeing them. ZFS, Btrfs and APFS work this way.

**Backups** protect against losing the whole disk. There are three kinds:
- **Full backup:** copy everything.
- **Incremental backup:** copy only what changed since the **last backup of any kind**. Fast to make, but to restore you need the full backup plus every incremental one after it.
- **Differential backup:** copy everything that changed since the **last full backup**. Each one gets bigger over time, but to restore you only need the full backup plus the latest differential.

### Key points

- **Consistency checker:** `fsck` (Linux), `chkdsk` (Windows). Checks everything; slow on big disks.
- **Journaling:** write the changes to a **journal** as a **transaction** first, then apply them. After a crash, replay complete transactions and discard incomplete ones. Fast recovery. ext3/ext4, NTFS, XFS, JFS.
- **Copy-on-write:** never overwrite in place; always consistent; cheap **snapshots**. ZFS, Btrfs, APFS.
- **Backup:** **full**; **incremental** (since the last backup of any kind); **differential** (since the last full backup).

## File systems to know

### What happens

- **FAT32** is old and simple, and every device can read it, so it's used on **USB drives and memory cards**. Its big limit is that a single file can be at most **4 GB** (minus 1 byte). It has no permissions and no journaling. Volumes can be up to 2 TB in practice, though Windows will only format FAT32 volumes up to 32 GB.
- **exFAT** was made for flash drives and SD cards (SDXC) to remove FAT32's 4 GB file limit, while staying light and readable by Windows, macOS and Linux. If you need to copy a 5 GB file onto a USB drive, exFAT is the right choice.
- **NTFS** is the Windows file system. It has journaling, ACL permissions, encryption (**EFS**), compression, disk quotas, support for very large files and volumes, and keeps all file information in the **MFT (master file table)**.
- **ext4** is the default on many Linux distributions. The ext family grew step by step: **ext2** had no journal, **ext3** added journaling, and **ext4** added **extents** and much bigger limits (files up to 16 TB and volumes up to 1 EB with 4 KB blocks).
- **APFS** (2017) replaced HFS+ on macOS and iOS. It uses copy-on-write, supports snapshots and encryption, and is designed for SSDs.

### Key points

| File system | Used by / for | Key facts |
|---|---|---|
| FAT12 / FAT16 | Floppies, old DOS | FAT16 volumes up to 2 GB (4 GB with 64 KB clusters) |
| **FAT32** | USB drives, memory cards | **Max file 4 GB**; no permissions or journaling; Windows formats up to 32 GB |
| **exFAT** | Flash drives, SDXC cards | No 4 GB limit; light; Windows, macOS, Linux |
| **NTFS** | Windows | Journaling, ACLs, EFS encryption, compression, quotas, **MFT** |
| ReFS | Windows Server | Checksums, self-healing |
| ext2 / ext3 / **ext4** | Linux | ext2 no journal; ext3 journaling; ext4 **extents**, 16 TB files, 1 EB volumes |
| XFS | Linux (RHEL default) | High performance, large files, journaling |
| Btrfs | Linux | Copy-on-write, snapshots, checksums |
| ZFS | Solaris, FreeBSD, Linux | Copy-on-write, built-in RAID (RAID-Z), checksums |
| HFS+ / **APFS** | macOS / macOS and iOS | APFS: copy-on-write, snapshots, encryption, SSD-optimized |
| ISO 9660 / UDF | CD / DVD and Blu-ray | Optical media |
| tmpfs, procfs, sysfs | Linux | **Virtual** file systems in memory (`/tmp` sometimes, `/proc`, `/sys`) |
| swap | Linux | Not for files; used for paging |

## Revision sheet

| Topic | Remember |
|---|---|
| FCB | Holds a file's attributes; the **inode** in UNIX, an MFT row in NTFS |
| Open-file tables | System-wide (location, size, open count) + per-process (file pointer, rights); `open()` returns a file descriptor / handle |
| Locks | Shared (readers) / exclusive (writer); mandatory (Windows) / advisory (UNIX) |
| Access methods | Sequential (tape, editors), direct (databases), indexed (ISAM) |
| Directories | Single-level (collisions) → two-level (UFD/MFD) → tree (paths) → acyclic graph (sharing, reference count) → general graph (cycles, garbage collection) |
| Mounting | Attach a file system at a mount point; `/etc/fstab` |
| Consistency semantics | UNIX (immediate), session/AFS (after close), immutable |
| On disk | Boot control block, volume control block (**superblock**), directories, FCBs |
| VFS | One interface for all file systems; objects inode, file, superblock, dentry |
| Contiguous | Start + length; fast; external fragmentation; extents |
| Linked | Pointer in each block; sequential only; FAT = pointers in a table |
| Indexed | Index block; direct access; UNIX inode = 12 direct + single + double + triple (≈ 4 TB with 4 KB blocks) |
| Hard vs soft link | Same inode, survives delete, same FS only / path file, breaks, crosses FS |
| Free space | Bitmap (1 = free), linked list, grouping, counting, space maps |
| Recovery | fsck/chkdsk; journaling (ext4, NTFS); copy-on-write (ZFS, Btrfs, APFS) |
| Backup | Full; incremental (since last any); differential (since last full) |
| FAT32 | Max file 4 GB → use exFAT or NTFS for bigger files |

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
