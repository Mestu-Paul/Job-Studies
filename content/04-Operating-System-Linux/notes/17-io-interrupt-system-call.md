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

## In depth

### I/O hardware

- **Port:** a connection point for a device (serial port, USB port).
- **Bus:** a set of wires plus a protocol shared by several devices: **PCIe** (fast internal bus for GPUs and NVMe SSDs), **USB**, **SATA**, the older PCI and ISA. A **daisy chain** connects devices one after another.
- **Controller (host adapter):** electronics that operate a port, bus or device (a SATA controller, a USB host controller). Complex devices have their own controller with a processor and memory.
- **Controller registers:**
  - **data-in:** read by the host to get input
  - **data-out:** written by the host to send output
  - **status:** bits the host reads: command complete, byte available, error
  - **control:** written by the host to start a command or change the device's mode

**How the CPU talks to controller registers**

| Port-mapped (isolated) I/O | Memory-mapped I/O |
|---|---|
| Separate **I/O address space**; special instructions (`in`, `out` on x86) | Device registers appear as **memory addresses**; ordinary load/store instructions |
| Memory and I/O addresses don't conflict | Simpler programming, any instruction can access devices; uses part of the address space |
| Older x86 devices (keyboard, serial) | Graphics memory, most modern devices |

### Polling in detail (programmed I/O)

The host and controller coordinate using a **busy bit** (status register) and a **command-ready bit** (control register):
1. The host reads the busy bit repeatedly until it is clear (**busy waiting / polling**).
2. The host writes the command and data, and sets command-ready.
3. The controller sets busy, does the I/O, then clears command-ready and busy.

Efficient if the device is fast and ready almost immediately; wasteful if the CPU spins for a long time.

### Interrupts in detail

1. The device controller raises a signal on the CPU's **interrupt-request line**.
2. After each instruction, the CPU checks that line. If it's raised, the CPU saves the current state (PC, registers) and jumps to the **interrupt handler (ISR)**.
3. The address is found in the **interrupt vector table**: an array of ISR addresses indexed by **interrupt number**.
4. The handler services the device, then executes a **return-from-interrupt** instruction, restoring the saved state.

- **Interrupt controller** hardware provides: deferring interrupts during critical processing, efficient dispatch to the right handler, and **multilevel interrupts** (priority levels: a high-priority interrupt can preempt a low-priority handler).
- **Two interrupt-request lines:** **non-maskable** (NMI, for unrecoverable errors like memory errors; cannot be ignored) and **maskable** (can be turned off by the CPU during critical code; used by device controllers).
- **Interrupt chaining:** when there are more devices than vector entries, each vector entry points to a **list** of handlers, called one by one until one claims the interrupt.
- Interrupts are also used for **exceptions** (divide by zero, page faults, protection violation), **system calls** (a software interrupt / **trap**), and **timer** ticks for time slicing.
- **Hardware interrupt** = from a device, asynchronous. **Software interrupt / trap** = caused by an instruction, synchronous.
- Linux splits handlers into a fast **top half** (acknowledge the device) and a deferred **bottom half** (the rest of the work: softirqs, tasklets, workqueues).

### DMA in detail

1. The CPU writes a **DMA command block** in memory: source address, destination address, byte count; it gives the DMA controller the block's address.
2. The DMA controller operates the memory bus directly, transferring the data **without the CPU**.
3. Handshaking with the device uses the **DMA-request** and **DMA-acknowledge** lines.
4. When the whole transfer is done, the DMA controller **interrupts the CPU once**.

- **Cycle stealing:** while the DMA controller uses the memory bus, the CPU is briefly blocked from main memory (it can still use its caches). This slows the CPU slightly but the overall gain is large.
- **Burst mode:** DMA transfers the whole block in one go, holding the bus. **Cycle-stealing mode:** one word at a time, releasing the bus in between. **Transparent mode:** uses the bus only when the CPU isn't using it.
- **DVMA (direct virtual memory access):** DMA using virtual addresses.

| | Programmed I/O (polling) | Interrupt-driven I/O | DMA |
|---|---|---|---|
| CPU involved | Every byte, and busy waiting | Every byte (one interrupt per byte/word) | Only at start and end |
| Interrupts | None | One per unit of data | **One per block** |
| Best for | Very fast or very simple devices | Slow, character devices (keyboard) | Large transfers (disk, network) |

### Application I/O interface

The OS hides device differences behind a few **standard interfaces**; device-specific code lives in **device drivers**.

| Device type | Accessed | Examples | Commands |
|---|---|---|---|
| **Block device** | Fixed-size blocks; random access | Disks, SSDs | `read`, `write`, `seek`; can be memory-mapped |
| **Character device** | Byte by byte, as a stream | Keyboard, mouse, serial port, terminal | `get`, `put` |
| **Network device** | Through the **socket** interface | Network cards | `socket`, `connect`, `send`, `receive`, `select` |

In Linux, `ls -l /dev` shows **b** for block devices and **c** for character devices.

- **Clocks and timers:** report the current time, elapsed time, and trigger an action at a set time. The **programmable interval timer** generates periodic interrupts for time slicing and flushing buffers.
- **`ioctl()`** (UNIX): an "escape" system call to send any device-specific command to a driver.

**Blocking, non-blocking and asynchronous I/O**

| Kind | Behaviour | Example |
|---|---|---|
| **Blocking (synchronous)** | The process is **suspended** until the I/O completes. Easiest to program | Normal `read()` |
| **Non-blocking** | The call **returns immediately** with whatever data is available (maybe none) | A user interface reading the keyboard while showing video; `select()`, `poll()` |
| **Asynchronous** | The call returns immediately; the I/O continues and the process is **notified later** (signal, callback) when it's **completely** done | `aio_read()`, Windows overlapped I/O, `io_uring` |

