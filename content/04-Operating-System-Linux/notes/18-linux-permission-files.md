# 18. Linux Permissions and Important Files

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

## Who a permission applies to

### What happens

Linux is a multi-user system: many users can have accounts on the same machine, and their files sit on the same disk. The OS must decide, for every file, who may read it, change it or run it.

Instead of keeping a list of every user for every file (a full ACL, note 16), Linux sorts everyone into **three classes** for each file:

1. **Owner** (also called **user**, written **u**): the one user who owns the file, usually the one who created it.
2. **Group** (**g**): every file also belongs to one **group**, a named set of users, such as `accounts`. Members of that group get the group permissions.
3. **Others** (**o**): everyone else on the system.

When a process tries to use a file, Linux checks in that order. If the process's user is the owner, the **owner** permissions apply and nothing else is checked. If not, but the user is in the file's group, the **group** permissions apply. Otherwise, the **others** permissions apply.

For each class there are three permissions:
- **r (read):** you may read the file's contents.
- **w (write):** you may change the file's contents.
- **x (execute):** you may run the file as a program or script.

So every file has 3 × 3 = **9 permission bits**.

### Key points

- Three classes, checked in this order: **owner (u)**, **group (g)**, **others (o)**. **a** = all three.
- Three permissions for each: **r** (read), **w** (write), **x** (execute).
- 9 permission bits per file.

## Reading `ls -l` output

### What happens

`ls -l` shows the permissions of each file. Take this line:

```
-rwxr-x--- 1 rahim accounts 2048 Dec  1 10:15 report.sh
```

Read it from left to right:

- The **first character** is the file type. `-` means a regular file. Other values: `d` directory, `l` symbolic link, `c` character device, `b` block device, `p` named pipe, `s` socket.
- The next **9 characters** are the permissions, in three groups of three:
  - `rwx` is the **owner's**: read, write and execute.
  - `r-x` is the **group's**: read and execute, but a `-` in the middle means **no** write.
  - `---` is for **others**: nothing at all.
- `1` is the **link count**: how many hard links (names) this file has (note 16).
- `rahim` is the **owner**.
- `accounts` is the **group**.
- `2048` is the **size** in bytes.
- `Dec  1 10:15` is when the file was last modified.
- `report.sh` is the **name**.

So for `report.sh`: Rahim can read, change and run it. Members of the `accounts` group can read and run it, but not change it. Nobody else can do anything with it.

### Key points

- `ls -l` format: type, 9 permission characters (owner, group, others), link count, owner, group, size, date, name.
- Type character: `-` file, `d` directory, `l` symlink, `c` character device, `b` block device, `p` pipe, `s` socket.
- A `-` in a permission position means that permission is **not** given.

## Octal (number) permissions

### What happens

Writing `rwxr-x---` every time is long, so permissions are usually written as **three digits**, one for each class. Each permission has a value:

- **r = 4**
- **w = 2**
- **x = 1**

For each class, **add up** the values of the permissions it has. The result is always between 0 and 7, so it fits in one octal digit.

Take `rwxr-x---` from above:
- Owner `rwx` = 4 + 2 + 1 = **7**.
- Group `r-x` = 4 + 0 + 1 = **5**.
- Others `---` = 0 + 0 + 0 = **0**.

So `rwxr-x---` is **750**.

Going the other way, `chmod 754` means:
- **7** = 4 + 2 + 1 = `rwx` for the owner.
- **5** = 4 + 1 = `r-x` for the group.
- **4** = 4 = `r--` for others.

So `chmod 754` gives `rwxr-xr--`.

Each digit from 0 to 7 can only be made one way, so there's never any doubt. 6 is always 4 + 2 (`rw-`), 3 is always 2 + 1 (`-wx`), and so on.

An example from the recalled BB AD 2026 questions: the owner should have read, write and execute, the group read only, and others execute only. Owner rwx = 7, group r = 4, others x = 1, so the command is **`chmod 741`**.

### Common values

| Octal | Symbolic | Typical use |
|---|---|---|
| 777 | `rwxrwxrwx` | Everyone can do everything (avoid) |
| 755 | `rwxr-xr-x` | Programs, scripts, directories |
| 750 | `rwxr-x---` | Owner full, group read and execute, others nothing |
| 700 | `rwx------` | Private directory or script |
| 644 | `rw-r--r--` | Normal files |
| 640 | `rw-r-----` | Config file the group may read |
| 600 | `rw-------` | Private keys (`~/.ssh/id_rsa`) |
| 400 | `r--------` | Read-only, owner only |

