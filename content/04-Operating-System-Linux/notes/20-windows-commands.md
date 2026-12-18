# 20. Windows Commands and Shortcuts

Each topic has two parts. **What happens** explains the commands in full sentences, usually by following one small task from start to finish. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end has everything in two tables.

All the commands below are typed in the **Command Prompt** (`cmd`), which you can open by pressing **Win + R**, typing `cmd` and pressing Enter. Most of them also work in PowerShell. Commands that change the system need the prompt to be opened **as Administrator**.

## Checking the network

### What happens

Suppose a PC can't open any websites. A typical way to find the problem is to go through these commands in order.

**1. Does the PC have a correct IP address?** `ipconfig` shows each network adapter's IP address, subnet mask and default gateway. `ipconfig /all` shows much more: the adapter's **MAC address**, whether the address came from **DHCP**, and which **DNS servers** the PC uses. If the IP address starts with 169.254, the PC didn't get an address from the DHCP server. Then `ipconfig /release` gives up the current DHCP address, and `ipconfig /renew` asks the DHCP server for a new one.

**2. Can the PC reach other machines?** `ping 8.8.8.8` sends small test packets (**ICMP echo requests**) to that address and shows whether replies come back and how long they take. By default Windows sends 4. `ping -t host` keeps pinging until you press Ctrl+C, and `ping -n 10 host` sends exactly 10.

**3. Where does the path break?** `tracert 8.8.8.8` lists every router (**hop**) the packets pass through on the way to the destination, so you can see where they stop. It's the Windows version of Linux's `traceroute`. `pathping` combines `tracert` with packet-loss statistics for each hop.

**4. Is DNS working?** If `ping 8.8.8.8` works but websites by name don't, the problem is probably name resolution. `nslookup google.com` asks the DNS server for the name's IP address. Windows also keeps a **cache** of recent DNS answers. `ipconfig /displaydns` shows that cache, and **`ipconfig /flushdns`** **clears** it, which fixes problems caused by old, wrong answers stuck in the cache.

**Seeing connections and ports.** `netstat -ano` lists every network connection and every port the PC is **listening** on:
- `-a` shows **all** connections and listening ports.
- `-n` shows addresses and ports as **numbers** instead of names, which is faster.
- `-o` shows the **PID** (process ID) that owns each connection.

So to find which program is using port 8080, run `netstat -ano`, find the line with `:8080`, read its PID, and look that PID up in `tasklist` (next section). Other options: `-b` shows the program's name directly (needs Administrator), `-r` shows the routing table, `-s` shows statistics per protocol and `-e` shows Ethernet statistics.

**NetBIOS.** `nbtstat` shows statistics and name tables for **NetBIOS over TCP/IP**, an older Windows naming system:
- `nbtstat -a name` shows the name table of a remote computer by its **name**; `nbtstat -A IP` does the same by its **IP address** (capital A).
- `-n` shows the local computer's NetBIOS names.
- `-c` shows the name cache.
- `-R` empties the cache and reloads it.

**Other network commands:**
- `arp -a` shows the **ARP cache**: which MAC address belongs to each IP address on the local network.
- `route print` shows the **routing table**.
- `getmac` shows the PC's MAC addresses.

### Key points

- `ipconfig` / `ipconfig /all` (MAC, DHCP, DNS servers); `/release`, `/renew` (DHCP lease).
- **`ipconfig /flushdns`** clears the DNS cache; `/displaydns` shows it.
- `ping` (ICMP echo; `-t` continuous, `-n 10` count). **`tracert`** = route hops (Linux `traceroute`); `pathping` = tracert + loss.
- `nslookup name` = query DNS.
- **`netstat -ano`** = all connections and listening ports, numeric, with **PID**. `-b` program name, `-r` routes, `-s` per-protocol stats, `-e` Ethernet stats.
- `nbtstat` = **NetBIOS over TCP/IP**: `-a name`, `-A IP`, `-n` local, `-c` cache, `-R` purge and reload.
- `arp -a` ARP cache; `route print` routing table; `getmac` MAC addresses.

## Processes, disks and system information

### What happens

**Processes.** `tasklist` lists the running processes with their PIDs, like `ps` on Linux. To end one, use `taskkill`: `taskkill /PID 1234 /F` ends process 1234, and `taskkill /IM notepad.exe /F` ends it by its program (**image**) name. `/F` means **force**: end it even if it doesn't want to close.