Difference: non-blocking returns what is available **now**; asynchronous asks for the **full** transfer and reports completion later.

**Vectored I/O (scatter–gather):** one system call reads into or writes from several buffers (`readv()`, `writev()`).

### Kernel I/O subsystem

Services the kernel provides for I/O:
- **I/O scheduling:** reorders requests in a device queue to improve efficiency and fairness (disk scheduling, [note 15](15-disk-scheduling.md)).
- **Buffering:** a memory area holding data while it moves between two devices or a device and an application. Reasons: **speed mismatch** (a modem fills a buffer slowly, the disk writes it fast), **different transfer sizes** (network packets reassembled into messages), and **copy semantics** (the data written is the version at the time of the call, even if the application changes its buffer afterwards).
  - **Single buffering:** one buffer; the process waits while it's filled.
  - **Double buffering:** two buffers; while one is being filled by the device, the other is being emptied by the process. Used for video and audio.
  - **Circular (ring) buffering:** more than two buffers in a ring; for bursty data (keyboard buffer, network).
- **Caching:** keeps a **copy** of data in faster storage. Difference from a buffer: a buffer may hold the **only** copy of data in transit; a cache always holds a copy of data that exists elsewhere.
- **Spooling:** a buffer (on disk) holding output for a device that **can't accept interleaved data streams**, such as a printer. Each application's output is spooled to a separate file and the spooler sends them one at a time. SPOOL = Simultaneous Peripheral Operations On-Line.
- **Device reservation:** exclusive access to a device (allocate/deallocate); watch out for deadlock.
- **Error handling:** retry (disk read again), return an error code (`errno` in UNIX), log the error.
- **I/O protection:** all I/O instructions are **privileged**, so users must go through system calls; memory-mapped device memory is protected by the memory-protection system.
- **Kernel data structures:** open-file table, device control tables, buffers.
- **Power management:** turn idle devices off, CPU sleep states (ACPI).

### Life cycle of an I/O request (blocking read)

1. The process issues a blocking `read()` system call on an open file.
2. The kernel checks parameters; if the data is already in the **buffer cache**, it returns it immediately.
3. Otherwise it schedules physical I/O; the process moves from the run queue to the device's **wait queue**.
4. The kernel sends the request to the **device driver**, which allocates a buffer and sends commands to the **device controller**.
5. The controller operates the device (with DMA for block transfers).
6. When the transfer is done, the controller generates an **interrupt**.
7. The **interrupt handler** stores the data and signals the driver.
8. The driver tells the kernel the request is complete; the kernel copies the data into the process's address space and moves the process back to the **ready queue**.
9. When the scheduler picks it, the process continues as if `read()` had just returned.

### I/O software layers (top to bottom)

1. **User-level I/O software:** libraries (`printf`, `scanf`, stdio buffering) and spoolers.
2. **Device-independent OS software:** uniform naming, protection, blocking, buffering, allocation, error reporting.
3. **Device drivers:** device-specific code that turns generic requests into controller commands.
4. **Interrupt handlers.**
5. **Hardware** (controllers and devices).

### System calls in more detail

- Programmers usually use an **API** instead of calling system calls directly: **POSIX API** (UNIX, Linux, macOS), **Windows API (Win32)**, **Java API**. The C library (**libc**) provides the **system-call interface**.
- Each system call has a **number**; the interface keeps a **table** indexed by these numbers.
- **Passing parameters to the kernel:**
  1. In **registers** (simplest, but limited in number). Linux on x86-64 uses registers.
  2. In a **block (table) in memory**, whose address is passed in a register.
  3. **Pushed onto the stack** by the program and popped by the OS.
- Steps: the program calls the library function → it puts the system-call number and parameters in registers → executes a trap instruction (`syscall` on x86-64, `int 0x80` on old Linux) → the CPU switches to **kernel mode** and jumps to the system-call handler → the handler looks up the number in the table and runs the service routine → the result goes back in a register → return to **user mode**.
- Six categories: **process control**, **file management**, **device management**, **information maintenance**, **communications**, **protection** (table above).
- `strace` (Linux) shows every system call a program makes.

### Performance

I/O is a major factor in system performance: context switches, data copying, and interrupt handling all cost CPU time. Ways to improve it: reduce context switches and data copies, reduce interrupts (large transfers, smart controllers, polling when the device is busy), use DMA, move work into hardware, and balance CPU, memory, bus and I/O performance.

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
- [ ] Name the 4 registers of a device controller.
- [ ] Port-mapped vs memory-mapped I/O.
- [ ] Describe the steps of handling an interrupt. What is the interrupt vector table?
- [ ] Maskable vs non-maskable interrupt; hardware interrupt vs trap.
- [ ] What is cycle stealing?
- [ ] Block vs character device: one example each.
- [ ] Blocking vs non-blocking vs asynchronous I/O.
- [ ] Buffer vs cache. Why use double buffering?
- [ ] Three ways to pass parameters to a system call.
- [ ] List the I/O software layers from user to hardware.

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 21–26, 28–30
- [ ] Written: [written-01](../written-01.md) Q17 (a)
- [ ] MCQ: [set 5](../mcq-05.md) question 39

---

[← File System](16-file-system.md) · [Index](../README.md) · [Linux Permissions and Important Files →](18-linux-permission-files.md)
