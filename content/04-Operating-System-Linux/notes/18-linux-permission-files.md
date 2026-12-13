# 18. Linux Permission ar Important File

## Age bujho

**Permission:** r = 4, w = 2, x = 1. Order: owner, group, others.
- `chmod 754` → 7 = rwx, 5 = r-x, 4 = r-- → `rwxr-xr--`
- rwx, r, x chaile → 7, 4, 1 → `chmod 741` (eta BB AD 2026 er recall kora question e chilo)

## Revision sheet

### Permissions

```
-rwxr-x--- 1 rahim accounts 2048 Dec  1 10:15 report.sh
│└┬┘└┬┘└┬┘ │  owner  group   size  date          name
│ u   g   o  link count
type: - file, d directory, l symlink, c char device, b block device, p pipe, s socket
```

| r = 4 | w = 2 | x = 1 |
|---|---|---|

| Octal | Symbolic | Typical use |
|---|---|---|
| 777 | rwxrwxrwx | Everyone everything (avoid) |
| 755 | rwxr-xr-x | Scripts, directories, programs |
| 750 | rwxr-x--- | Owner full, group read/execute |
| 700 | rwx------ | Private directory/script |
| 644 | rw-r--r-- | Normal files |
| 640 | rw-r----- | Config readable by group |
| 600 | rw------- | Private keys (`~/.ssh/id_rsa`) |
| 400 | r-------- | Read-only for owner |

| On a directory | Meaning |
|---|---|
| r | List names (`ls`) |
| w | Create/delete/rename entries (needs x too) |
| x | Enter (`cd`) and access entries |

- `chmod 755 f` · `chmod u+x f` · `chmod g-w f` · `chmod o=r f` · `chmod a+r f` · `chmod -R` recursive
- `chown user:group f` · `chown -R` · `chgrp group f`
- **umask**: new file = 666 − umask, new dir = 777 − umask. umask 022 → files 644, dirs 755; umask 077 → 600/700.
- Special bits: setuid 4 (`rws` — runs as file owner, e.g. `/usr/bin/passwd`), setgid 2, **sticky 1** (`/tmp` = `drwxrwxrwt`: users delete only their own files). `chmod 4755`.

### Important files and directories

| Path | Holds |
|---|---|
| `/etc/passwd` | User accounts, world-readable: `name:x:UID:GID:comment:home:shell` (7 fields; `x` = password is in shadow). UID 0 = root |
| `/etc/shadow` | **Hashed passwords** + ageing, root-only |
| `/etc/group` | Groups and members |
| `/etc/hosts` | **Static hostname → IP mapping**, checked before DNS by default |
| `/etc/resolv.conf` | DNS server addresses |
| `/etc/fstab` | Filesystems mounted at boot |
| `/etc/sudoers` | Who may use sudo |
| `/etc/ssh/sshd_config` | SSH server config (port, PermitRootLogin) |
| `/etc/crontab` | System cron jobs |
| `/var/log` | Logs |
| `/proc` | Virtual FS: process and kernel info (`/proc/cpuinfo`, `/proc/meminfo`) |
| `/dev` | Device files (`/dev/sda`, `/dev/null`) |
| `/home`, `/root` | User homes, root's home |
| `/bin`, `/sbin`, `/usr`, `/opt`, `/boot`, `/tmp` | Commands, admin commands, programs, add-on software, kernel+GRUB, temporary |

## Na dekhe bolo

- [ ] rw-r----- er octal koto?
- [ ] umask 022 hole notun file er permission?
- [ ] Password hash kon file e thake?

## Practice

- [ ] MCQ: [set 4](../mcq-04.md) question 1–5, 16–19, 22, 23
- [ ] Written: [written-01](../written-01.md) Q17 (b)

---

[← I/O, Interrupt, System Call](17-io-interrupt-system-call.md) · [Index](../README.md) · [Linux Commands →](19-linux-commands.md)
