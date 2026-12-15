# 19. Linux Commands

### Commands

| Command | Does |
|---|---|
| `pwd`, `cd`, `ls -la`, `ls -lh` | Where am I, move, list all incl. hidden / human sizes |
| `mkdir -p a/b`, `rmdir`, `rm -rf dir` | Make nested dirs, remove empty dir, remove recursively (dangerous) |
| `cp -r`, `mv`, `touch`, `ln -s target link` | Copy, move/rename, create empty file / update time, symbolic link |
| `cat`, `less`, `head -n 20`, `tail -f log` | Show, page, first lines, follow growing log |
| `wc -l`, `sort`, `uniq -c`, `cut -d: -f1`, `awk`, `sed 's/a/b/g'` | Count lines, sort, count duplicates, extract fields, text processing |
| `grep pattern file` | Search lines. `-i` ignore case, `-v` invert (non-matching), `-r` recursive, `-n` line numbers, `-c` **count matching lines**, `-l` file names only, `-w` whole word, `-E` extended regex |
| `find /var -name "*.log" -size +100M -mtime -7 -type f` | Search by name/size/time/type (live filesystem). `-exec rm {} \;` |
| `locate`, `which`, `whereis` | DB-based search, path of command, binary+man |
| `ps aux` / `ps -ef` | **Snapshot** of all processes |
| `top` / `htop` | **Live, continuously updated** process/CPU/memory view |
| `kill PID` | Sends **SIGTERM (15)** — polite. `kill -9 PID` = **SIGKILL** (cannot be caught). `killall name`, `pkill name` |
| `nice -n 10 cmd`, `renice` | Start/change priority (−20 highest … 19 lowest) |
| `cmd &`, `jobs`, `fg`, `bg`, `nohup` | Background, list jobs, foreground, resume in background, survive logout |
| `df -h` | **Free/used space per mounted filesystem** |
| `du -sh dir` | **Space used by a directory/file** |
| `free -h` | RAM and swap usage |
| `uptime`, `uname -a`, `hostname`, `whoami`, `id`, `who`, `w` | Load average, kernel info, name, current user, UID/GIDs, logged-in users |
| `tar -cvf a.tar dir` | Create archive. `-x` extract, `-t` list, `-z` gzip (`.tar.gz`), `-j` bzip2, `-f` file name, `-v` verbose. `tar -czvf b.tar.gz dir`, `tar -xzvf b.tar.gz` |
| `gzip f` / `gunzip f.gz`, `zip`/`unzip` | Compress |
| `ssh user@host` | Secure remote shell, **TCP 22**. `-p 2222` other port, `ssh-keygen`, `ssh-copy-id` |
| `scp file user@host:/path` | Secure copy over SSH (`-r` dirs, `-P` port). `rsync -avz` incremental sync |
| `ip addr` / `ifconfig`, `ip route`, `ping`, `traceroute`, `dig`, `nslookup` | Network config and tests |
| `netstat -tulnp` / `ss -tulnp` | **Listening** TCP/UDP ports, numeric, with process (ss = modern replacement) |
| `wget`, `curl` | Download / HTTP requests |
| `mount`, `umount`, `lsblk`, `fdisk -l`, `mkfs` | Filesystems and disks |
| `systemctl start/stop/restart/status/enable nginx` | Manage services (systemd); `enable` = start at boot |
| `crontab -e` | Schedule: `min hour day-of-month month day-of-week cmd`; `0 2 * * *` = daily 02:00, `*/5 * * * *` = every 5 min |
| `useradd`, `usermod -aG grp user`, `passwd`, `userdel`, `groupadd` | User admin |
| `sudo cmd` | Run as root (or other user) per **/etc/sudoers** (edit with `visudo`); `su -` switch user |
| `apt` / `dpkg` (Debian, Ubuntu); `yum` / `dnf` / `rpm` (RHEL, CentOS, Fedora) | Packages |
| `man cmd`, `history`, `alias`, `echo $PATH`, `export VAR=x` | Help, previous commands, shortcuts, env |

### Redirection and pipes

| Syntax | Meaning |
|---|---|
| `cmd > f` | stdout to f (**overwrite**) |
| `cmd >> f` | stdout to f (**append**) |
| `cmd < f` | stdin from f |
| `cmd 2> f` | stderr (fd 2) to f |
| `cmd > f 2>&1` / `cmd &> f` | stdout **and** stderr to f |
| `cmd > /dev/null` | Discard output |
| `cmd1 \| cmd2` | Pipe: stdout of cmd1 → stdin of cmd2 |
| `cmd \| tee f` | Show and save |
| `cmd1 && cmd2` / `cmd1 \|\| cmd2` | Run cmd2 only if cmd1 succeeds / fails |

Example: `grep "404" access.log | wc -l` → number of lines containing 404.

### Signals

| No. | Name | Trigger |
|---|---|---|
| 1 | SIGHUP | Terminal closed / reload config |
| 2 | SIGINT | Ctrl+C |
| 9 | SIGKILL | `kill -9` — cannot be caught or ignored |
| 15 | SIGTERM | Default `kill` |
| 19 / 20 | SIGSTOP / SIGTSTP | Stop / Ctrl+Z |

## Self-check (without looking)

- [ ] What is the difference between df and du?
- [ ] What is the difference between ps and top?
- [ ] What is the difference between > and >>?

## Practice

- [ ] MCQ: [set 4](../mcq-04.md) question 6–15, 20, 21

---

[← Linux Permissions and Important Files](18-linux-permission-files.md) · [Index](../README.md) · [Windows Commands and Shortcuts →](20-windows-commands.md)
