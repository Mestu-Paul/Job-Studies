# 02. Boot Process

## Understand first

RAM is empty at power-on, so the first instruction cannot come from RAM. It comes from the **firmware on the motherboard's flash chip**, which keeps its contents without power.

**The chain in one line:** firmware finds the bootloader → bootloader finds the kernel and loads it into RAM → kernel starts systemd.

```
 1. Power on
      ↓  CPU jumps to the reset vector
 2. Firmware (BIOS/UEFI)      flash chip on motherboard
      ↓
 3. POST                      checks RAM, keyboard, display
      ↓
 4. Boot order                finds a device that has a bootloader
      ↓
 5. Bootloader (GRUB)         start of disk: MBR / ESP
      ↓  loads kernel into RAM
 6. Kernel                    RAM
      ↓  starts PID 1
 7. systemd (PID 1)           starts services → login
```

| # | Step | Lives in | What it does | Hands off to |
|---|---|---|---|---|
| 1 | **Power on** | Power button, power supply | CPU resets. RAM is completely empty. | CPU jumps to a fixed address, the **reset vector** |
| 2 | **Firmware (BIOS/UEFI)** | **Flash chip (ROM/EEPROM)** on the motherboard. Settings in battery-backed CMOS / NVRAM | The reset vector points into this chip, so the first code the CPU runs is the firmware | POST |
| 3 | **POST** | Inside the firmware | Power-On Self-Test: checks RAM, keyboard, display | Boot order, if everything passes |
| 4 | **Boot order** | Firmware; set in BIOS/UEFI setup (Del / F2) | Tries devices in order: SSD, USB, network (PXE), DVD. BIOS reads the **MBR** (sector 0). UEFI reads the **ESP** (FAT32 partition) | The first device that has a bootloader |
| 5 | **Bootloader** (GRUB2, Windows Boot Manager) | Start of the disk: MBR / ESP | Understands the filesystem, finds the kernel file (`/boot/vmlinuz`), **loads it into RAM**. Shows a menu when dual-booting | Kernel |
| 6 | **Kernel** | RAM | Starts drivers, mounts the root filesystem, takes control of the hardware | First user process, PID 1 |
| 7 | **systemd (PID 1)** | User space, RAM | First user process (called **init** on older systems). Starts every service: network, display, login | Login screen. Boot done |

### Exam traps

- **Firmware:** BIOS/UEFI lives in **ROM/flash**, not on the hard disk and not in RAM.
- **POST:** on a fault it gives **beep codes** and the boot stops there.
- **Boot order:** firmware looks for a **bootloader**, not for the OS or a filesystem. "No bootable device" after adding a disk → the boot order points at a disk with no bootloader.
- **Bootloader:** it is the bootloader, not the kernel, that loads the kernel into RAM.
- **PIDs:** PID 1 = systemd/init; if it dies, the kernel panics. PID 0 (idle/swapper) and PID 2 (kthreadd) belong to the kernel, not user space.

### Why so many steps?

Each step knows **just enough to find and load the next one**:

| Stage | Knows |
|---|---|
| Firmware | How to read the first sector / ESP of a device |
| Bootloader | The filesystem, and where the kernel file is |
| Kernel | All the hardware; how to start PID 1 |
| systemd | Which services to start |

- Firmware is small and **cannot read ext4**, so it cannot find `/boot/vmlinuz` itself. The bootloader sits in between for this reason.
- BIOS is even more limited: it reads only the 512-byte MBR, which has just **446 bytes** for boot code. Full GRUB does not fit, so that tiny code loads the rest of GRUB first.
- UEFI understands the **FAT32 ESP**, so it can load the bootloader file directly.

A small program loads a bigger one, which loads a bigger one: this is **bootstrapping**, where the word "boot" comes from.

## Terms explained

Read these once properly. The short table in the Revision sheet below is for quick recall after you understand them.

### BIOS and UEFI

Both are **firmware**: software stored on a chip soldered to the motherboard, not on the disk. Because the chip is flash memory (older boards: ROM / EEPROM), its contents survive power-off. That is why the CPU can run it the moment power comes on.

- **BIOS** (Basic Input/Output System) is the old kind, from the 1980s. It runs in 16-bit mode, normally boots from **MBR** disks, and its setup screen is text-only, keyboard-driven.
- **UEFI** (Unified Extensible Firmware Interface) replaced it. It runs in 32/64-bit mode, boots from **GPT** disks (so disks larger than 2 TB work), boots faster, can have a graphical setup with mouse support, and supports **Secure Boot**.

Settings such as date/time and boot order are not stored in the firmware code itself:

- On BIOS machines they live in **CMOS**, a tiny memory chip kept alive by the coin battery on the motherboard. If that battery dies, the clock and settings reset every time you unplug the PC.
- On UEFI machines they live in **NVRAM** (non-volatile RAM), which keeps data without a battery.

> Exam: "Where is BIOS stored?" → ROM / flash on the motherboard. Not hard disk, not RAM.

### POST (Power-On Self-Test)

The first job the firmware does. Before trying to load anything, it checks that the basic hardware works: CPU, RAM, keyboard, graphics card. If RAM is missing or broken, there is no point loading an OS.

