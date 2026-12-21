# Operating System & Linux — MCQ Set 04: Linux & Windows commands, permissions & admin files

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** After `chmod 755 deploy.sh`, what does `ls -l` show as the permission string of deploy.sh?
- a) `-rwxr-xr-x`
- b) `-rwxrwxr-x`
- c) `-rw-r--r--`
- d) `-rwxr--r--`

**2.** A file shows `-rw-r-----` in `ls -l`. What is its octal permission?
- a) 644
- b) 604
- c) 640
- d) 740

**3.** Consider this `ls -l` line:

```
drwxr-x--- 2 rahim accounts 4096 Dec  1 10:15 reports
```

User karim is a member of group `accounts` but is not the owner. What can karim do with the `reports` directory?
- a) List and enter only
- b) List, enter, create files
- c) List names, can't enter
- d) No access

**4.** In `ls -l` output, a line beginning with `l` (for example `lrwxrwxrwx`) indicates:
- a) A hard link
- b) A symbolic link
- c) A log file
- d) A locked file

**5.** Which command makes user `rahim` the owner and `audit` the group of `ledger.csv`?
- a) `chmod rahim:audit ledger.csv`
- b) `chgrp rahim audit ledger.csv`
- c) `chown rahim:audit ledger.csv`
- d) `usermod -g audit rahim ledger.csv`

**6.** Which command finds every line containing "error" in `app.log`, whether written as error, Error or ERROR?
- a) `grep -i error app.log`
- b) `grep -v error app.log`
- c) `grep -l error app.log`
- d) `grep -w ERROR app.log`

**7.** What does `grep -c "FAILED" auth.log` print?
- a) Matching lines, numbered
- b) Matching file names
- c) Count of matching lines
- d) Count of all occurrences

**8.** Which command lists files under `/var` whose names end in `.log` and that are larger than 100 MB?
- a) `find /var -name "*.log" -size +100M`
- b) `find /var -name "*.log" -size 100M`
- c) `find /var -type "*.log" -size +100M`
- d) `locate /var/*.log -size +100M`

**9.** Which command shows a one-time snapshot of all processes running on the system?
- a) `top`
- b) `ps aux`
- c) `jobs -l`
- d) `ps`

**10.** `kill -9 2345` sends which signal to process 2345?
- a) SIGTERM
- b) SIGHUP
- c) SIGINT
- d) SIGKILL

**11.** A monitoring alert says a server's disk is almost full. Which command shows used and free space for every mounted filesystem in human-readable units?
- a) `du -sh /`
- b) `free -h`
- c) `df -h`
- d) `lsblk`

**12.** Which command shows the total space used by the directory `/home/rahim`?
- a) `df -h /home/rahim`
- b) `free -h /home/rahim`
- c) `ls -s /home`
- d) `du -sh /home/rahim`

**13.** Which command extracts the gzip-compressed archive `backup.tar.gz`?
- a) `tar -xzvf backup.tar.gz`
- b) `tar -czvf backup.tar.gz`
- c) `tar -tzvf backup.tar.gz`
- d) `tar -xjvf backup.tar.gz`

**14.** You need to copy `report.pdf` securely from your Linux PC to `/tmp` on server 10.0.0.5, logging in as `admin`. Which command does this?
- a) `ssh report.pdf admin@10.0.0.5:/tmp`
- b) `cp report.pdf admin@10.0.0.5:/tmp`
- c) `ftp report.pdf admin@10.0.0.5:/tmp`
- d) `scp report.pdf admin@10.0.0.5:/tmp`

**15.** Which command lists all TCP and UDP ports a Linux server is listening on, showing numeric addresses?
- a) `ss -tuln`
- b) `ss -tan`
- c) `netstat -rn`
- d) `ip addr`

**16.** An admin wants the name `cbs.local` to resolve to 10.10.1.20 on one Linux server only, without changing the DNS server. Which file should be edited?
- a) `/etc/resolv.conf`
- b) `/etc/hosts`
- c) `/etc/fstab`
- d) `/etc/passwd`

**17.** On a modern Linux system, where are users' password hashes stored?
- a) `/etc/passwd`
- b) `/etc/group`
- c) `/etc/shadow`
- d) `/etc/login.defs`

**18.** Consider this line from `/etc/passwd`:

```
rahim:x:1001:1002:Rahim:/home/rahim:/bin/bash
```

What do the third field (`1001`) and the last field (`/bin/bash`) represent?
- a) GID and home directory
- b) UID and login shell
- c) Password hash and login shell
- d) UID and home directory

**19.** Which file defines which users may run commands with `sudo`, and should be edited only with `visudo`?
- a) `/etc/shadow`
- b) `/etc/hosts`
- c) `/etc/group`
- d) `/etc/sudoers`

**20.** What does `./backup.sh > run.log 2>&1` do?
- a) Only errors to run.log
- b) Output and errors, overwrite
- c) Output and errors, append
- d) Output to file, errors to screen

**21.** What does this pipeline print?

```bash
grep "404" access.log | wc -l
```

- a) Lines containing 404
- b) Count of words in the file
- c) Count of lines with 404
- d) Count of 404 occurrences

**22.** With `umask 022`, what are the permissions of a newly created regular file?
- a) 644
- b) 755
- c) 600
- d) 022

**23.** In which directory does Linux keep most system log files (syslog, auth.log, etc.)?
- a) `/etc/log`
- b) `/usr/log`
- c) `/var/log`
- d) `/tmp/log`

**24.** A DNS record was changed, but a Windows PC still connects to the old IP address. Which command clears the PC's local DNS resolver cache?
- a) `ipconfig /release`
- b) `nbtstat -R`
- c) `tracert -d`
- d) `ipconfig /flushdns`

