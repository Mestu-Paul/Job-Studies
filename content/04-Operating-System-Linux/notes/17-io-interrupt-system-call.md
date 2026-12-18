# 17. I/O, Interrupt, System Call

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## I/O hardware

### What happens

A computer is connected to many devices: keyboard, mouse, disk, network card, printer, screen. The CPU is extremely fast and most devices are extremely slow by comparison, and every device works differently. This note is about how the CPU and the OS talk to devices without wasting time.

Three pieces of hardware are involved:

- A **port** is a connection point where a device plugs in, such as a USB port or a serial port.
- A **bus** is a set of wires shared by several devices, together with the rules (protocol) for using them. Examples: **PCIe**, the fast internal bus used by graphics cards and NVMe SSDs; **USB**; **SATA**; and older ones such as PCI and ISA. When devices are connected one after another, each plugged into the previous one, it's called a **daisy chain**.
- A **controller** (also called a **host adapter**) is the electronics that actually operates a port, bus or device, for example the SATA controller or the USB host controller. Complex devices such as disks have their own controller with a small processor and memory built in.

The CPU doesn't control a device directly. It talks to the device's **controller** by reading and writing a few small storage locations in the controller, called **registers**. A typical controller has four:

- **data-in:** the CPU reads it to get input from the device.
- **data-out:** the CPU writes it to send output to the device.
- **status:** the CPU reads it to find out the device's state, through bits such as "command finished", "a byte is ready to read" or "an error happened".
- **control:** the CPU writes it to give the device a command or change its mode.

### How the CPU reaches those registers

There are two ways.

**Port-mapped (isolated) I/O.** Device registers have their **own separate set of addresses**, called the I/O address space, apart from memory addresses. The CPU uses **special instructions** to reach them; on x86 these are `in` and `out`. Because the two address spaces are separate, a device address can never be confused with a memory address. Older x86 devices such as the keyboard and serial port work this way.

**Memory-mapped I/O.** Device registers are given **ordinary memory addresses**. Reading or writing those addresses with normal instructions actually talks to the device. Programming is simpler, because any instruction that works on memory works on the device too. The cost is that those addresses are used up and can't be used for RAM. Graphics memory and most modern devices are memory-mapped.

### Key points

- **Port** = connection point. **Bus** = shared wires + protocol (PCIe, USB, SATA; older PCI, ISA). **Daisy chain** = devices connected one after another. **Controller (host adapter)** = electronics that operate a port, bus or device.
- Controller registers: **data-in** (CPU reads input), **data-out** (CPU writes output), **status** (CPU reads state), **control** (CPU writes commands).
- **Port-mapped I/O:** separate I/O address space, special instructions (`in`, `out`). Old x86 devices.
- **Memory-mapped I/O:** device registers at memory addresses, normal instructions. Graphics, most modern devices.

## Polling (programmed I/O)

### What happens

The simplest way for the CPU to work with a device is to keep **checking** it. Say the CPU wants to send one byte to a device. The controller has a **busy bit** in its status register (set while the device is working) and a **command-ready bit** in its control register (set by the CPU when a new command is waiting). The steps are:

1. The CPU reads the busy bit again and again, in a loop, until the device is no longer busy. This repeated checking is **polling**, and the CPU sitting in a loop doing nothing useful is **busy waiting**.
2. The CPU writes the byte into the data-out register and sets the command-ready bit.
3. The controller sees command-ready, sets busy, sends the byte to the device, and when it's done, clears command-ready and busy.

If the device is fast and is almost always ready, the loop in step 1 ends right away, and polling is efficient. But if the device is slow, the CPU can spend thousands or millions of cycles going round the loop, cycles that could have been used to run other programs.

### Key points

- **Polling (programmed I/O):** the CPU repeatedly reads the device's status until it's ready.
- Uses the **busy bit** (status) and the **command-ready bit** (control).
- Wastes CPU time (**busy waiting**) if the device is slow; fine if the device is very fast.

## Interrupts

### What happens

Instead of the CPU checking the device again and again, the device can **tell** the CPU when it's ready. That signal is an **interrupt**. Between interrupts, the CPU runs other programs.

Follow a key press from start to finish:

1. You press a key. The keyboard controller puts the key code in its data register and raises a signal on a wire into the CPU called the **interrupt-request line**.
2. After finishing **each instruction**, the CPU checks that wire. It sees the signal.
3. The CPU **saves** what it was doing: the program counter (the address of the next instruction) and the registers, so that the interrupted program can continue later exactly where it stopped.
4. Every kind of interrupt has a number. The CPU uses that number as an index into a table in memory called the **interrupt vector table**. Each entry holds the address of the code that handles that interrupt, the **interrupt handler** (also called the **ISR**, interrupt service routine). The CPU jumps to the keyboard's handler.
5. The handler reads the key code from the controller and stores it where the OS can use it.
6. The handler ends with a special **return-from-interrupt** instruction. The CPU restores the saved state and the interrupted program continues as if nothing had happened.

### More about interrupts

Real computers have extra **interrupt-controller** hardware that adds three things: it can **delay** interrupts while the CPU is doing something that must not be disturbed; it sends each interrupt to the right handler quickly; and it supports **priority levels**, so that an urgent interrupt can interrupt the handler of a less urgent one (**multilevel interrupts**).

There are two interrupt-request lines:
- The **non-maskable** line (**NMI**) is for serious hardware problems, such as a memory error. The CPU **can't ignore** it.
- The **maskable** line is used by normal devices. The CPU can **turn it off** (mask it) for a short time while it runs code that must not be interrupted.

Sometimes there are more devices than entries in the vector table. Then one entry points to a **list** of handlers, and the CPU calls them one by one until one of them recognizes the interrupt as coming from its device. This is **interrupt chaining**.

Interrupts aren't only for devices. The same mechanism is used for:
- **Exceptions:** errors caused by the running instruction itself, such as dividing by zero, a page fault (note 13), or touching memory that isn't allowed.
- **System calls:** a program deliberately runs a special instruction to ask the OS for a service (explained below). This is a **software interrupt**, also called a **trap**.
- **Timer interrupts:** a hardware timer interrupts the CPU at regular intervals so the OS can switch between processes (time slicing).

So there are two kinds: a **hardware interrupt** comes from a device, at any moment, unrelated to the instruction being run (**asynchronous**). A **software interrupt or trap** is caused by a particular instruction, so it always happens at the same point in the program (**synchronous**).

Interrupt handlers have to be quick, because while one runs, other interrupts may be held up. So Linux splits a handler into two parts. The **top half** runs immediately and does only the urgent minimum, such as acknowledging the device and grabbing the data. The **bottom half** does the rest of the work later, when it's convenient (Linux mechanisms for this are softirqs, tasklets and workqueues).

### Key points

- **Interrupt:** the device signals the CPU when it's ready, instead of the CPU polling.
- Steps: device raises the **interrupt-request line** → CPU checks it after each instruction → **saves state** (PC, registers) → looks up the **interrupt vector table** by interrupt number → runs the **ISR (interrupt handler)** → **return-from-interrupt** restores the state.
- **Interrupt controller:** defer interrupts, fast dispatch, **priority levels**.
- **NMI (non-maskable):** serious hardware errors; can't be ignored. **Maskable:** device interrupts; can be turned off briefly.
- **Interrupt chaining:** a vector entry points to a list of handlers.
- Also used for **exceptions** (divide by zero, page fault), **system calls** (trap), **timer** ticks.
- **Hardware interrupt** = from a device, asynchronous. **Software interrupt / trap** = from an instruction, synchronous.
- Linux: fast **top half**, deferred **bottom half** (softirqs, tasklets, workqueues).

## DMA (Direct Memory Access)

### What happens

Interrupts solve the busy-waiting problem, but there's still a cost for large transfers. Suppose the disk sends a 4 KB block one word at a time, with one interrupt for each word. The CPU has to stop, save its state, run the handler and copy one word, more than a thousand times for a single block. For a disk or a network card that moves megabytes, the CPU would spend all its time handling interrupts.

**DMA** moves the copying work to a separate piece of hardware, the **DMA controller**, which can read and write main memory by itself. Follow reading a 4 KB block from disk:

