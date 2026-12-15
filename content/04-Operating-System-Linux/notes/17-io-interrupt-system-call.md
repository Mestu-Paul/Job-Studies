# 17. I/O, Interrupt, System Call

## Understand first

Ways the CPU can deal with a slow device, explained with a guest arriving at your house:

- **Polling:** you open the door every minute to check whether the guest has come. The CPU wastes its time checking.
- **Interrupt:** you go to the door only when the doorbell rings. The device tells the CPU when it is ready.
- **DMA (Direct Memory Access):** you tell the doorman "bring all the goods inside, and ring the bell **only once at the end**". Best for large data transfers.
- **Spooling:** the printer is slow, so print jobs wait in a queue on the disk.

A **system call** is how a user program asks the kernel to do something it is not allowed to do itself (read a file, create a process). It switches the CPU from user mode to kernel mode.

## Revision sheet

| Term | Remember |
|---|---|
| Polling (programmed I/O) | CPU repeatedly checks device status → **wastes CPU cycles (busy waiting)** |
| Interrupt-driven I/O | Device signals CPU when ready; CPU runs ISR via **interrupt vector table**; saves state, then resumes |
| **DMA** | DMA controller moves a **block** between device and memory **without CPU per byte**; CPU interrupted **once at end**; cycle stealing on the bus |
| Trap / exception | Software-generated interrupt (system call, divide by zero, page fault) |
| Maskable vs non-maskable | NMI cannot be disabled (hardware failure) |
| Spooling | Queue output on disk for slow device — **printer** |
| Buffering / caching | Smooth speed mismatch / keep copy of data in faster storage |

**System call** = interface for a user program to request a kernel service; causes switch **user mode → kernel mode** (trap).

| Category | UNIX/POSIX | Windows |
|---|---|---|
| Process control | fork, exec, exit, wait | CreateProcess, ExitProcess, WaitForSingleObject |
| File management | **open, read, write, close**, lseek | CreateFile, ReadFile, WriteFile, CloseHandle |
| Device management | ioctl, read, write | DeviceIoControl |
| Information | getpid, alarm, time | GetCurrentProcessID |
| Communication | pipe, socket, shmget, mmap | CreatePipe, MapViewOfFile |
| Protection | chmod, chown, umask | SetFileSecurity |

`open()` returns a **file descriptor** (0 = stdin, 1 = stdout, 2 = stderr). Copy a file: open(src) → open/creat(dst) → read → write (loop) → close. `printf()`, `fopen()` are **library functions** that call write/open underneath.

**Logs**

| Where | What |
|---|---|
| `/var/log/` | Linux log directory |
| `/var/log/syslog` (Debian/Ubuntu), `/var/log/messages` (RHEL) | General system log |
| `/var/log/auth.log` (Debian) / `/var/log/secure` (RHEL) | Logins, sudo, SSH auth failures |
| `dmesg` | Kernel ring buffer (boot, driver, hardware messages) |
| `journalctl` | systemd journal (`-u nginx`, `-f` follow) |
| `last`, `lastb` | Successful / failed login history |
| Windows **Event Viewer** (`eventvwr.msc`) | Application, Security (logon events), System logs |

### Multiprocessor systems

| Tightly coupled | Loosely coupled |
|---|---|
| Processors **share common main memory**, bus/clock, single OS image | Each node has **own private memory** (and OS) |
| Communicate through shared memory | Communicate by **message passing over a network** |
| SMP, multicore | Distributed systems, clusters |
| Fast, limited scalability | Scales well, slower communication |

SMP = symmetric (all CPUs equal, share OS); AMP = asymmetric (master–slave). UMA vs NUMA (non-uniform memory access).

## Self-check (without looking)

- [ ] How many times is the CPU interrupted in a DMA transfer?
- [ ] Give one example each of a system call and a library function.
- [ ] Where is spooling used?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 21–26, 28–30
- [ ] Written: [written-01](../written-01.md) Q17 (a)

---

[← File System](16-file-system.md) · [Index](../README.md) · [Linux Permissions and Important Files →](18-linux-permission-files.md)
