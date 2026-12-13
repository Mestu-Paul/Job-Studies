# 16. File System

**File allocation:** file er block gula disk e kivabe thakbe?

| Method | Cinema hall er bhashay | Bhalo | Kharap |
|---|---|---|---|
| Contiguous | Shobai pashapashi seat | Fast, direct access | External fragmentation, file boro kora kothin |
| Linked | Protteke jane porer jon kothay | External fragmentation nei | Direct access slow, ekta link gele baki shob gelo |
| Indexed | Ekta list e shobar seat number | Direct access, fragmentation nei | Index block er extra jayga |

**FAT** = linked er table version. **UNIX/ext4 inode** = indexed.

**Inode** e ki thake: size, owner, permission, time, block er address. **File er naam thake na**, naam thake directory te. Tai ek file er duita naam (hard link) howa shombhob.

| | Hard link | Soft (symbolic) link |
|---|---|---|
| Ki | Ek-i inode er arekta naam | Path lekha ekta chirkut |
| Ashol ta delete korle | Data thake | Bhenge jay |
| Onno filesystem e | Na | Hae |

| File system | Kothay |
|---|---|
| FAT32 | Pen drive, max file 4 GB |
| NTFS | Windows, permission, journaling |
| ext4 | Linux, journaling |

**Journaling** = kaj korar age diary te lekha "eta korte jacchi". Majhe current gele diary dekhe thik kora jay.

## Na dekhe bolo

- [ ] 3 ta allocation method er ekta kore weakness bolo.
- [ ] Inode e ki thake na?
- [ ] Hard link ar soft link er difference?

## Practice

- [ ] Written: [written-01](../written-01.md) Q16

---

[← Disk Scheduling](15-disk-scheduling.md) · [Index](../README.md) · [I/O, Interrupt, System Call →](17-io-interrupt-system-call.md)