1. The CPU writes a short description of the job into memory, called a **DMA command block**: where to copy from (the device), where to copy to (an address in RAM), and how many bytes.
2. The CPU tells the DMA controller where that command block is, and then goes back to running other programs.
3. The DMA controller now takes control of the **memory bus** and copies the data from the device into RAM directly, **without the CPU**. It coordinates with the device using two signal wires: **DMA-request** (the device says "I have data") and **DMA-acknowledge** (the DMA controller says "OK, sending it to memory").
4. When the whole 4 KB has been copied, the DMA controller **interrupts the CPU once**, to say the job is finished.

So for the whole block, the CPU is involved only at the start (writing the command block) and at the end (one interrupt).

There's one small cost. While the DMA controller is using the memory bus, the CPU can't use it to reach main memory, so the CPU is occasionally held up for a moment. It can still work with data in its caches. This is called **cycle stealing**, because the DMA controller "steals" memory cycles from the CPU. It slows the CPU a little, but far less than handling every word itself.

DMA controllers can work in three modes:
- **Burst mode:** transfer the whole block in one go, holding the bus until it's done.
- **Cycle-stealing mode:** transfer one word, release the bus, take it again for the next word.
- **Transparent mode:** use the bus only when the CPU isn't using it, so the CPU is never delayed.

Some systems do DMA using virtual addresses instead of physical ones. This is **DVMA (direct virtual memory access)**.

### Comparing the three methods

| | Polling (programmed I/O) | Interrupt-driven I/O | DMA |
|---|---|---|---|
| CPU's work | Moves every byte, and busy-waits | Moves every byte, one interrupt per byte or word | Only starts the job and handles the end |
| Interrupts | None | One per unit of data | **One per block** |
| Best for | Very fast or very simple devices | Slow, character-at-a-time devices (keyboard) | Large transfers (disk, network) |

### Key points

- **DMA:** a **DMA controller** copies a whole block between a device and RAM **without the CPU**; the CPU is **interrupted once at the end**.
- CPU writes a **DMA command block** (source, destination, byte count). Handshake with **DMA-request** and **DMA-acknowledge**.
- **Cycle stealing:** the DMA controller briefly takes the memory bus from the CPU.
- Modes: **burst** (whole block at once), **cycle-stealing** (one word at a time), **transparent** (only when the bus is free).
- **DVMA:** DMA with virtual addresses.

## How applications see devices

### What happens

There are thousands of different devices, and the OS can't contain special code in every program for each one. So it groups devices into a few **types**, each with one **standard interface**. Programs use the standard interface, and the code that knows the details of a specific device lives in its **device driver**, a piece of the kernel written for that device.

- **Block devices** store data in fixed-size **blocks** and allow random access: you can read block 500 without reading blocks 0 to 499. Disks and SSDs are block devices. Commands: `read`, `write`, `seek`. A block device can also be memory-mapped.
- **Character devices** produce or accept data **one byte at a time**, as a stream, and you can't jump around in it. The keyboard, mouse, serial port and terminal are character devices. Commands: `get` (one character) and `put` (one character).
- **Network devices** are used through the **socket** interface: `socket`, `connect`, `send`, `receive`, and `select` to wait on several connections at once.

On Linux, `ls -l /dev` lists devices. The first letter of each line shows the type: **b** for a block device, **c** for a character device.

**Clocks and timers** are another kind of device. They give the current time, measure how much time has passed, and can be set to cause an interrupt at a given moment. The **programmable interval timer** generates interrupts at regular intervals; the OS uses them for time slicing and for regularly flushing buffers to disk.

Some devices need commands that don't fit any standard interface, such as ejecting a CD or changing a serial port's speed. On UNIX, the **`ioctl()`** system call is the "escape hatch": it passes any device-specific command straight to the driver.

### Blocking, non-blocking and asynchronous I/O

What should happen to a program while its I/O is in progress? There are three options.

**Blocking (synchronous) I/O.** The program calls `read()`, and the OS **suspends** it until the data has arrived. When `read()` returns, the data is there. This is the easiest to program, and it's the normal behavior of `read()`.

**Non-blocking I/O.** The call **returns immediately** with whatever data is available **right now**, which might be some bytes or nothing at all. The program can then go on with other work and try again later. A video player is an example: it must keep showing frames, so it checks the keyboard without waiting. `select()` and `poll()` let a program check many inputs at once to see which ones have data ready.

