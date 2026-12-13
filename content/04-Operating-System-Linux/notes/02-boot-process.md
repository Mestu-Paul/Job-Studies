# 02. Boot Process

## Age bujho

RAM power off e khali hoye jay. Tahole computer on korle prothom instruction koi theke ashe? **Motherboard er flash chip (BIOS/UEFI)** theke, karon oita power chara-o thake.

1. **POST:** RAM, keyboard thik ache kina check.
2. **Boot order:** kon disk e OS khujbe.
3. **Bootloader** (GRUB): kernel ta kothay jane.
4. **Kernel** RAM e load hoy.
5. **systemd (PID 1):** prothom process, baki shob ke she chalu kore.

Step ta keno eto? Protita step porer ta ke khuje pawar moto **ektu beshi** jane. Firmware chhoto, she pura Linux filesystem bojhe na, tai majhe bootloader lage.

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

- [ ] Power button theke login porjonto 5 ta step bolo.
- [ ] MBR ar GPT er difference?
- [ ] PXE ki, kon duita protocol use kore?

## Practice

- [ ] MCQ: [set 1](../mcq-01.md) question 5–12

---

[← OS Basics ar Kernel](01-os-basics.md) · [Index](../README.md) · [Process, State, PCB →](03-process.md)