### Key points

- **r = 4, w = 2, x = 1.** Add them for each class: owner, group, others.
- `rwxr-x---` = 750. `chmod 754` = `rwxr-xr--`. Owner rwx, group r, others x = **741**.

## Permissions on a directory

### What happens

A directory is a list of names (note 16), so r, w and x mean something slightly different for it:

- **r** on a directory lets you **list** the names in it, with `ls`.
- **x** on a directory lets you **enter** it with `cd`, and reach the files inside it by name. Without x, you can't open any file in the directory, even if the file's own permissions would allow it.
- **w** on a directory lets you **create, delete and rename** entries in it. It only works together with x.

This leads to a fact that surprises many people: **deleting a file depends on the directory's permissions, not the file's.** If you have w and x on a directory, you can delete a file in it even if the file itself is read-only for you, because deleting means removing its name from the directory's list.

### Key points

| On a directory | Meaning |
|---|---|
| **r** | List the names (`ls`) |
| **w** | Create, delete, rename entries (needs x too) |
| **x** | Enter (`cd`) and reach the entries |

- Deleting a file needs **w + x on the directory**, not w on the file.

## Changing permissions and owners

### What happens

**`chmod`** changes permissions. It can be used in two ways.

With **numbers**, you set all nine bits at once: `chmod 755 script.sh` makes it `rwxr-xr-x`.

With **symbols**, you change only some bits and leave the rest as they are. You write who (`u` owner, `g` group, `o` others, `a` all), then what to do (`+` add, `-` remove, `=` set exactly), then which permissions:
- `chmod u+x script.sh` adds execute for the owner.
- `chmod g-w notes.txt` removes write from the group.
- `chmod o=r notes.txt` sets others to read only (removing anything else they had).
- `chmod a+r notes.txt` adds read for everyone.

Adding **`-R`** (recursive) applies the change to a directory and everything inside it.

**`chown`** changes the owner and group: `chown rahim:accounts report.sh` makes Rahim the owner and `accounts` the group. `chown -R` does it recursively. **`chgrp`** changes only the group: `chgrp accounts report.sh`. Normally only root can change a file's owner.

### Key points

- `chmod 755 f`; `chmod u+x f`; `chmod g-w f`; `chmod o=r f`; `chmod a+r f`; `-R` for recursive.
- `chown user:group f`; `chown -R`; `chgrp group f`.

## umask: default permissions for new files

### What happens

When a program creates a new file, what permissions does it get? Programs usually ask for the maximum: **666** (`rw-rw-rw-`) for files and **777** (`rwxrwxrwx`) for directories. Files don't get execute by default, because most files aren't programs.

Giving everyone write access would be unsafe, so every process has a **umask** (user mask): a set of permissions to **take away** from every new file and directory. A common umask is **022**. It means: take away nothing from the owner (0), take away write (2) from the group, and take away write (2) from others.

- New file: 666 − 022 = **644** (`rw-r--r--`).
- New directory: 777 − 022 = **755** (`rwxr-xr-x`).

With a stricter umask of **077**, the group and others lose everything:
- New file: 666 − 077 = **600**.
- New directory: 777 − 077 = **700**.

(Strictly, the umask bits are switched off rather than subtracted. For the usual umask values the answer comes out the same, so the subtraction method is fine for exams.)

The `umask` command shows the current value, and `umask 077` sets it.

### Key points

- **New file = 666 − umask. New directory = 777 − umask.**
- umask **022** → files **644**, directories **755**. umask **077** → files **600**, directories **700**.

## Special permission bits

### What happens

Besides the nine normal bits, there are three special ones. In octal they're written as an extra digit **in front** of the usual three.

**setuid (4).** Normally a program runs with the permissions of the user who **started** it. A program with the setuid bit runs with the permissions of the file's **owner** instead. The classic example is `/usr/bin/passwd`. To change your password, it has to write to `/etc/shadow`, which only root may change. `passwd` is owned by root and has setuid set, so when any user runs it, it runs as root and can update the file. In `ls -l`, setuid shows as an **s** in place of the owner's x: `-rwsr-xr-x`. To set it: `chmod 4755 file`.

**setgid (2).** Like setuid, but the program runs with the file's **group**. On a directory, it makes new files created inside it belong to the directory's group, which is useful for shared project folders. It shows as an **s** in the group's x position.