**Disk problems.** **`chkdsk C: /f`** (check disk) checks drive C: and **fixes file-system errors** (note 16). Adding `/r` also scans for **bad sectors** and recovers the readable data from them. If the drive is in use, Windows offers to run the check at the next restart. **`sfc /scannow`** (System File Checker) checks Windows' protected system files and **repairs** any that are damaged or have been replaced. `diskpart` is a tool for creating and deleting partitions, and `format` creates a file system on a drive.

**System information:**
- `systeminfo` shows detailed information about the PC: Windows version, installed updates, memory, network adapters.
- `hostname` shows the PC's name; `whoami` shows the current user; `winver` opens a window with the Windows version.

**Group Policy.** In an organization, administrators control settings on many PCs at once with **Group Policy**. `gpupdate /force` makes the PC fetch and apply the latest policies right away. `gpresult /r` shows which policies currently apply.

**Network drives and users.** `net use Z: \\server\share` connects the shared folder `share` on `server` as drive Z:. `net user` lists the user accounts on the PC, and can also add or change them.

**Shutting down.** `shutdown /s /t 0` shuts down (`/s`) after a delay of 0 seconds (`/t 0`), meaning right away. `shutdown /r` restarts.

**Remote Desktop.** `mstsc` opens the Remote Desktop client, which shows and controls another Windows PC's desktop over the network using **RDP**, on **TCP port 3389**.

### Key points

- `tasklist` (like `ps`); `taskkill /PID 1234 /F`, `taskkill /IM app.exe /F` (`/F` = force).
- **`chkdsk C: /f`** = check and fix file-system errors; `/r` also finds bad sectors.
- **`sfc /scannow`** = repair protected system files.
- `diskpart` (partitions), `format`.
- `systeminfo`, `hostname`, `whoami`, `winver`.
- `gpupdate /force` (refresh Group Policy), `gpresult /r` (show applied policies).
- `net use Z: \\server\share` (map a drive), `net user` (user accounts).
- `shutdown /s /t 0` (shut down now), `shutdown /r` (restart).
- `mstsc` = Remote Desktop, **RDP, TCP 3389**.

## Working with files

### What happens

The Windows file commands do the same jobs as the Linux ones in note 19, under different names:

- `dir` lists the files in a directory (Linux `ls`).
- `cd` changes directory, same as Linux.
- `copy` copies files. `xcopy` also copies whole directory trees. `robocopy` ("robust copy") is the most powerful: it can mirror directories, resume after interruptions and copy only changed files, much like `rsync`.
- `del` deletes files (Linux `rm`). `ren` renames them (Linux `mv`).
- `md` makes a directory and `rd` removes one (Linux `mkdir`, `rmdir`).
- `type file` prints a text file (Linux `cat`). `cls` clears the screen (Linux `clear`).
- `attrib +h file` marks a file as **hidden** (`-h` removes the mark). Other attributes are `r` read-only, `s` system and `a` archive.

### Key points

- `dir` (ls), `cd`, `copy`, `xcopy`, `robocopy`, `del` (rm), `ren` (rename), `md` / `rd` (mkdir / rmdir), `type` (cat), `cls` (clear), `attrib +h` (hide).

## Graphical admin tools

### What happens

Many Windows administration tools are graphical, but you can open each one quickly by typing its name in the Run box (**Win + R**):

- `msconfig`: System Configuration, for boot options and startup services.
- `regedit`: Registry Editor. The registry is the database where Windows and programs keep their settings.
- `services.msc`: Services, to start, stop and configure background services (the Windows version of `systemctl`).
- `devmgmt.msc`: Device Manager, to see hardware and update or roll back drivers.
- `diskmgmt.msc`: Disk Management, to manage partitions and drive letters.
- `eventvwr.msc`: Event Viewer, to read the system logs (note 17).
- `compmgmt.msc`: Computer Management, which brings several of these tools together in one window.
- `perfmon`: Performance Monitor, for detailed performance graphs. `resmon`: Resource Monitor, showing live CPU, memory, disk and network use per process.
- `msinfo32`: System Information, with full hardware and software details.

### Key points

| Run command | Opens |
|---|---|
| `msconfig` | System Configuration (boot, startup) |
| `regedit` | Registry Editor |
| `services.msc` | Services |
| `devmgmt.msc` | Device Manager |
| `diskmgmt.msc` | Disk Management |
| `eventvwr.msc` | Event Viewer |
| `compmgmt.msc` | Computer Management |
| `perfmon` / `resmon` | Performance Monitor / Resource Monitor |
| `msinfo32` | System Information |

## Keyboard shortcuts

### What happens

Exams like to ask what a particular shortcut does. A few need some explanation.

**Win + P** opens the **Project** menu, which decides how the PC uses a second screen or projector. It offers four choices: **PC screen only**, **Duplicate** (the same picture on both screens), **Extend** (one big desktop stretched over both screens) and **Second screen only**.

