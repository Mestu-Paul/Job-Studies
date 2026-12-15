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

## Self-check (without looking)

- [ ] Give one weakness of each of the 3 allocation methods.
- [ ] What does an inode not hold?
- [ ] What is the difference between a hard link and a soft link?

## Practice

- [ ] Written: [written-01](../written-01.md) Q16

---

[← Disk Scheduling](15-disk-scheduling.md) · [Index](../README.md) · [I/O, Interrupt, System Call →](17-io-interrupt-system-call.md)