**Asynchronous I/O.** The call also returns immediately, but it asks for the **whole** transfer. The OS carries out the full I/O in the background, and **notifies** the program later, for example with a signal or a callback, when it's **completely** done. Examples: `aio_read()` on POSIX, overlapped I/O on Windows, and `io_uring` on Linux.

The difference between the last two: **non-blocking** gives you what's there **now** and leaves the rest to you; **asynchronous** promises the **complete** result and tells you when it's ready.

**Vectored I/O** (also called **scatter–gather**) lets one system call read into, or write from, **several buffers** at once: `readv()` and `writev()`. One system call instead of several saves time.

### Key points

| Device type | Access | Examples | Commands |
|---|---|---|---|
| **Block** | Fixed-size blocks, random access | Disks, SSDs | `read`, `write`, `seek` |
| **Character** | Byte by byte, as a stream | Keyboard, mouse, serial port | `get`, `put` |
| **Network** | Through **sockets** | Network cards | `socket`, `connect`, `send`, `receive`, `select` |

- `ls -l /dev`: **b** = block device, **c** = character device.
- **Programmable interval timer:** periodic interrupts for time slicing.
- **`ioctl()`:** send any device-specific command to a driver.
- **Blocking:** process suspended until the I/O is done (normal `read()`).
- **Non-blocking:** returns at once with what's available **now** (`select()`, `poll()`).
- **Asynchronous:** returns at once; the **full** I/O completes later and the process is notified (`aio_read()`, overlapped I/O, `io_uring`).
- **Vectored I/O (scatter–gather):** several buffers in one call (`readv()`, `writev()`).

## Services of the kernel I/O subsystem

### What happens

Between programs and device drivers, the kernel provides several services that all I/O uses.

**I/O scheduling.** Requests for a device wait in a queue, and the kernel reorders them to make better use of the device and keep things fair. Disk scheduling ([note 15](15-disk-scheduling.md)) is one example.

**Buffering.** A **buffer** is an area of memory that holds data while it's being moved between two devices, or between a device and a program. Buffers are needed for three reasons:
- **Speed mismatch.** Data arrives from a slow device, such as a modem, a little at a time, but the disk it's going to works fastest with big writes. The data collects in a buffer, and when the buffer is full, it's written to disk in one go.
- **Different transfer sizes.** A network sends a message in many small packets. They're collected in a buffer and put back together into the full message.
- **Copy semantics.** A program calls `write()` with its buffer and then immediately changes that buffer. Which version should end up on disk? The rule is that the version **at the moment of the call** is written. To guarantee that, the kernel copies the data into its own buffer during the `write()` call.

There are three ways to arrange buffers:
- **Single buffering:** one buffer. While the device fills it, the program must wait.
- **Double buffering:** two buffers. While the device fills one, the program empties the other, and then they swap. Neither side has to wait. Used for video and audio.
- **Circular (ring) buffering:** more than two buffers arranged in a ring. Useful when data arrives in bursts, as with keyboard input or network traffic.

**Caching.** A **cache** keeps a **copy** of data in faster storage, so it can be read again quickly. The difference from a buffer: a buffer may hold the **only** copy of some data while it's on its way somewhere; a cache always holds a **copy** of data that also exists somewhere else.

**Spooling.** A printer can only print one document at a time; if two programs sent their pages to it at once, the pages would get mixed up. So each program's output is written to a separate **file on disk** first, and a program called the **spooler** sends the files to the printer one by one. The disk acts as a big buffer for a device that **can't accept interleaved data streams**. SPOOL stands for Simultaneous Peripheral Operations On-Line.

**Device reservation.** Some devices can be given to one process for **exclusive** use, through allocate and deallocate calls. Care is needed, because processes waiting for each other's devices can deadlock.

**Error handling.** When an I/O operation fails, the kernel can **retry** it (for example, read the disk sector again), return an **error code** to the program (on UNIX, in the variable `errno`), and **log** the error.

**I/O protection.** All instructions that operate devices are **privileged**: a user program can't run them. It has to ask the kernel through a system call, and the kernel checks that the request is allowed. Memory-mapped device registers are protected by the normal memory protection.

