# 02. Boot Process

## Age bujho

RAM power off e khali hoye jay. Tahole computer on korle CPU prothom instruction pay koi theke? **Motherboard er flash chip** theke. Er bhitore firmware (BIOS ba UEFI) thake, jeta power chara-o muche jay na. CPU on hoyei ekta fixed address e jay (**reset vector**), ar oi address firmware er chip e point kore.

1. **POST (Power-On Self-Test):** firmware age check kore RAM, keyboard, display thik ache kina. Problem thakle **beep** dey, boot thamiye dey.
2. **Boot order:** firmware dekhe kon device e OS khujbe: SSD, USB, network (PXE), DVD. Order ta BIOS/UEFI setup e set kora (Del/F2). Je device e bootloader pay, sheta theke chalay.
3. **Bootloader** (GRUB, Windows Boot Manager): disk er shurute thake. Se filesystem bojhe, jane kernel file ta kon partition e, kon folder e. Dui OS thakle konta chalabe tar menu dekhay.
4. **Kernel RAM e load hoy:** bootloader kernel ke RAM e ene chalu kore. Kernel driver chalu kore, root filesystem mount kore.
5. **systemd (PID 1):** kernel prothom user process chalay, systemd (ba purono init). Systemd baki shob service (network, display, login screen) chalu kore. Tarpor login.

### Step eto keno?

Protita step porer step ke **khuje load korar moto jotutuku dorkar, shudhu totutuku** jane:

```
Firmware   → shudhu disk er prothom jayga porte jane
Bootloader → filesystem bojhe, kernel kothay ache jane
Kernel     → puro hardware chalay, PID 1 chalu kore
systemd    → jane kon kon service chalate hobe
```

- Firmware er chip chhoto. Se Linux er filesystem (ext4) bojhe na, tai `/boot/vmlinuz` file khuje pay na. Tai majhe bootloader lage.
- BIOS aro limited: shudhu MBR er prothom 512 byte sector pore, jar moddhe boot code er jayga matro **446 byte**. Puro GRUB dhore na, tai oi chhoto code age GRUB er baki onsho load kore.
- UEFI te jhamela kom: UEFI FAT32 partition (**ESP**) bojhe, tai shorasori bootloader file load korte pare.

Chhoto jinish ektu boro jinish ke chalay, se aro boro ke: eta-i **bootstrapping**, "boot" shobdo eikhan theke.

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