**Ctrl + Shift + N** depends on where you press it, and that's the trap. In **File Explorer** it creates a **new folder**. In **Chrome or Edge** it opens a **private window** (Incognito in Chrome, InPrivate in Edge). Read the question carefully to see which program it's about.

**Ctrl + Shift + Esc** opens **Task Manager** directly. **Ctrl + Alt + Del** opens a security screen with several options (lock, switch user, sign out, Task Manager), so it doesn't open Task Manager straight away.

**Shift + Delete** deletes a file **permanently**, skipping the Recycle Bin. Plain Delete moves it to the Recycle Bin, from which it can be restored.

**Win + X** opens the **power-user menu** (also called the Quick Link menu), a list of shortcuts to admin tools such as Device Manager, Disk Management and Terminal.

The rest are straightforward: **Win + E** opens File Explorer, **Win + D** shows or hides the desktop, **Win + L** locks the PC, **Win + R** opens the Run box, **Win + I** opens Settings, **Win + Tab** opens Task View (all open windows and virtual desktops), **Win + V** shows the clipboard history, and **Win + Shift + S** takes a screenshot of part of the screen. **Alt + Tab** switches between windows, **Alt + F4** closes the current window, and **F2** renames the selected file.

### Key points

| Shortcut | Action |
|---|---|
| **Win + P** | **Project / display mode**: PC screen only, Duplicate, Extend, Second screen only |
| **Ctrl + Shift + N** | **New folder** in File Explorer (in Chrome/Edge: private window — trap) |
| Win + E | File Explorer |
| Win + D | Show / hide desktop |
| Win + L | Lock the PC |
| Win + R | Run box |
| Win + I | Settings |
| Win + X | Power-user (Quick Link) menu |
| Win + Tab | Task View |
| Win + V | Clipboard history |
| Win + Shift + S | Screen snip |
| Ctrl + Shift + Esc | Task Manager directly |
| Ctrl + Alt + Del | Security options screen |
| Alt + Tab / Alt + F4 | Switch window / close window |
| F2 | Rename |
| Shift + Delete | Delete permanently (skip the Recycle Bin) |

## Revision sheet

| Command | Does |
|---|---|
| `ipconfig` / `ipconfig /all` | IP config / full detail (MAC, DHCP, DNS servers) |
| `ipconfig /release`, `/renew` | Give up / request a DHCP lease |
| `ipconfig /flushdns`, `/displaydns` | **Clear** / show the DNS cache |
| `ping host` (`-t`, `-n 10`) | Reachability (ICMP echo) |
| `tracert host`, `pathping` | **Route hops** (Linux `traceroute`); tracert + loss stats |
| `nslookup name` | Query DNS |
| `netstat -ano` | Connections and listening ports, numeric, with **PID** (`-b`, `-r`, `-s`, `-e`) |
| `nbtstat` | NetBIOS over TCP/IP: `-a name`, `-A IP`, `-n`, `-c`, `-R` |
| `arp -a`, `route print`, `getmac` | ARP cache, routing table, MAC addresses |
| `tasklist`, `taskkill /PID n /F`, `taskkill /IM x.exe /F` | List processes, kill (force) |
| `chkdsk C: /f` (`/r`) | **Check disk, fix file-system errors** (bad sectors) |
| `sfc /scannow` | Repair protected system files |
| `diskpart`, `format` | Partitioning, format |
| `systeminfo`, `hostname`, `whoami`, `winver` | System details, name, user, version |
| `gpupdate /force`, `gpresult /r` | Refresh / show Group Policy |
| `net use Z: \\server\share`, `net user` | Map drive, manage users |
| `shutdown /s /t 0`, `shutdown /r` | Shut down now, restart |
| `mstsc` | Remote Desktop (RDP, TCP 3389) |
| `dir`, `cd`, `copy`, `xcopy`, `robocopy`, `del`, `ren`, `md`, `rd`, `type`, `cls`, `attrib +h` | File basics |
| `msconfig`, `regedit`, `services.msc`, `devmgmt.msc`, `diskmgmt.msc`, `eventvwr.msc`, `compmgmt.msc`, `perfmon`, `resmon`, `msinfo32` | GUI admin tools |

## Self-check (without looking)

- [ ] Which command clears the DNS cache?
- [ ] How do you find which process is using port 8080?
- [ ] What does Win + P do?

## Practice

- [ ] MCQ: [set 4](../mcq-04.md) question 24–30

---

[← Linux Commands](19-linux-commands.md) · [Index](../README.md) · [Protection and Security →](21-protection-security.md)
