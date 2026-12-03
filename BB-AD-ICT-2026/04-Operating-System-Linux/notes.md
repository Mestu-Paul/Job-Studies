# Operating System & Linux — Notes

## What recent exams ask

- Role/functions of an OS, OS types (batch, multiprogramming, time-sharing, real-time), kernel types (monolithic vs microkernel vs hybrid) with examples.
- Boot process: where BIOS/UEFI lives (ROM/flash), POST, boot order, MBR vs GPT, bootloader, PXE network boot.
- Process states and transitions (an I/O request moves a process to waiting/blocked), PCB contents, context switching, fork() counting, zombie/orphan.
- Threads: what each thread owns (stack, registers, PC) vs what threads share (code, data, heap, open files); user vs kernel threads; hyper-threading.
- CPU scheduling numericals: average waiting / turnaround time for FCFS, SJF, SRTF, priority (lower number = higher priority), round robin, with arrival at 0 and non-zero; which algorithms are non-preemptive; starvation and aging; SJF is optimal for average waiting time.
- Synchronization: critical-section requirements (mutual exclusion, progress, bounded waiting; no speed assumptions), semaphores (P/V arithmetic), mutex, spinlock, producer–consumer.
- Deadlock: four Coffman conditions, which prevention rule breaks which condition, Banker's algorithm (avoidance, safe state), minimum resources n(k−1)+1.
- Memory: paging address split (offset/page bits), page-table size, frame count, address translation, TLB and effective access time, page faults, page replacement (FIFO/LRU/Optimal fault counting, Belady's anomaly), thrashing, virtual memory/swap, segmentation, internal vs external fragmentation.
- I/O: interrupts vs polling, DMA, system calls (open/read/write/close), dual mode, log files.
- Tightly vs loosely coupled multiprocessors.
- Practical admin: Linux commands (chmod octal, chown, `ls -l` reading, grep, find, ps, top, kill, df, du, tar, ssh, scp, netstat/ss, sudo, pipes and redirection), key files (/etc/hosts, /etc/passwd, /etc/shadow), Windows commands (ipconfig, tracert, netstat, nbtstat, tasklist, chkdsk) and keyboard shortcuts.

---

## 1. OS basics

| Item | Remember |
|---|---|
| OS functions | Process, memory, file, device (I/O), security/protection, user interface. **Not** compiling code. |
| Kernel | Core of OS, always resident in memory, runs in kernel (privileged) mode |
| Shell | Command interpreter — interface between user and kernel (bash, cmd, PowerShell) |
| Dual mode | Mode bit: kernel = 0, user = 1. Privileged instructions (I/O, timer set, disable interrupts, MMU changes) only in kernel mode |
| Batch | Jobs grouped, no interaction |
| Multiprogramming | Several jobs in memory → **keep CPU busy** (maximise CPU utilisation) |
| Multitasking / time-sharing | Fast switching (time slices) → **short response time** for interactive users |
| Multiprocessing | More than one CPU |
| Real-time | **Hard RT**: missed deadline = failure (airbag, pacemaker). **Soft RT**: missed deadline = degraded quality (video streaming). Examples: VxWorks, FreeRTOS, QNX |
| Distributed / network OS | Many machines cooperating over a network |

### Kernel types

| Type | Idea | Examples | Pro / Con |
|---|---|---|---|
| Monolithic | All OS services (FS, drivers, networking) in kernel space | Linux (modular — loadable kernel modules), traditional UNIX, MS-DOS | Fast (function calls); a buggy driver can crash the whole kernel |
| Microkernel | Only minimum in kernel: **IPC, basic scheduling, low-level memory**; drivers/FS/network as user-space servers | Mach, QNX, MINIX 3, L4 | Reliable, secure, extensible; **slower due to message-passing (IPC) overhead** |
| Hybrid | Microkernel structure, many services kept in kernel for speed | Windows NT family, macOS (XNU) | Compromise |
| Exokernel | Minimal abstraction, apps manage hardware | Research | — |

## 2. Boot process

```
Power on → firmware (BIOS/UEFI in ROM / flash EEPROM) → POST
→ check boot order (USB / SSD / network-PXE / DVD)
→ BIOS: read MBR (sector 0)        UEFI: read EFI System Partition (GPT disk)
→ bootloader (GRUB2 / Windows Boot Manager) → kernel loaded into RAM
→ first user process init/systemd (PID 1) → services → login
```

| Term | Remember |
|---|---|
| BIOS / UEFI | Firmware stored in **ROM/flash on motherboard**; settings kept in battery-backed CMOS (NVRAM in UEFI) |
| POST | Power-On Self-Test — first thing firmware does (RAM, keyboard, video; beep codes) |
| Bootstrap loader | Small program in firmware that loads the OS loader |
| MBR | First sector, **512 bytes** = 446 B boot code + **64 B partition table (4 × 16 B → max 4 primary partitions)** + 2 B signature 0x55AA. Max disk ~2 TB |
| GPT | Used with UEFI; disks > 2 TB; 128 partitions (Windows default); backup header at disk end |
| Secure Boot | UEFI feature: only signed bootloaders run |
| PXE | Preboot eXecution Environment: boot **over the network** via NIC — gets IP from **DHCP**, downloads boot file via **TFTP** |
| Boot order | Set in BIOS/UEFI setup (Del/F2/F10/F12 boot menu). "No bootable device" after adding a disk → boot order points at a disk without a bootloader |
| Cold vs warm boot | Power-on start vs restart without power-off |
| Linux PIDs | PID 1 = systemd (or init); PID 0 = idle/swapper; PID 2 = kthreadd |

## 3. Processes

Process = program in execution (code + data + stack + heap + PCB). Program = passive file.

### States

```
New     --admit-->                     Ready --dispatch--> Running --exit--> Terminated
Running --quantum expiry / preempted--> Ready
Running --I/O request / event wait-->   Waiting (Blocked)
Waiting --I/O done / event occurs-->    Ready
```

| Transition | Cause |
|---|---|
| Running → Waiting | **I/O request**, wait for event, sleep |
| Running → Ready | Time quantum expires / preempted by higher priority |
| Waiting → Ready | I/O completed / event occurred |
| Ready → Running | Scheduler dispatches |
| Waiting → Running | **Impossible** directly (must go via Ready) |
| Ready → Waiting | **Impossible** (only a running process can request I/O) |

Suspended (swapped-out) ready/blocked states exist when medium-term scheduler swaps processes to disk.

### PCB (Process Control Block / task control block)

PID · process state · **program counter** · CPU registers · scheduling info (priority, queue pointers) · memory-management info (base/limit, page table) · accounting info (CPU time used) · I/O status (open files, devices). Linux: `task_struct`. **Not** in PCB: the program's source code.

### Context switch

Save state of current process into its PCB → load saved state of next process. **Pure overhead** (no useful work). CPU efficiency = q / (q + s), where q = quantum, s = switch time.

### Schedulers

| Scheduler | Job | Frequency |
|---|---|---|
| Long-term (job) | Admits jobs to memory → **controls degree of multiprogramming** | Least frequent |
| Short-term (CPU) | Picks next ready process for CPU | Most frequent (ms) |
| Medium-term | Swaps processes out/in (reduces multiprogramming) | Medium |
| Dispatcher | Actually gives CPU: context switch, switch to user mode, jump to PC. Time taken = dispatch latency | — |

### fork() and friends

| Call | Remember |
|---|---|
| `fork()` | Returns **0 in child**, **child's PID in parent**, −1 on failure |
| n `fork()` calls in sequence | **2ⁿ processes total**, 2ⁿ − 1 new children |
| `exec()` | Replaces process image with new program (PID unchanged) |
| `wait()` | Parent waits for child to finish |
| Zombie | Child finished, parent has **not** called wait() — entry stays in process table |
| Orphan | Parent died first — adopted by init/systemd (PID 1) |
| Daemon | Background service process (sshd, crond) |

IPC methods: shared memory (fast, needs sync) and message passing (pipes, message queues, sockets, signals).

## 4. Threads

| Per thread (private) | Shared by all threads of a process |
|---|---|
| Thread ID | Code (text) section |
| **Program counter** | Data section (global/static variables) |
| **Register set** | **Heap** |
| **Stack** (local variables, return addresses) | Open files, signals, address space |

| Item | Remember |
|---|---|
| Benefits | Responsiveness, resource sharing, economy (creating thread cheaper than process), multicore scalability |
| User-level threads | Managed by library, kernel unaware; fast switching; **one blocking call blocks the whole process** (many-to-one) |
| Kernel-level threads | Managed by OS; can run on multiple cores |
| Models | Many-to-one (Green threads), **one-to-one (Linux, Windows)**, many-to-many |
| Hyper-threading | Intel's **SMT (simultaneous multithreading)**: one physical core exposes **2 logical processors** (duplicated registers/architectural state, shared execution units). 4 cores + HT → OS sees 8 logical CPUs. Gain is well below 2× |

## 5. CPU scheduling

**Formulas** (CT = completion, AT = arrival, BT = burst)

- Turnaround time **TAT = CT − AT**
- Waiting time **WT = TAT − BT**
- Response time = first time on CPU − AT
- Throughput = processes completed / time

| Algorithm | Preemptive? | Notes |
|---|---|---|
| FCFS | **Non-preemptive** | Simple; **convoy effect** (short jobs stuck behind long one); no starvation |
| SJF | Non-preemptive | **Minimum average waiting time** (optimal); burst must be predicted (exponential averaging); starvation of long jobs |
| SRTF | Preemptive SJF | Optimal for preemptive; starvation |
| Priority | Either | Exam convention: **lower number = higher priority** unless stated. **Starvation → fixed by aging** (raise priority of long-waiting processes) |
| Round Robin | Preemptive | Time quantum q; good response time; no starvation. Large q → behaves like FCFS; tiny q → too many context switches |
| Multilevel queue | — | Separate queues (system / interactive / batch); fixed priority between queues |
| MLFQ | Preemptive | Processes move between queues; aging built in |

Starvation possible: SJF, SRTF, priority, multilevel queue. Never: FCFS, RR.

**Worked example** — P1 (AT 0, BT 8), P2 (1, 4), P3 (2, 9), P4 (3, 5):

| Algorithm | Schedule | WT of P1..P4 | Avg WT |
|---|---|---|---|
| FCFS | P1 0–8, P2 8–12, P3 12–21, P4 21–26 | 0, 7, 10, 18 | 8.75 |
| SJF (non-preemptive) | P1 0–8, P2 8–12, P4 12–17, P3 17–26 | 0, 7, 15, 9 | 7.75 |
| SRTF | P1 0–1, P2 1–5, P4 5–10, P1 10–17, P3 17–26 | 9, 0, 15, 2 | 6.5 |

**RR example** (q = 4, all AT 0): P1 24, P2 3, P3 3 → P1 0–4, P2 4–7, P3 7–10, P1 10–30. WT = 6, 4, 7 → avg 5.67.

Tips: draw the Gantt chart; at every arrival/completion re-check the ready queue (preemptive); on ties use FCFS order; WT for preemptive = CT − AT − BT (don't add pieces by hand).

## 6. Synchronization

| Term | Remember |
|---|---|
| Race condition | Outcome depends on order of concurrent access to shared data |
| Critical section (CS) | Code that touches shared data |
| CS requirements | **Mutual exclusion** (one at a time) · **Progress** (if CS free, a waiting process must be able to enter; decision not postponed forever) · **Bounded waiting** (limit on how many times others enter before you). **No assumption about relative speed or number of CPUs** |
| Peterson's solution | Software solution for **2 processes** (flag[] + turn); satisfies all three |
| Hardware support | Test-and-Set, Compare-and-Swap (atomic) |
| Semaphore | Integer S with atomic **wait()/P()/down** (S−−, block if not available) and **signal()/V()/up** (S++, wake one). Dijkstra |
| Counting vs binary | Counting: any value (pool of N resources). Binary: 0/1 |
| Mutex | Lock with **ownership** — only the thread that locked it unlocks it |
| Spinlock | Waiting thread **busy-waits** (loops); fine for short waits on multiprocessors |
| Monitor | High-level construct; only one process active inside; condition variables wait/signal |
| Semaphore arithmetic | Final value = initial − (#P) + (#V) |

**Producer–consumer (bounded buffer of N)**: `mutex = 1, empty = N, full = 0`

```
Producer:  wait(empty); wait(mutex); add item;    signal(mutex); signal(full);
Consumer:  wait(full);  wait(mutex); remove item; signal(mutex); signal(empty);
```

Trap: swapping the order to `wait(mutex)` before `wait(empty)` can deadlock.

Other classics: readers–writers (writer starvation), dining philosophers (all pick left fork → deadlock; fix: allow ≤ 4 at table, asymmetric pick-up).

## 7. Deadlock

**Coffman conditions — all four must hold at once**: Mutual exclusion · Hold and wait · **No preemption** · Circular wait.

| Strategy | How |
|---|---|
| Prevention | Break one condition (table below) |
| Avoidance | **Banker's algorithm** — grant only if state stays **safe** (needs max claims in advance). Single-instance: resource-allocation graph with claim edges |
| Detection & recovery | Wait-for graph (single instance) / detection algorithm; recover by killing processes or preempting resources (rollback) |
| Ignore | **Ostrich algorithm** — used by most general-purpose OSes (Linux, Windows) |

| Condition broken | Prevention rule |
|---|---|
| Mutual exclusion | Make resources sharable (usually impossible, e.g. printer) |
| **Hold and wait** | **Request all resources at once before starting**, or release everything before requesting more |
| No preemption | Take resources away from a waiting process |
| Circular wait | **Total ordering**: number resource types, request only in increasing order |

**Banker's**: Need = Max − Allocation. Safe if some order exists where each process's Need ≤ Available (then Available += its Allocation).
**Safe state → no deadlock. Unsafe → deadlock *possible*, not certain.**

**Resource-allocation graph**: cycle + single instance per type → deadlock **certain**; cycle + multiple instances → deadlock **possible**. No cycle → no deadlock.

**Minimum resources formula**: n processes each need at most k units → deadlock-free if total R ≥ **n(k − 1) + 1**.
Max processes for R units: n ≤ (R − 1)/(k − 1). Example: 3 processes × 4 units → 3·3 + 1 = 10.

Deadlock vs starvation: deadlock = circular wait, nobody proceeds; starvation = one process waits indefinitely while others proceed. Livelock = processes keep changing state but make no progress.

## 8. Memory management

| Term | Remember |
|---|---|
| Logical vs physical address | CPU generates logical (virtual); **MMU** translates to physical |
| Base & limit registers | Simple protection: legal range = base … base + limit − 1 |
| Placement | First fit (fastest), best fit (smallest leftover), worst fit (largest hole). First/best beat worst |
| **Internal fragmentation** | Wasted space *inside* an allocated block — fixed partitions, **paging** (last page). Average ≈ half a page per process |
| **External fragmentation** | Free memory scattered in holes — variable partitions, **segmentation**. Fix: **compaction** or paging |
| Paging | Logical memory → pages; physical → frames (same size). **No external fragmentation** |
| Segmentation | Logical units of varying size (code, data, stack) — user's view; segment table (base, limit) |
| Swapping | Whole process moved between memory and disk |

### Paging arithmetic

| Quantity | Formula |
|---|---|
| Offset bits | log₂(page size) |
| Page-number bits | VA bits − offset bits |
| Page-table entries | 2^(page-number bits) |
| Page-table size | entries × PTE size |
| Frames | physical memory / frame size |
| Physical address | frame × page size + offset |

32-bit VA, 4 KB page → **12 offset bits, 20 page bits**, 2²⁰ ≈ 1 M entries; with 4-byte PTEs → **4 MB page table** (per process). 1 KB = 2¹⁰, 4 KB = 2¹², 1 MB = 2²⁰, 1 GB = 2³⁰.

Logical address → page = ⌊addr / page size⌋, offset = addr mod page size.

### TLB and effective access time

- **TLB** (translation look-aside buffer): small fast associative cache of recent page-table entries → avoids the extra memory access for the page table.
- Hit ratio h, TLB time t, memory time m:
  **EAT = h(t + m) + (1 − h)(t + 2m)**
  e.g. t = 20, m = 100, h = 0.8 → 0.8×120 + 0.2×220 = **140 ns**. (Some books ignore t: 0.8×100 + 0.2×200 = 120 ns — read what the question gives.)
- Page-table base register (PTBR) points to page table; multilevel page tables cut table size; **inverted page table** = one entry per physical frame.

### Virtual memory

| Term | Remember |
|---|---|
| Virtual memory | Run programs **larger than physical memory**; only needed pages in RAM |
| Demand paging | Load page only when referenced (lazy swapper) |
| Page fault | Referenced page **not in memory** (valid–invalid bit = invalid) → trap to OS → find free frame (or victim) → read page from disk → update table → restart instruction |
| Swap space / page file | Disk area holding paged-out pages (Linux swap partition/file, Windows pagefile.sys) |
| Dirty (modify) bit | Page changed → must be written back to disk when replaced; clean pages just dropped |
| Copy-on-write | After fork, parent and child share pages until one writes |
| Locality of reference | Programs reuse recent/nearby addresses — why caching and paging work |
| Working set | Pages used in the last Δ references; give each process its working set |
| EAT with faults | EAT = (1 − p) × memory time + p × fault service time |

### Page replacement

| Algorithm | Replace | Notes |
|---|---|---|
| FIFO | Oldest loaded page | **Belady's anomaly**: more frames can give more faults |
| Optimal (OPT/MIN) | Page not used for the **longest time in future** | Fewest faults; **not implementable** (needs future) → benchmark |
| LRU | Page **least recently used** (past) | Good approximation of OPT; stack algorithm → **no Belady's anomaly** |
| Clock / second chance | FIFO + reference bit | LRU approximation |
| LFU / MFU | Least / most frequently used | Counting-based |

Classic: string 7,0,1,2,0,3,0,4,2,3,0,3,2,1,2,0,1,7,0,1, 3 frames → FIFO 15, LRU 12, OPT 9.
Belady: 1,2,3,4,1,2,5,1,2,3,4,5 with FIFO → 3 frames 9 faults, 4 frames 10 faults.
Counting tip: first k distinct references are always faults (compulsory misses).

**Thrashing**: process spends more time paging than executing; CPU utilisation collapses. Cause: **too high degree of multiprogramming** / too few frames. Fix: working-set model, page-fault-frequency control, reduce multiprogramming (suspend processes), add RAM.

## 9. I/O, interrupts, system calls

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

## 10. Multiprocessor systems

| Tightly coupled | Loosely coupled |
|---|---|
| Processors **share common main memory**, bus/clock, single OS image | Each node has **own private memory** (and OS) |
| Communicate through shared memory | Communicate by **message passing over a network** |
| SMP, multicore | Distributed systems, clusters |
| Fast, limited scalability | Scales well, slower communication |

SMP = symmetric (all CPUs equal, share OS); AMP = asymmetric (master–slave). UMA vs NUMA (non-uniform memory access).

## 11. Linux

### Permissions

```
-rwxr-x--- 1 rahim accounts 2048 Dec  1 10:15 report.sh
│└┬┘└┬┘└┬┘ │  owner  group   size  date          name
│ u   g   o  link count
type: - file, d directory, l symlink, c char device, b block device, p pipe, s socket
```

| r = 4 | w = 2 | x = 1 |
|---|---|---|

| Octal | Symbolic | Typical use |
|---|---|---|
| 777 | rwxrwxrwx | Everyone everything (avoid) |
| 755 | rwxr-xr-x | Scripts, directories, programs |
| 750 | rwxr-x--- | Owner full, group read/execute |
| 700 | rwx------ | Private directory/script |
| 644 | rw-r--r-- | Normal files |
| 640 | rw-r----- | Config readable by group |
| 600 | rw------- | Private keys (`~/.ssh/id_rsa`) |
| 400 | r-------- | Read-only for owner |

| On a directory | Meaning |
|---|---|
| r | List names (`ls`) |
| w | Create/delete/rename entries (needs x too) |
| x | Enter (`cd`) and access entries |

- `chmod 755 f` · `chmod u+x f` · `chmod g-w f` · `chmod o=r f` · `chmod a+r f` · `chmod -R` recursive
- `chown user:group f` · `chown -R` · `chgrp group f`
- **umask**: new file = 666 − umask, new dir = 777 − umask. umask 022 → files 644, dirs 755; umask 077 → 600/700.
- Special bits: setuid 4 (`rws` — runs as file owner, e.g. `/usr/bin/passwd`), setgid 2, **sticky 1** (`/tmp` = `drwxrwxrwt`: users delete only their own files). `chmod 4755`.

### Commands

| Command | Does |
|---|---|
| `pwd`, `cd`, `ls -la`, `ls -lh` | Where am I, move, list all incl. hidden / human sizes |
| `mkdir -p a/b`, `rmdir`, `rm -rf dir` | Make nested dirs, remove empty dir, remove recursively (dangerous) |
| `cp -r`, `mv`, `touch`, `ln -s target link` | Copy, move/rename, create empty file / update time, symbolic link |
| `cat`, `less`, `head -n 20`, `tail -f log` | Show, page, first lines, follow growing log |
| `wc -l`, `sort`, `uniq -c`, `cut -d: -f1`, `awk`, `sed 's/a/b/g'` | Count lines, sort, count duplicates, extract fields, text processing |
| `grep pattern file` | Search lines. `-i` ignore case, `-v` invert (non-matching), `-r` recursive, `-n` line numbers, `-c` **count matching lines**, `-l` file names only, `-w` whole word, `-E` extended regex |
| `find /var -name "*.log" -size +100M -mtime -7 -type f` | Search by name/size/time/type (live filesystem). `-exec rm {} \;` |
| `locate`, `which`, `whereis` | DB-based search, path of command, binary+man |
| `ps aux` / `ps -ef` | **Snapshot** of all processes |
| `top` / `htop` | **Live, continuously updated** process/CPU/memory view |
| `kill PID` | Sends **SIGTERM (15)** — polite. `kill -9 PID` = **SIGKILL** (cannot be caught). `killall name`, `pkill name` |
| `nice -n 10 cmd`, `renice` | Start/change priority (−20 highest … 19 lowest) |
| `cmd &`, `jobs`, `fg`, `bg`, `nohup` | Background, list jobs, foreground, resume in background, survive logout |
| `df -h` | **Free/used space per mounted filesystem** |
| `du -sh dir` | **Space used by a directory/file** |
| `free -h` | RAM and swap usage |
| `uptime`, `uname -a`, `hostname`, `whoami`, `id`, `who`, `w` | Load average, kernel info, name, current user, UID/GIDs, logged-in users |
| `tar -cvf a.tar dir` | Create archive. `-x` extract, `-t` list, `-z` gzip (`.tar.gz`), `-j` bzip2, `-f` file name, `-v` verbose. `tar -czvf b.tar.gz dir`, `tar -xzvf b.tar.gz` |
| `gzip f` / `gunzip f.gz`, `zip`/`unzip` | Compress |
| `ssh user@host` | Secure remote shell, **TCP 22**. `-p 2222` other port, `ssh-keygen`, `ssh-copy-id` |
| `scp file user@host:/path` | Secure copy over SSH (`-r` dirs, `-P` port). `rsync -avz` incremental sync |
| `ip addr` / `ifconfig`, `ip route`, `ping`, `traceroute`, `dig`, `nslookup` | Network config and tests |
| `netstat -tulnp` / `ss -tulnp` | **Listening** TCP/UDP ports, numeric, with process (ss = modern replacement) |
| `wget`, `curl` | Download / HTTP requests |
| `mount`, `umount`, `lsblk`, `fdisk -l`, `mkfs` | Filesystems and disks |
| `systemctl start/stop/restart/status/enable nginx` | Manage services (systemd); `enable` = start at boot |
| `crontab -e` | Schedule: `min hour day-of-month month day-of-week cmd`; `0 2 * * *` = daily 02:00, `*/5 * * * *` = every 5 min |
| `useradd`, `usermod -aG grp user`, `passwd`, `userdel`, `groupadd` | User admin |
| `sudo cmd` | Run as root (or other user) per **/etc/sudoers** (edit with `visudo`); `su -` switch user |
| `apt` / `dpkg` (Debian, Ubuntu); `yum` / `dnf` / `rpm` (RHEL, CentOS, Fedora) | Packages |
| `man cmd`, `history`, `alias`, `echo $PATH`, `export VAR=x` | Help, previous commands, shortcuts, env |

### Redirection and pipes

| Syntax | Meaning |
|---|---|
| `cmd > f` | stdout to f (**overwrite**) |
| `cmd >> f` | stdout to f (**append**) |
| `cmd < f` | stdin from f |
| `cmd 2> f` | stderr (fd 2) to f |
| `cmd > f 2>&1` / `cmd &> f` | stdout **and** stderr to f |
| `cmd > /dev/null` | Discard output |
| `cmd1 \| cmd2` | Pipe: stdout of cmd1 → stdin of cmd2 |
| `cmd \| tee f` | Show and save |
| `cmd1 && cmd2` / `cmd1 \|\| cmd2` | Run cmd2 only if cmd1 succeeds / fails |

Example: `grep "404" access.log | wc -l` → number of lines containing 404.

### Important files and directories

| Path | Holds |
|---|---|
| `/etc/passwd` | User accounts, world-readable: `name:x:UID:GID:comment:home:shell` (7 fields; `x` = password is in shadow). UID 0 = root |
| `/etc/shadow` | **Hashed passwords** + ageing, root-only |
| `/etc/group` | Groups and members |
| `/etc/hosts` | **Static hostname → IP mapping**, checked before DNS by default |
| `/etc/resolv.conf` | DNS server addresses |
| `/etc/fstab` | Filesystems mounted at boot |
| `/etc/sudoers` | Who may use sudo |
| `/etc/ssh/sshd_config` | SSH server config (port, PermitRootLogin) |
| `/etc/crontab` | System cron jobs |
| `/var/log` | Logs |
| `/proc` | Virtual FS: process and kernel info (`/proc/cpuinfo`, `/proc/meminfo`) |
| `/dev` | Device files (`/dev/sda`, `/dev/null`) |
| `/home`, `/root` | User homes, root's home |
| `/bin`, `/sbin`, `/usr`, `/opt`, `/boot`, `/tmp` | Commands, admin commands, programs, add-on software, kernel+GRUB, temporary |

### Signals

| No. | Name | Trigger |
|---|---|---|
| 1 | SIGHUP | Terminal closed / reload config |
| 2 | SIGINT | Ctrl+C |
| 9 | SIGKILL | `kill -9` — cannot be caught or ignored |
| 15 | SIGTERM | Default `kill` |
| 19 / 20 | SIGSTOP / SIGTSTP | Stop / Ctrl+Z |

## 12. Windows commands and shortcuts

| Command | Does |
|---|---|
| `ipconfig` / `ipconfig /all` | IP config / full detail (MAC, DHCP, DNS servers) |
| `ipconfig /release`, `/renew` | Give up / request DHCP lease |
| `ipconfig /flushdns`, `/displaydns` | **Clear** / show local DNS resolver cache |
| `ping host` (`-t` continuous, `-n 10` count) | Reachability (ICMP echo) |
| `tracert host` | **Route hops** to destination (Linux `traceroute`); `pathping` = tracert + loss stats |
| `nslookup name` | Query DNS |
| `netstat -ano` | All connections/listening ports, **numeric**, with **PID** (`-b` exe name, `-r` routing table, `-s` per-protocol stats, `-e` Ethernet stats) |
| `nbtstat` | **NetBIOS over TCP/IP** stats and name tables: `-a name` / `-A IP` remote name table, `-n` local names, `-c` name cache, `-R` purge and reload cache |
| `arp -a`, `route print`, `getmac` | ARP cache, routing table, MAC addresses |
| `tasklist` | List running processes with PID (Linux `ps`) |
| `taskkill /PID 1234 /F`, `taskkill /IM app.exe /F` | Kill process (force) |
| `chkdsk C: /f` (`/r` also find bad sectors) | **Check disk and fix file-system errors** |
| `sfc /scannow` | System File Checker — repair protected system files |
| `diskpart`, `format` | Disk partitioning, format |
| `systeminfo`, `hostname`, `whoami`, `winver` | System details, name, user, version |
| `gpupdate /force`, `gpresult /r` | Refresh / show Group Policy |
| `net use Z: \\server\share`, `net user` | Map drive, manage users |
| `shutdown /s /t 0`, `shutdown /r` | Shut down now, restart |
| `mstsc` | Remote Desktop client (RDP, TCP 3389) |
| `dir`, `cd`, `copy`, `xcopy`, `robocopy`, `del`, `ren`, `md`, `rd`, `type`, `cls`, `attrib +h` | File basics |
| `msconfig`, `regedit`, `services.msc`, `devmgmt.msc`, `diskmgmt.msc`, `eventvwr.msc`, `compmgmt.msc`, `perfmon`, `resmon`, `msinfo32` | GUI admin tools |

| Shortcut | Action |
|---|---|
| **Win + P** | **Project / display mode** (PC screen only, Duplicate, Extend, Second screen only) |
| **Ctrl + Shift + N** (File Explorer) | **New folder** (in Chrome/Edge it opens an Incognito/InPrivate window — trap) |
| Win + E | File Explorer |
| Win + D | Show/hide desktop |
| Win + L | Lock PC |
| Win + R | Run dialog |
| Win + I | Settings |
| Win + X | Power-user (Quick Link) menu |
| Win + Tab | Task View |
| Win + V | Clipboard history |
| Win + Shift + S | Screen snip |
| Ctrl + Shift + Esc | Task Manager directly |
| Ctrl + Alt + Del | Security options screen |
| Alt + Tab / Alt + F4 | Switch window / close window |
| F2 | Rename |
| Shift + Delete | Delete permanently (skip Recycle Bin) |

## Common traps

- Waiting → Running and Ready → Waiting are **not** valid transitions.
- Threads share heap but **not** stack.
- n forks → 2ⁿ processes, 2ⁿ − 1 children.
- "Speed assumption" is **not** a critical-section requirement.
- Requesting all resources up-front breaks **hold and wait**, not circular wait.
- Unsafe ≠ deadlocked. Cycle in RAG with multiple instances ≠ deadlock.
- Paging → internal fragmentation; segmentation → external.
- Optimal = future; LRU = past; FIFO = Belady.
- `kill` without number = SIGTERM, not SIGKILL.
- `df` = filesystem free space; `du` = directory usage.
- `>` overwrites, `>>` appends.
- Passwords (hashed) are in `/etc/shadow`, not `/etc/passwd`.
- `ps` = snapshot, `top` = live.
- `ipconfig /flushdns` (DNS cache) vs `nbtstat -R` (NetBIOS name cache).
