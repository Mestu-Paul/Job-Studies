# 20. Windows Commands and Shortcuts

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

## Self-check (without looking)

- [ ] Which command clears the DNS cache?
- [ ] How do you find which process is using port 8080?
- [ ] What does Win + P do?

## Practice

- [ ] MCQ: [set 4](../mcq-04.md) question 24–30

---

[← Linux Commands](19-linux-commands.md) · [Index](../README.md) · [Protection and Security →](21-protection-security.md)