The kernel also keeps **data structures** for all of this (the open-file table, device control tables, buffers), and handles **power management**: switching idle devices off and putting the CPU into sleep states, using a standard called **ACPI**.

### Key points

- **I/O scheduling:** reorder requests for efficiency and fairness.
- **Buffering** handles **speed mismatch**, **different transfer sizes** and **copy semantics**. **Single**, **double** (video, audio), **circular/ring** (keyboard, network) buffering.
- **Cache** = a copy of data that exists elsewhere. **Buffer** may hold the only copy of data in transit.
- **Spooling:** output queued on disk for a device that can't take interleaved streams (**printer**). SPOOL = Simultaneous Peripheral Operations On-Line.
- **Device reservation** (watch for deadlock), **error handling** (retry, `errno`, log), **I/O protection** (I/O instructions are privileged), **power management** (ACPI).

## The life of one I/O request

### What happens

Put everything together and follow a program reading a file with a blocking `read()`:

1. The program calls `read()` on a file it has opened. This is a system call, so the CPU switches into the kernel.
2. The kernel checks the arguments. Then it checks whether the requested data is already in memory, in the **buffer cache**. If it is, it copies it to the program and returns at once, and nothing below happens.
3. If not, a real disk read is needed. The kernel moves the process from the **ready queue** to the disk's **wait queue**, so the CPU can run other processes meanwhile.
4. The kernel passes the request to the disk's **device driver**. The driver sets aside a buffer in the kernel and sends the commands to the **device controller**.
5. The controller operates the disk, using **DMA** to copy the block into memory.
6. When the transfer is complete, the controller raises an **interrupt**.
7. The **interrupt handler** runs, records that the data has arrived, and signals the driver.
8. The driver tells the kernel the request is done. The kernel copies the data into the program's memory and moves the process back to the **ready queue**.
9. When the scheduler next picks this process, it carries on as if `read()` had just returned with the data.

### The layers of I/O software

The same journey, seen as layers from the program down to the hardware:

1. **User-level I/O software:** libraries such as `printf` and `scanf` (with their own buffering in stdio), and programs such as the print spooler.
2. **Device-independent OS software:** the parts of the kernel that are the same for every device: naming devices, protection, blocking, buffering, allocating devices, reporting errors.
3. **Device drivers:** code specific to one device, turning general requests into commands for its controller.
4. **Interrupt handlers.**
5. **Hardware:** controllers and devices.

### Key points

- Blocking `read()`: system call → check the **buffer cache** → process to the device **wait queue** → **driver** → **controller** (DMA) → **interrupt** → handler → driver → kernel copies data, process to the **ready queue** → continues.
- I/O software layers, top to bottom: **user-level I/O software** → **device-independent OS software** → **device drivers** → **interrupt handlers** → **hardware**.

## System calls

### What happens

A user program runs in **user mode**, where the CPU won't let it run privileged instructions: it can't talk to devices, change page tables or touch other processes' memory. But programs need those things done all the time: reading a file, creating a process, sending data over the network. A **system call** is how a program **asks the kernel** to do something on its behalf.

Programmers rarely make system calls directly. They call functions from an **API** (application programming interface), which makes the system calls for them. The main APIs are the **POSIX API** (UNIX, Linux, macOS), the **Windows API** (Win32) and the **Java API**. On Linux, the C library (**libc**) provides the **system-call interface**: the functions that actually make the calls.

For example, `printf()` and `fopen()` are **library functions**, not system calls. `printf()` formats your text and then calls the `write()` system call to send it to the screen. `fopen()` calls the `open()` system call.

Follow a program calling `read()` on Linux (x86-64):

1. The program calls the `read()` function in the C library.
2. Every system call has a **number**. The library puts the number for `read` into a register, and puts the arguments (which file, where to put the data, how many bytes) into other registers.
3. The library runs a special **trap instruction**: `syscall` on x86-64 (older 32-bit Linux used `int 0x80`).
4. The trap switches the CPU from **user mode to kernel mode** and jumps to the kernel's system-call handler.
5. The handler uses the system-call number as an index into a **table** of kernel functions, and runs the function for `read`.
6. When it's done, the result (for `read`, the number of bytes read, or an error code) is put in a register.
7. The CPU switches back to **user mode**, and the library function returns the result to the program.