**Sticky bit (1).** Used on directories that everyone can write to. `/tmp` is shared by all users, and everyone needs to create files there, so it has full rwx for everyone. Without anything else, any user could then delete anyone else's files in `/tmp`. The sticky bit fixes that: in a directory with the sticky bit, users can only delete or rename **their own** files. It shows as a **t** in the others' x position: `/tmp` is `drwxrwxrwt`, which is `chmod 1777`.

### Key points

- **setuid = 4:** run as the file's **owner** (`/usr/bin/passwd`); shows as `rws`; `chmod 4755`.
- **setgid = 2:** run as the file's group; on a directory, new files inherit its group.
- **Sticky bit = 1:** in a shared directory, users can delete only their own files. `/tmp` = `drwxrwxrwt` (1777).

## Important files and directories

### What happens

Linux keeps its configuration as plain text files, mostly in `/etc`. A few of them come up in exams again and again.

**User accounts.** **`/etc/passwd`** lists every user account, one per line, in **7 fields** separated by colons:

```
rahim:x:1001:1001:Rahim Ahmed:/home/rahim:/bin/bash
```

The fields are: user name (`rahim`), password (`x`), user ID or **UID** (`1001`), group ID or **GID** (`1001`), a comment, usually the full name (`Rahim Ahmed`), the home directory (`/home/rahim`), and the login shell (`/bin/bash`). **UID 0 is root**, the all-powerful administrator.

`/etc/passwd` has to be readable by everyone, because many programs need to turn UIDs into names. So it would be unsafe to keep passwords there. The `x` in the password field means "the password is kept elsewhere": in **`/etc/shadow`**, which holds the **hashed passwords** and password-ageing information, and which **only root** can read.

**`/etc/group`** lists the groups and which users are members of each.

**Networking.** **`/etc/hosts`** maps host names to IP addresses by hand, for example `192.168.1.10 fileserver`. By default it's checked **before DNS**, so an entry here overrides what DNS says. **`/etc/resolv.conf`** holds the addresses of the **DNS servers** to ask.

**System setup.** **`/etc/fstab`** lists the file systems to mount at boot (note 16). **`/etc/sudoers`** says which users may use `sudo` to run commands as root. **`/etc/ssh/sshd_config`** configures the SSH server, such as its port and whether root may log in directly (`PermitRootLogin`). **`/etc/crontab`** holds system-wide scheduled jobs.

**Other directories:**
- **`/var/log`** holds log files (note 17).
- **`/proc`** is a **virtual** file system: its files aren't on disk but are generated by the kernel on the fly, showing information about processes and the system, such as `/proc/cpuinfo` and `/proc/meminfo`.
- **`/dev`** holds **device files**, through which devices are used like files: `/dev/sda` is the first disk, and `/dev/null` throws away anything written to it.
- **`/home`** holds normal users' home directories; **`/root`** is root's home.
- **`/bin`** holds basic commands, **`/sbin`** system administration commands, **`/usr`** most installed programs, **`/opt`** optional add-on software, **`/boot`** the kernel and the GRUB boot loader, and **`/tmp`** temporary files.

### Key points

| Path | Holds |
|---|---|
| `/etc/passwd` | User accounts, readable by all: `name:x:UID:GID:comment:home:shell` (7 fields; `x` = password in shadow). UID 0 = root |
| `/etc/shadow` | **Hashed passwords** + ageing; root only |
| `/etc/group` | Groups and members |
| `/etc/hosts` | Static hostname-to-IP mapping, checked **before DNS** |
| `/etc/resolv.conf` | DNS server addresses |
| `/etc/fstab` | File systems mounted at boot |
| `/etc/sudoers` | Who may use sudo |
| `/etc/ssh/sshd_config` | SSH server settings (port, PermitRootLogin) |
| `/etc/crontab` | System cron jobs |
| `/var/log` | Logs |
| `/proc` | Virtual FS with process and kernel info |
| `/dev` | Device files (`/dev/sda`, `/dev/null`) |
| `/home`, `/root` | User homes, root's home |
| `/bin`, `/sbin`, `/usr`, `/opt`, `/boot`, `/tmp` | Commands, admin commands, programs, add-ons, kernel + GRUB, temporary files |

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

## Self-check (without looking)

- [ ] What is the octal for rw-r-----?
- [ ] With umask 022, what permission does a new file get?
- [ ] Which file stores password hashes?

## Practice

- [ ] MCQ: [set 4](../mcq-04.md) question 1–5, 16–19, 22, 23
- [ ] Written: [written-01](../written-01.md) Q17 (b)

---

[← I/O, Interrupt, System Call](17-io-interrupt-system-call.md) · [Index](../README.md) · [Linux Commands →](19-linux-commands.md)
