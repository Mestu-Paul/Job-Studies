# 01. OS Basics ar Kernel

## Age bujho

Puro OS e ekta-i story cholbe: **Rahim er restaurant**.

| Restaurant | Computer |
|---|---|
| Rahim (manager) | Operating system |
| Chef | CPU |
| Kitchen er table | RAM |
| Store room | Disk |
| Recipe book | Program |
| Ekta order ja ekhon ranna hocche | Process |
| Waiter, bazar er lok | I/O device |

OS chara prottek program ke nijei disk, keyboard, RAM control korte hoto. Duita program eksathe printer e likhle page e duitar lekha mishe jeto. Tai majhkhane ekjon manager lage: **OS resource bhag kore dey ar hardware er jhamela lukiye rakhe.**

**6 ta main kaj:** process, memory, file, device (I/O), security, user interface.
- Prothom 4 ta resource bhag kora: chef (CPU), table (RAM), store room (file), waiter (device).
- Security: kitchen e baire er keu dhukbe na.
- User interface: customer Rahim er sathe kotha bole menu ba counter diye (CLI / GUI).

> Fixed shonkha nei. Kono boi e storage, networking, error detection, job accounting alada kore likhe, tai list 9-10 ta porjonto hoy. Exam e shonkha na, **"kon ta OS er kaj na?"** ashe: compiling, word processing er moto application er kaj.

### Batch theke multitasking, ekta line e story

- **Batch:** chef ek order shesh na kore porer ta dhore na. Majhe kono kotha nei.
- **Multiprogramming:** biryani chulay, chef boshe nei, salad katche. Goal: **CPU ke busy rakha**.
- **Time-sharing / multitasking:** chef protita order ke 2 minute kore dey, shob customer mone kore tar kaj hocche. Goal: **fast response**.
- **Multiprocessing:** shotti shotti ekadhik chef.
- **Real-time:** deadline miss kora jabe na. Airbag = **hard**, video streaming = **soft**.

> Trap: multiprogramming er jonno ekta CPU-i enough. Multiprocessing e ekadhik CPU lage.

### Kernel ar dual mode

Kitchen e shudhu staff dhukte pare. Customer kichu chaile **waiter ke bole**.
- Customer area = **user mode** (mode bit 1)
- Kitchen = **kernel mode** (mode bit 0)
- Waiter ke order dewa = **system call**

Keno? Kono program jodi direct disk e likhte parto, ekta bug e puro disk noshto hoto.

**Monolithic vs microkernel:**
- Monolithic (Linux): shob staff ek kitchen e. Kotha bola fast, kintu ekjon agun lagale puro kitchen bondho.
- Microkernel (QNX, MINIX): kitchen e shudhu chef, baki shobai alada room e. Ekjon er problem onno ke chhoy na, kintu protibar message pathate hoy, tai **slow**.
- Hybrid (Windows, macOS): majhamajhi.

## Revision sheet

| Item | Remember |
|---|---|
| OS functions | Process, memory, file, device (I/O), security/protection, user interface. Some books add secondary-storage, networking, error detection, job accounting. **Not** compiling code. |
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

## Na dekhe bolo

- [ ] OS er 6 ta main kaj ki?
- [ ] Multiprogramming ar multiprocessing er difference?
- [ ] Microkernel keno slow?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 1–4, 18, 28, 29
- [ ] MCQ: [set 3](../mcq-03.md) question 27

---

[Index](../README.md) · [Boot Process →](02-boot-process.md)