There are three ways to pass arguments to the kernel:
1. In **registers**. The simplest and fastest, but there are only a few registers. Linux on x86-64 does this.
2. In a **block (table) in memory**, with the address of the block passed in a register. Works for any number of arguments.
3. **Pushed onto the stack** by the program and popped off by the kernel.

On Linux, the `strace` command shows every system call a program makes, which is useful for seeing what a program is really doing.

### The six categories

| Category | UNIX/POSIX | Windows |
|---|---|---|
| Process control | `fork`, `exec`, `exit`, `wait` | `CreateProcess`, `ExitProcess`, `WaitForSingleObject` |
| File management | **`open`, `read`, `write`, `close`**, `lseek` | `CreateFile`, `ReadFile`, `WriteFile`, `CloseHandle` |
| Device management | `ioctl`, `read`, `write` | `DeviceIoControl` |
| Information maintenance | `getpid`, `alarm`, `time` | `GetCurrentProcessID` |
| Communication | `pipe`, `socket`, `shmget`, `mmap` | `CreatePipe`, `MapViewOfFile` |
| Protection | `chmod`, `chown`, `umask` | `SetFileSecurity` |

### Copying a file with system calls

`open()` returns a **file descriptor**, a small number. Every process starts with three already open: **0** is standard input (the keyboard), **1** is standard output (the screen) and **2** is standard error.

To copy a file, a program:
1. Calls `open()` on the source file, and gets a file descriptor for it.
2. Calls `open()` (or `creat()`) to create the destination file, and gets a second file descriptor.
3. In a loop: `read()` a chunk from the source into a buffer, then `write()` that chunk to the destination. Repeat until `read()` returns 0, which means the end of the file.
4. Calls `close()` on both files.

### Key points

- **System call** = how a user program asks the kernel for a service. Causes a **trap**: **user mode → kernel mode**.
- Usually called through an **API**: **POSIX**, **Windows API (Win32)**, **Java API**. **libc** provides the system-call interface.
- `printf()`, `fopen()` are **library functions** that call `write()`, `open()`.
- Each system call has a **number**, used as an index into a **table**.
- Trap instruction: `syscall` (x86-64), `int 0x80` (old Linux).
- Passing arguments: **registers**, a **block in memory** (address in a register), or the **stack**.
- **Six categories:** process control, file management, device management, information maintenance, communication, protection.
- File descriptors: **0 = stdin, 1 = stdout, 2 = stderr**. Copy: open, open/creat, read/write loop, close.
- `strace` shows a program's system calls.

## I/O performance

### What happens

I/O is one of the biggest factors in how fast a system feels. Every I/O operation costs CPU time in several ways: context switches when processes block and wake up, copying data between the kernel and programs, and running interrupt handlers. Ways to reduce the cost:

- Reduce the number of **context switches**.
- Reduce how many times data is **copied** in memory.
- Reduce the number of **interrupts**: use large transfers, smart controllers, and polling when a device is almost always busy anyway.
- Use **DMA** so the CPU doesn't move data itself.
- Move work into **hardware**, such as controllers that do more by themselves.
- **Balance** the CPU, memory, bus and I/O, since the slowest one limits the whole system.

### Key points

- I/O costs CPU time through context switches, data copying and interrupt handling.
- Improve by: fewer context switches, fewer copies, fewer interrupts (large transfers, smart controllers, polling when busy), DMA, more work in hardware, balanced components.

## Multiprocessor systems

### What happens

A system with more than one processor can connect them in two ways.

In a **tightly coupled** system, all the processors **share one main memory**, and usually one bus and clock, and a single copy of the OS runs across all of them. They communicate simply by reading and writing the shared memory, which is fast. Multicore CPUs and **SMP** systems are tightly coupled. The limit is that adding more and more processors makes the shared memory and bus a bottleneck.

In a **loosely coupled** system, each processor (each **node**) has its **own private memory**, and usually its own OS. They communicate by **sending messages over a network**. Distributed systems and clusters are loosely coupled. They can grow to very many nodes, but communication is slower.