**25.** Which Windows command shows each router hop on the path to a destination host?
- a) `tracert`
- b) `ping`
- c) `nbtstat`
- d) `netstat`

**26.** On a Windows server, how can you find which program is listening on TCP port 8080?
- a) `ipconfig /all`, then `getmac`
- b) `nbtstat -n`, then `tasklist`
- c) `netstat -ano`, then `tasklist`
- d) `netstat -r`, then `taskkill`

**27.** On Windows, `nbtstat -A 192.168.1.25` displays:
- a) Local NetBIOS name table
- b) Remote NetBIOS name table
- c) NetBIOS name cache
- d) DNS cache for that IP

**28.** Which Windows command checks a disk volume and fixes file-system errors?
- a) `sfc /scannow`
- b) `chkdsk C:`
- c) `defrag C:`
- d) `chkdsk C: /f`

**29.** In Windows, pressing Win + P:
- a) Print dialog
- b) Projector/display mode
- c) Pin app to taskbar
- d) Open PowerShell

**30.** In Windows File Explorer, pressing Ctrl + Shift + N:
- a) Opens a new Explorer window
- b) Renames the selected item
- c) Opens the Properties dialog
- d) Creates a new folder

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | a | 7 = rwx (owner), 5 = r-x (group), 5 = r-x (others) |
| 2 | c | rw- = 4+2 = 6, r-- = 4, --- = 0 → 640 |
| 3 | a | Group bits are `r-x`: r = list names, x = enter/access; no w, so no creating, deleting or renaming entries. (r without x would list names but not let you enter) |
| 4 | b | `l` = symbolic link. A hard link looks like a normal file (`-`) with link count > 1 |
| 5 | c | `chown user:group file`. chmod changes permissions; chgrp changes only the group |
| 6 | a | `-i` ignores case. `-v` inverts, `-l` lists file names, `-w` matches whole words (still case-sensitive) |
| 7 | c | `-c` prints the count of matching lines, not the lines themselves. A line with FAILED twice still counts once |
| 8 | a | `find` searches by name and size; `+100M` = more than 100 MiB, while `100M` means exactly that size. `-type` takes f/d/l, not a pattern; `locate` has no size test |
| 9 | b | `ps aux` (or `ps -ef`) is a snapshot of every process. Plain `ps` shows only this terminal's processes; `top` is a live, refreshing view; `jobs` lists only the current shell's jobs |
| 10 | d | Signal 9 = SIGKILL, cannot be caught or ignored. Plain `kill` sends SIGTERM (15) |
| 11 | c | `df` = disk free per filesystem; `-h` = human-readable (G, M). `free` is RAM |
| 12 | d | `du -sh` = summarised disk usage of a directory. `df` would show the whole filesystem containing it |
| 13 | a | `-x` extract, `-z` gzip, `-v` verbose, `-f` file. `-c` creates, `-t` lists contents, `-j` is bzip2 (not gzip) |
| 14 | d | `scp` copies over SSH (port 22): `scp file user@host:/path`. `ssh` opens a shell, `cp` is local only, FTP is unencrypted |
| 15 | a | `-t` TCP, `-u` UDP, `-l` listening, `-n` numeric (`netstat -tuln` is the older equivalent). `-tan` shows only TCP, all states; `netstat -rn` is the routing table |
| 16 | b | `/etc/hosts` holds static name → IP entries consulted before DNS by default. `/etc/resolv.conf` only lists DNS servers |
| 17 | c | `/etc/shadow` (root-only). The `x` in `/etc/passwd` means "password is in shadow" |
| 18 | b | Fields: name : password placeholder : **UID** : GID : comment : home : **login shell** |
| 19 | d | `/etc/sudoers` (and `/etc/sudoers.d/`); `visudo` locks the file and checks syntax before saving |
| 20 | b | `>` redirects stdout (overwrite); `2>&1` then sends stderr to the same place. `>>` would append; writing `2>&1 > run.log` (other order) leaves errors on the screen |
| 21 | c | grep outputs matching lines; `wc -l` counts them. A line with 404 twice is still one line |
| 22 | a | The umask bits are cleared from the default (666 AND NOT 022) → 644 (rw-r--r--); directories: 777 → 755. Plain subtraction only happens to work here — umask 027 gives 640, not 637 |
| 23 | c | `/var/log` (e.g. `/var/log/syslog`, `/var/log/auth.log`); `/etc` is configuration |
| 24 | d | `/flushdns` empties the DNS resolver cache. `nbtstat -R` purges the NetBIOS name cache instead; `/release` drops the DHCP lease |
| 25 | a | `tracert` (Linux: `traceroute`) lists each hop using increasing TTL values |
| 26 | c | `netstat -ano`: all connections, numeric, with owning PID; `tasklist` (or Task Manager) maps PID to program. `netstat -r` is the routing table |
| 27 | b | nbtstat = NetBIOS over TCP/IP statistics. `-A` takes a remote IP and shows that computer's name table; `-a` takes a name; `-n` is the local table; `-c` the name cache |
| 28 | d | `chkdsk /f` fixes file-system errors (`/r` also locates bad sectors). Plain `chkdsk` only reports. `sfc /scannow` repairs Windows system files, not the file system |
| 29 | b | Win + P = Project menu: PC screen only, Duplicate, Extend, Second screen only |
| 30 | d | Ctrl + Shift + N = new folder in Explorer. Ctrl + N opens a new window (trap). In Chrome/Edge, Ctrl + Shift + N opens a private window |

</details>
