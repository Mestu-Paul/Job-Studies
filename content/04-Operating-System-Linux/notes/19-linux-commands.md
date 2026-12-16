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

### Shell scripting basics

```bash
#!/bin/bash
# backup.sh — first line is the shebang: which interpreter runs the script
name="Rahim"                 # no spaces around =
echo "Hello, $name"
today=$(date +%F)            # command substitution (old form: `date +%F`)
count=$((3 + 4))             # arithmetic → 7
if [ -f /etc/passwd ]; then
    echo "file exists"
elif [ -d /tmp ]; then
    echo "directory exists"
else
    echo "neither"
fi
for f in *.log; do
    echo "$f"
done
i=1
while [ $i -le 3 ]; do
    echo $i; i=$((i + 1))
done
```

Run it: `chmod +x backup.sh` then `./backup.sh`, or `bash backup.sh`.

| Special variable | Meaning |
|---|---|
| `$0` | Name of the script |
| `$1`, `$2` … | First, second … argument |
| `$#` | **Number** of arguments |
| `$@` / `$*` | All arguments |
| `$?` | **Exit status** of the last command (0 = success) |
| `$$` | PID of the current shell |
| `$!` | PID of the last background job |

| Test | True if |
|---|---|
| `-f file` / `-d dir` / `-e path` | Regular file exists / directory exists / anything exists |
| `-r` / `-w` / `-x file` | Readable / writable / executable |
| `-z str` / `-n str` | String is empty / not empty |
| `a = b`, `a != b` | Strings equal / not equal |
| `-eq -ne -lt -le -gt -ge` | Numbers: equal, not equal, less, less or equal, greater, greater or equal |

- `read name` reads user input into a variable; `export VAR` makes it visible to child processes.
- `case $x in a) …;; b) …;; *) …;; esac` for multi-way choices.
- Functions: `greet() { echo "Hi $1"; }` then `greet Rahim`.
- Quoting: `"double"` expands variables, `'single'` keeps text literal (`'$HOME'` prints `$HOME`).
- Startup files: `~/.bashrc` (every interactive shell), `~/.bash_profile` or `~/.profile` (login shells), `/etc/profile` (all users).
- Shells: `sh` (Bourne), `bash` (Bourne Again, Linux default), `zsh` (macOS default since Catalina), `csh`/`tcsh`, `ksh`, `fish`. `echo $SHELL` shows yours; `chsh` changes it.

### Process management in Linux

- **Process states** in `ps`/`top`: **R** running or runnable, **S** interruptible sleep (waiting for an event), **D** uninterruptible sleep (usually waiting for disk I/O), **T** stopped, **Z** **zombie**.
- **Load average** (`uptime`, `top`): average number of processes running or waiting for the CPU (plus in D state) over **1, 5 and 15 minutes**. On a 4-core machine, a load of 4 means fully busy.
- `pstree` shows the process tree; `pgrep name` finds PIDs by name; `lsof` lists open files (`lsof -i :80` shows who uses port 80).
- `/proc/<PID>/` holds information about each process (status, open file descriptors, memory maps).
- **Run levels vs systemd targets:** 0 = halt (`poweroff.target`), 1 = single user (`rescue.target`), 3 = multi-user text (`multi-user.target`), 5 = graphical (`graphical.target`), 6 = reboot (`reboot.target`). `systemctl get-default`, `systemctl isolate rescue.target`.
- **Kernel modules:** `lsmod` (list loaded), `modprobe name` (load with dependencies), `rmmod` (remove), `insmod` (insert a single file), `modinfo`.
- `vmstat` (memory, swap, CPU, I/O summary), `iostat` (disk I/O), `sar` (history), `strace` (system calls of a process).

### Text editors

- **vi / vim:** modes: **normal** (commands, the default), **insert** (`i`, `a`, `o` to enter; `Esc` to leave), **command-line** (`:`). Save `:w`, quit `:q`, save and quit `:wq` or `ZZ`, quit without saving `:q!`, delete line `dd`, copy line `yy`, paste `p`, undo `u`, search `/text`.
- **nano:** simpler; `Ctrl+O` save, `Ctrl+X` exit.

## Self-check (without looking)

- [ ] What is the difference between df and du?
- [ ] What is the difference between ps and top?
- [ ] What is the difference between > and >>?
- [ ] What do `$#`, `$?` and `$0` hold?
- [ ] Which test checks that a directory exists? Which compares numbers for "less than"?
- [ ] Single vs double quotes in bash.
- [ ] What do the process states R, S, D, Z mean?
- [ ] What does a load average of 4.00 mean on a 4-core machine?
- [ ] How do you save and quit in vi? Quit without saving?

## Practice

- [ ] MCQ: [set 4](../mcq-04.md) question 6–15, 20, 21

---

[← Linux Permissions and Important Files](18-linux-permission-files.md) · [Index](../README.md) · [Windows Commands and Shortcuts →](20-windows-commands.md)