Two more terms:
- **SMP (symmetric multiprocessing):** all processors are equal and share the OS's work. **AMP (asymmetric multiprocessing):** one **master** processor runs the OS and gives work to the others (the slaves).
- **UMA (uniform memory access):** every processor reaches all memory equally fast. **NUMA (non-uniform memory access):** each processor has memory close to it that's fast to reach, and memory belonging to other processors that's slower.

### Key points

| Tightly coupled | Loosely coupled |
|---|---|
| **Shared main memory**, bus, clock; one OS | **Private memory** per node, own OS |
| Communicate through shared memory | Communicate by **message passing over a network** |
| SMP, multicore | Distributed systems, clusters |
| Fast, limited scalability | Scales well, slower communication |

- **SMP** = all CPUs equal. **AMP** = master–slave.
- **UMA** = equal memory access time. **NUMA** = local memory faster than remote.

## System logs

### What happens

When something goes wrong, such as a device that won't work, a service that crashes or someone trying to break in, the first place to look is the system **logs**: files where the OS and services record what happened.

On Linux, logs are kept in the directory **`/var/log/`**:
- The general system log is **`/var/log/syslog`** on Debian and Ubuntu, and **`/var/log/messages`** on Red Hat (RHEL) systems.
- Logins, `sudo` use and SSH login failures are recorded in **`/var/log/auth.log`** on Debian/Ubuntu and **`/var/log/secure`** on RHEL.
- The **`dmesg`** command shows the kernel's own messages, kept in memory in the **kernel ring buffer**: what happened during boot, drivers being loaded, hardware errors.
- On systems using systemd, **`journalctl`** reads the systemd journal. `journalctl -u nginx` shows only the logs of the `nginx` service, and `journalctl -f` keeps showing new messages as they arrive.
- **`last`** lists recent successful logins; **`lastb`** lists failed login attempts.

On Windows, logs are viewed with the **Event Viewer** (`eventvwr.msc`). The three main logs are **Application**, **Security** (including logon events) and **System**.

### Key points

| Where | What |
|---|---|
| `/var/log/` | Linux log directory |
| `/var/log/syslog` (Debian/Ubuntu), `/var/log/messages` (RHEL) | General system log |
| `/var/log/auth.log` (Debian) / `/var/log/secure` (RHEL) | Logins, sudo, SSH failures |
| `dmesg` | Kernel ring buffer: boot, drivers, hardware |
| `journalctl` | systemd journal (`-u nginx`, `-f` to follow) |
| `last`, `lastb` | Successful / failed logins |
| Windows **Event Viewer** (`eventvwr.msc`) | Application, Security, System logs |

## Revision sheet

| Term | Remember |
|---|---|
| Polling (programmed I/O) | CPU repeatedly checks device status → **busy waiting** wastes CPU |
| Interrupt-driven I/O | Device signals the CPU; CPU saves state, runs the ISR found in the **interrupt vector table**, then resumes |
| **DMA** | DMA controller moves a **block** without the CPU; CPU interrupted **once at the end**; cycle stealing |
| Trap / exception | Software interrupt from an instruction (system call, divide by zero, page fault) |
| Maskable vs non-maskable | NMI can't be disabled (hardware failure) |
| Port-mapped vs memory-mapped I/O | Separate I/O addresses + `in`/`out` vs device registers at memory addresses |
| Block / character / network device | Disks (`b`) / keyboard (`c`) / sockets |
| Blocking / non-blocking / async | Wait / return what's there now / return at once, notified when the full I/O is done |
| Spooling | Output queued on disk for a slow device — **printer** |
| Buffering / caching | Smooth speed or size mismatch, copy semantics / keep a copy in faster storage |
| System call | User program asks the kernel; trap, **user mode → kernel mode**; 6 categories |
| File descriptors | 0 stdin, 1 stdout, 2 stderr; `printf`, `fopen` are library functions |
| Tightly vs loosely coupled | Shared memory, one OS / private memory, message passing |
| Logs | `/var/log/syslog`, `auth.log`/`secure`, `dmesg`, `journalctl`, `last`/`lastb`; Windows Event Viewer |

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
