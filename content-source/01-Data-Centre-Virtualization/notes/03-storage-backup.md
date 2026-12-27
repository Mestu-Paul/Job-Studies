# 3. Storage and Backup

## DAS, NAS and SAN

### What happens

The three types differ in **where the file system sits** and **what the server asks for**.

With **DAS** (direct-attached storage), the disk is connected directly to one server. It is simple, but other servers cannot use its free space.

With **NAS** (network-attached storage), a storage device on the normal LAN runs its own file system. A client asks for a file, for example `report.pdf`, and the NAS finds the blocks itself. Several clients can share the same files.

With a **SAN** (storage area network), servers reach storage over a dedicated network and ask for numbered **blocks**. The server sees the SAN volume as if it were a local disk and puts its own file system on it. This has low latency, which suits databases and virtual machine disks.

### Key points

| | DAS | NAS | SAN |
|---|---|---|---|
| Access | Block | **File** | **Block** |
| Connection | SATA, SAS, NVMe | Ethernet LAN | Fibre Channel or iSCSI |
| Protocols | SCSI, NVMe | **NFS, SMB/CIFS** | **FC, iSCSI, FCoE** |
| File system managed by | The server | The NAS device | The server |
| Typical use | One server | Shared folders | Databases, VM storage |

- **iSCSI** carries SCSI commands over TCP/IP, so a SAN can run on Ethernet.
- **Object storage** keeps each item with metadata and a unique key, and is reached through an HTTP API. It suits images, videos and backups.

## Full, incremental and differential backup

### What happens

Take a system with 100 GB of data in which 5 GB of different files change each day. A full backup is taken on Friday night. The server fails on Wednesday morning, after the Tuesday night backup.

**Incremental:** each night copies only what changed since the **last backup of any kind**. Saturday, Sunday, Monday and Tuesday each copy 5 GB. To restore, you need the Friday full and then all four incrementals in order. If one is damaged, the later ones cannot be used safely.

**Differential:** each night copies everything changed since the **last full backup**. Saturday copies 5 GB, Sunday 10, Monday 15 and Tuesday 20. To restore, you need only the Friday full and the Tuesday differential.

So incremental saves time every night and costs time at restore. Differential does the opposite.

### Key points

| | Full | Incremental | Differential |
|---|---|---|---|
| Copies | Everything | Changes since last backup of any type | Changes since last **full** |
| Backup speed | Slowest | Fastest | Medium, grows daily |
| Restore needs | The full | Full + **every** incremental | Full + **latest** differential |
| In the example | 100 GB | 4 × 5 = 20 GB | 5 + 10 + 15 + 20 = 50 GB |

- **Archive bit:** full and incremental backups clear it. Differential does not, so the same files are copied again next time.
- **3-2-1 rule:** 3 copies of the data, on 2 kinds of media, with 1 copy off-site.
- An **immutable** or offline copy protects against ransomware, which often attacks backups too.
- A **snapshot** records the state at one moment. If it is stored on the same system as the data, it is lost with that system, so it does not replace a backup.
- A backup is proven only by a **test restore**.