When something fails, the screen may not work yet, so the firmware reports with **beep codes**: patterns of short and long beeps that mean "RAM error", "no video", and so on. The boot stops there.

> Exam: POST is done by the firmware (BIOS/UEFI), not by the OS.

### Bootstrap loader (bootstrap program)

Textbooks (Galvin) call the very first program the computer runs the **bootstrap program**. It is stored in firmware (ROM), and its job is to start the chain: initialise the hardware, then find and load the next loader from disk.

Do not confuse the two names:
- **Bootstrap program / loader** = in firmware (ROM), runs first.
- **Bootloader** (GRUB, Windows Boot Manager) = on the disk, loads the kernel.

> Exam: "The bootstrap program is stored in?" → ROM / firmware.

### MBR (Master Boot Record)

On a disk, the smallest unit you can read is a **sector**, traditionally 512 bytes. The MBR is **sector 0**, the very first sector of the disk. A BIOS reads exactly this sector and runs the code inside it.

Its 512 bytes are split into three parts:

```
| 446 bytes boot code | 64 bytes partition table | 2 bytes signature |
                        = 4 entries × 16 bytes      0x55AA
```

- **Boot code (446 B):** a tiny program that loads the real bootloader. Too small for full GRUB, so it loads GRUB in stages.
- **Partition table (64 B):** describes how the disk is divided into partitions (like C: and D:). Each partition needs one 16-byte entry, and there is room for only 4. So MBR allows **max 4 primary partitions**. (To get more, one of the four becomes an "extended" partition that holds logical partitions inside it.)
- **Signature (2 B):** the value `0x55AA` at the end. The BIOS checks it to confirm "this is a valid boot sector".

Size limit: MBR stores sector numbers in 32 bits. 2³² sectors × 512 bytes = **2 TB**, so MBR cannot use a disk larger than about 2 TB.

### GPT (GUID Partition Table)

The modern replacement for MBR, used together with UEFI.

- Each partition gets a unique ID (GUID, a 128-bit number).
- Uses 64-bit sector numbers, so disk size is practically unlimited (well beyond 2 TB).
- Room for **128 partitions** by default (Windows), no primary/extended trick needed.
- Keeps a **backup copy** of the partition table at the end of the disk. If the header at the start is damaged, the disk can be recovered from the backup. MBR has no backup.
- Sector 0 still holds a "protective MBR", so old tools see the disk as full and do not overwrite it by mistake.

| | MBR | GPT |
|---|---|---|
| Normally used with | BIOS | UEFI |
| Max disk size | ~2 TB | Practically unlimited |
| Max partitions | 4 primary | 128 (Windows default) |
| Backup of partition table | No | Yes, at end of disk |

### Secure Boot

A UEFI feature against malware that runs **before** the OS (a "bootkit"). Antivirus inside Windows cannot see something that started before Windows.

With Secure Boot on, UEFI checks the **digital signature** of the bootloader before running it. Only bootloaders signed by a trusted key (for example Microsoft's) are allowed. A modified or unsigned bootloader is refused.

> Exam: Secure Boot is a UEFI feature, not a BIOS one.

### PXE (Preboot eXecution Environment)

Booting **over the network** instead of from a local disk. Used in offices and labs to install an OS on many PCs at once, or to run diskless computers.

How it works, step by step:
1. The network card (NIC) has PXE support built into its firmware.
2. It sends a **DHCP** request. The DHCP server gives it an IP address and tells it which boot server and boot file to use.
3. It downloads the boot file from that server using **TFTP** (Trivial File Transfer Protocol, a very simple, small file transfer protocol).
4. That file is a bootloader, and booting continues as normal.

> Exam: PXE uses **DHCP** (to get an IP) + **TFTP** (to download the boot file).

### Boot order

The list in BIOS/UEFI setup that says which devices to try first: for example USB → SSD → network. The firmware tries each one and boots from the first that has a bootloader. You change it in setup (Del / F2), or pick a device for one boot only from the boot menu (F12 / F10 / Esc, depends on the brand).

Classic problem: you add a new, empty disk, and the PC says "No bootable device". The boot order now points at the new disk, which has no bootloader. Fix the order so the OS disk is first.

### Cold boot vs warm boot

- **Cold boot (hard boot):** starting from power off, by pressing the power button. The full sequence runs, including the full POST.
- **Warm boot (soft boot):** restarting without cutting power: the Restart option, or Ctrl+Alt+Del. Older systems skipped part of POST on a warm boot, so it was faster.

### Linux PIDs at boot

Every running process has a number, its **PID** (process ID).

- **PID 0:** the idle / swapper task, inside the kernel. It runs when the CPU has nothing else to do.
- **PID 1:** **systemd** (on older systems **init**). The first user-space process, started by the kernel. Every other user process descends from it. If PID 1 dies, the kernel panics.
- **PID 2:** **kthreadd**, the kernel process that creates all other kernel threads.

## Revision sheet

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

## Self-check (without looking)

- [ ] Name the 7 steps from power button to login, and say who loads whom.
- [ ] What is the difference between MBR and GPT?
- [ ] What is PXE, and which two protocols does it use?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 5–12

---

[← OS Basics and Kernel](01-os-basics.md) · [Index](../README.md) · [Process, State, PCB →](03-process.md)
