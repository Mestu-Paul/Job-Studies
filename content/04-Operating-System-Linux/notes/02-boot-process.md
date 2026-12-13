# 02. Boot Process

## Age bujho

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

## Na dekhe bolo

- [ ] Name the 7 steps from power button to login, and say who loads whom.
- [ ] MBR ar GPT er difference?
- [ ] PXE ki, kon duita protocol use kore?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 5–12

---

[← OS Basics ar Kernel](01-os-basics.md) · [Index](../README.md) · [Process, State, PCB →](03-process.md)
