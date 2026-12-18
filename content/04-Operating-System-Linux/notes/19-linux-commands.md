# 19. Linux Commands

Each topic has two parts. **What happens** explains the commands in full sentences, usually by following one small task from start to finish. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end has every command in one table.

## Moving around and managing files

### What happens

When you open a terminal, you're always "in" some directory, called the **current (working) directory**. **`pwd`** (print working directory) shows which one, for example `/home/rahim`. **`cd`** moves you somewhere else: `cd /var/log` goes to that directory, `cd ..` goes up one level, and `cd` on its own takes you back to your home directory.

**`ls`** lists what's in the current directory. Two options come up often:
- `ls -la`: **l** gives the long format (permissions, owner, size, date; note 18), and **a** shows **all** files, including hidden ones, whose names start with a dot (such as `.bashrc`).
- `ls -lh`: the long format with sizes in **h**uman-readable units (`4.0K`, `12M`) instead of plain bytes.

Say you want to set up a project folder:

- `mkdir -p project/src` creates `project` and, inside it, `src`. Without `-p`, `mkdir` would fail because `project` doesn't exist yet; `-p` creates any missing **parent** directories along the way.
- `touch project/src/main.c` creates an **empty file**. (If the file already exists, `touch` just updates its modification time.)
- `cp main.c backup.c` **copies** a file. To copy a whole directory with everything in it, add `-r` (recursive): `cp -r project project-old`.
- `mv backup.c old.c` **moves** a file, which is also how you **rename** one.
- `ln -s /var/log/syslog mylog` creates a **symbolic link** called `mylog` pointing to `/var/log/syslog` (note 16).

To remove things:
- `rm file` deletes a file.
- `rmdir dir` deletes a directory, but **only if it's empty**.
- `rm -rf dir` deletes a directory and **everything inside it** (`-r` recursive), without asking for confirmation (`-f` force). There's no recycle bin, so this is dangerous.

### Key points

- `pwd` = where am I; `cd dir`, `cd ..`, `cd` (home).
- `ls -la` = long format, including hidden files; `ls -lh` = human-readable sizes.
- `mkdir -p a/b` = create with parents; `touch f` = empty file or update its time.
- `cp -r` = copy directories; `mv` = move or rename; `ln -s target link` = symbolic link.
- `rmdir` = remove an **empty** directory; `rm -rf dir` = remove everything, no confirmation (dangerous).

## Reading and processing text

### What happens

Most configuration and log files on Linux are plain text, so many commands exist just to look at and process text.

**Looking at a file:**
- `cat file` prints the whole file at once. Fine for short files.
- `less file` shows a long file **one screen at a time**. You scroll with the arrow keys and quit with `q`.
- `head -n 20 file` shows the **first** 20 lines; `tail -n 20 file` shows the **last** 20.
- `tail -f /var/log/syslog` shows the end of the file and then keeps **following** it: every new line written to the log appears on your screen as it happens. This is how admins watch a log live.

**Searching inside files with `grep`.** `grep error app.log` prints every line of `app.log` that contains the word `error`. Its options are asked about a lot:
- `-i` ignores upper/lower case (`Error`, `ERROR` and `error` all match).
- `-v` **inverts** the match: prints the lines that do **not** contain the pattern.
- `-r` searches **recursively** through every file in a directory.
- `-n` shows the **line number** of each match.
- `-c` prints only the **count** of matching lines, not the lines themselves.
- `-l` prints only the **names of files** that contain a match.
- `-w` matches only the **whole word** (so `err` doesn't match `error`).
- `-E` turns on **extended** regular expressions.

**Other text tools:**
- `wc -l file` counts the **lines** in a file (`wc` = word count; `-w` words, `-c` bytes).
- `sort` puts lines in order.
- `uniq -c` removes repeated **adjacent** lines and, with `-c`, shows how many times each one appeared. Because it only looks at neighbors, it's normally used after `sort`.
- `cut -d: -f1 /etc/passwd` cuts out one field from each line: `-d:` says fields are separated by colons, and `-f1` takes the first field. On `/etc/passwd` (note 18), that prints every user name.
- `sed 's/old/new/g' file` replaces `old` with `new` on every line (`s` = substitute, `g` = every match on the line, not just the first).
- `awk` is a small language for processing columns; for example, `awk '{print $1}' file` prints the first column of each line.

### Key points

- `cat` (whole file), `less` (page by page), `head -n 20` (first lines), `tail -n 20` (last lines), `tail -f` (follow a growing log).
- `grep pattern file`: `-i` ignore case, `-v` non-matching lines, `-r` recursive, `-n` line numbers, **`-c` count of matching lines**, `-l` file names only, `-w` whole word, `-E` extended regex.
- `wc -l` count lines; `sort`; `uniq -c` count duplicates (after `sort`); `cut -d: -f1` extract a field; `sed 's/a/b/g'` replace; `awk` column processing.

## Finding files and commands

### What happens

**`find`** searches the file system **as it is right now**, by walking through directories. You give it a starting directory and conditions:

```
find /var -name "*.log" -size +100M -mtime -7 -type f
```

This means: starting from `/var`, find things whose **name** ends in `.log`, whose **size** is more than 100 MB, that were **modified** in the last 7 days, and that are regular **files** (`-type f`; `-type d` would mean directories). You can also act on each result: adding `-exec rm {} \;` deletes every file found (`{}` is replaced by each file name).

**`locate name`** is much faster, because it doesn't walk the disk. It looks the name up in a **database** of file names that's rebuilt periodically (by `updatedb`). The catch is that a file created after the last update won't be found.

To find where a **command** lives:
- `which python3` prints the path of the program that would run if you typed `python3`, such as `/usr/bin/python3`.
- `whereis python3` shows the program and also its manual page and source files.

### Key points

- `find dir -name -size -mtime -type -exec`: searches the **live** file system.
- `locate`: fast, uses a **database** (may be out of date; rebuilt by `updatedb`).
- `which cmd` = path of the command; `whereis cmd` = program + manual page.

## Processes

### What happens

Every running program is a **process** with a number, its **PID** (note 03).

**Seeing processes.** `ps aux` (BSD style) or `ps -ef` (System V style) prints a list of **all** processes at that moment and then stops. It's a **snapshot**. `top`, and its friendlier version `htop`, instead show a **live** view that keeps updating every few seconds, sorted by how much CPU each process uses, along with total CPU and memory use. So use `ps` to get a list, and `top` to watch what's happening.

**Stopping a process.** A process is stopped by sending it a **signal**. `kill 1234` sends signal **SIGTERM (15)** to process 1234. SIGTERM is a polite request: the process can catch it, save its work, close its files and then exit, or even ignore it. If the process doesn't respond, `kill -9 1234` sends **SIGKILL (9)**, which the process **can't catch or ignore**: the kernel ends it immediately, with no chance to clean up. `killall firefox` and `pkill firefox` send a signal to processes by **name** instead of by PID.

The signals to know:
- **SIGHUP (1):** the terminal was closed. Many server programs also use it as a request to reload their configuration.
- **SIGINT (2):** sent when you press **Ctrl+C**.
- **SIGKILL (9):** `kill -9`; can't be caught or ignored.
- **SIGTERM (15):** the default signal of `kill`.
- **SIGSTOP (19)** pauses a process and can't be caught. **SIGTSTP (20)** is sent by **Ctrl+Z** and pauses the process too.

**Priority.** Each process has a **nice value** from **−20** (highest priority) to **19** (lowest priority). The name comes from the idea that a process with a high nice value is being "nice" to others by letting them go first. `nice -n 10 backup.sh` starts a program with nice value 10. `renice` changes the value of a process that's already running. Only root can make a value lower (higher priority).

**Foreground and background.** Normally a command runs in the **foreground**: the terminal waits until it finishes. Adding `&` at the end, as in `backup.sh &`, runs it in the **background**, and you get the prompt back at once. `jobs` lists your background jobs. `fg` brings one back to the foreground. If a foreground program is running, Ctrl+Z pauses it, and then `bg` lets it continue in the background. Normally, background jobs are ended when you log out (they get SIGHUP). `nohup backup.sh &` makes the program ignore that signal so it **keeps running after you log out**.

**Process states.** The STAT column in `ps` and `top` shows each process's state with one letter:
- **R:** running, or ready to run (waiting for the CPU).
- **S:** interruptible sleep. The process is waiting for an event, such as keyboard input, and a signal can wake it.
- **D:** uninterruptible sleep. The process is waiting for I/O to finish, usually the disk, and can't be woken or killed until it does.
- **T:** stopped (for example, by Ctrl+Z).
- **Z:** **zombie**. The process has ended, but its parent hasn't yet collected its exit status (note 04).

**Load average.** `uptime` and `top` show three numbers, such as `load average: 0.50, 1.20, 3.80`. They're the average number of processes that were running or waiting for the CPU (plus those in state D), over the last **1, 5 and 15 minutes**. Compare them with the number of CPU cores: on a 4-core machine, a load of 4.00 means all cores are fully busy, and more than 4 means processes are waiting.

**Other process tools:**
- `pstree` shows processes as a tree, parents with their children.
- `pgrep nginx` prints the PIDs of processes named `nginx`.
- `lsof` lists open files; `lsof -i :80` shows which process is using network port 80.
- `/proc/<PID>/` is a directory with information about each process: its status, its open file descriptors, its memory map.
- `vmstat` gives a summary of memory, swap, CPU and I/O; `iostat` shows disk I/O; `sar` shows historical statistics; `strace` shows the system calls a process makes (note 17).

### Key points

- `ps aux` / `ps -ef` = **snapshot**; `top` / `htop` = **live** view.
- `kill PID` = **SIGTERM (15)**, polite, can be caught. `kill -9 PID` = **SIGKILL (9)**, can't be caught. `killall`, `pkill` by name.
- Signals: 1 SIGHUP, 2 SIGINT (Ctrl+C), 9 SIGKILL, 15 SIGTERM, 19 SIGSTOP, 20 SIGTSTP (Ctrl+Z).
- `nice -n 10 cmd`, `renice`: **−20 highest** priority to **19 lowest**.
- `cmd &` background; `jobs`, `fg`, `bg`; `nohup` survives logout.
- States: **R** running/runnable, **S** sleep, **D** uninterruptible (disk I/O), **T** stopped, **Z** zombie.
- **Load average** over 1, 5, 15 minutes; compare with the number of cores.
- `pstree`, `pgrep`, `lsof -i :80`, `/proc/<PID>/`, `vmstat`, `iostat`, `sar`, `strace`.

## Disk, memory and system information

### What happens

Two commands that are easy to mix up:
- **`df -h`** (disk free) shows, for each **mounted file system**, its total size, how much is used and how much is **free**. Use it to answer "is the disk full?"
- **`du -sh /var/log`** (disk usage) shows how much space one **directory or file** takes up (`-s` gives one total instead of listing every subdirectory). Use it to answer "what is filling the disk?"

**`free -h`** shows how much **RAM** and **swap** is used and free.

Information about the system and users:
- `uptime`: how long the system has been running, and the load average.
- `uname -a`: the kernel name, version and machine type.
- `hostname`: the machine's name.
- `whoami`: your user name. `id`: your UID, GID and the groups you belong to.
- `who` and `w`: who is logged in (`w` also shows what each one is doing).

Disks and file systems (notes 15 and 16):
- `lsblk` lists disks and their partitions as a tree.
- `fdisk -l` lists partition tables.
- `mkfs` creates a file system on a partition.
- `mount` attaches a file system to a directory, and `umount` (with no "n") detaches it.

### Key points

- **`df -h`** = free and used space **per mounted file system**. **`du -sh dir`** = space used **by a directory or file**.
- `free -h` = RAM and swap.
- `uptime`, `uname -a`, `hostname`, `whoami`, `id`, `who`, `w`.
- `lsblk`, `fdisk -l`, `mkfs`, `mount`, `umount`.

## Archives and compression

### What happens

**`tar`** bundles many files and directories into **one** file, called an archive (a "tarball"). By itself it doesn't make anything smaller. Its options are letters that are combined:
- `-c` **create** an archive, `-x` **extract** one, `-t` list what's in one.
- `-f` gives the archive's **file name**; it must be followed by the name.
- `-v` **verbose**: print each file name as it's processed.
- `-z` also compresses with **gzip** (the archive is then usually named `.tar.gz`); `-j` compresses with **bzip2**.

So:
- `tar -cvf backup.tar project` creates `backup.tar` from the `project` directory.
- `tar -czvf backup.tar.gz project` does the same and compresses it with gzip.
- `tar -xzvf backup.tar.gz` extracts it.

For single files, `gzip file` compresses it into `file.gz` (replacing the original), and `gunzip file.gz` reverses it. `zip` and `unzip` work with `.zip` files, the format common on Windows.

### Key points

- `tar`: `-c` create, `-x` extract, `-t` list, `-f` file name, `-v` verbose, `-z` gzip, `-j` bzip2.
- `tar -czvf b.tar.gz dir` to create; `tar -xzvf b.tar.gz` to extract.
- `gzip` / `gunzip`; `zip` / `unzip`.

## Networking and remote access

### What happens

**Logging in to another machine.** `ssh rahim@192.168.1.10` opens a secure, encrypted shell on that machine as user `rahim`. SSH uses **TCP port 22**. If the server listens on a different port, add `-p 2222`. Instead of a password, you can log in with a key: `ssh-keygen` creates a key pair, and `ssh-copy-id rahim@192.168.1.10` installs your public key on the server.

**Copying files to another machine.** `scp report.pdf rahim@192.168.1.10:/home/rahim/` copies a file over SSH. Add `-r` to copy a directory. Careful: for `scp` the port option is a capital **`-P`**, unlike `ssh`'s lowercase `-p`. `rsync -avz src/ rahim@host:/backup/` also copies over SSH, but on later runs it only sends the **changes**, which makes it ideal for backups.

**Checking the network:**
- `ip addr` (or the older `ifconfig`) shows this machine's network interfaces and IP addresses. `ip route` shows the routing table.
- `ping host` checks whether a host can be reached.
- `traceroute host` shows every router on the way to a host.
- `dig example.com` and `nslookup example.com` ask DNS for a name's IP address.
- `netstat -tulnp`, or its modern replacement `ss -tulnp`, lists the ports this machine is **listening** on. The letters mean: **t** TCP, **u** UDP, **l** listening only, **n** show numbers instead of names, **p** show which process owns each port.
- `wget URL` downloads a file. `curl URL` sends an HTTP request and prints the response, which is useful for testing web services.

### Key points

- `ssh user@host`: secure remote shell, **TCP 22**; `-p` port; `ssh-keygen`, `ssh-copy-id`.
- `scp file user@host:/path`: copy over SSH; `-r` directories, **`-P`** port. `rsync -avz`: sends only changes.
- `ip addr` / `ifconfig`, `ip route`, `ping`, `traceroute`, `dig`, `nslookup`.
- `netstat -tulnp` / `ss -tulnp`: **listening** TCP/UDP ports with numbers and processes.
- `wget` downloads; `curl` makes HTTP requests.

## Services, scheduled jobs, users and packages

### What happens

**Services.** Programs that run in the background all the time, such as a web server, are **services**. On modern Linux they're managed by **systemd** with the `systemctl` command:
- `systemctl start nginx` starts the service now; `stop` stops it; `restart` restarts it.
- `systemctl status nginx` shows whether it's running, with its latest log lines.
- `systemctl enable nginx` makes it **start automatically at boot**. Note that `enable` doesn't start it now; `start` doesn't make it start at boot.

**Scheduled jobs.** **cron** runs commands on a schedule. `crontab -e` opens your list of scheduled jobs. Each line has **five time fields** and then the command, in this order: **minute, hour, day of month, month, day of week**. A `*` means "every".
- `0 2 * * * /home/rahim/backup.sh` runs at minute 0 of hour 2, every day: **daily at 02:00**.
- `*/5 * * * * /home/rahim/check.sh` runs every 5 minutes (`*/5` = every fifth minute).

**Users and groups:**
- `useradd karim` creates a user; `passwd karim` sets their password; `userdel karim` deletes them.
- `groupadd developers` creates a group.
- `usermod -aG developers karim` adds Karim to the `developers` group. The `-a` (append) matters: without it, `-G` would **replace** all of Karim's other groups.

**Running commands as root.** `sudo command` runs one command as root, if `/etc/sudoers` allows you to. That file should be edited only with `visudo`, which checks it for mistakes before saving, because a broken sudoers file can lock everyone out of sudo. `su -` switches to another user (root, by default) completely, with that user's environment.

**Installing software** uses a **package manager**, which also installs whatever else the program needs:
- Debian and Ubuntu: `apt` (for example, `apt install nginx`), with `dpkg` underneath for single `.deb` files.
- Red Hat, CentOS and Fedora: `dnf` (older: `yum`), with `rpm` underneath for single `.rpm` files.

**Help and the shell:**
- `man ls` shows the manual page for `ls`.
- `history` lists the commands you typed earlier.
- `alias ll='ls -la'` creates a shortcut.
- `echo $PATH` prints the list of directories the shell searches for commands; `export VAR=value` sets an environment variable that programs started from this shell will also see.

### Key points

- `systemctl start/stop/restart/status/enable nginx`; **`enable` = start at boot**.
- `crontab -e`: **minute hour day-of-month month day-of-week command**. `0 2 * * *` = daily 02:00; `*/5 * * * *` = every 5 minutes.
- `useradd`, `passwd`, `userdel`, `groupadd`, `usermod -aG group user` (`-a` = append).
- `sudo cmd` per **/etc/sudoers** (edit with `visudo`); `su -` switch user.
- Packages: `apt` / `dpkg` (Debian, Ubuntu); `yum` / `dnf` / `rpm` (RHEL, CentOS, Fedora).
- `man`, `history`, `alias`, `echo $PATH`, `export VAR=x`.

## Redirection and pipes

### What happens

Every process starts with three open streams (note 17): **standard input** (file descriptor 0, normally the keyboard), **standard output** (1, normally the screen) and **standard error** (2, also the screen, used for error messages). The shell lets you connect these to files or to other commands.

**Sending output to a file:**
- `ls > files.txt` writes the output of `ls` into `files.txt`. If the file already exists, it's **overwritten**.
- `date >> log.txt` **appends** the output to the end of `log.txt`, keeping what was there.

**Reading input from a file:** `sort < names.txt` makes `sort` read from `names.txt` as if it were typed on the keyboard.

**Handling errors.** `>` only redirects standard output. Error messages go to standard error, so they still appear on the screen. To redirect them, use the file descriptor number:
- `find / -name x 2> errors.txt` sends only the errors (descriptor 2) to `errors.txt`.
- `cmd > all.txt 2>&1` sends standard output to `all.txt` and then sends standard error (2) to wherever standard output (1) is going, so **both** end up in the file. `cmd &> all.txt` is a shorter way to write the same thing in bash.
- `cmd > /dev/null` throws the output away, since `/dev/null` discards everything written to it.

**Pipes.** The `|` symbol connects the **output of one command to the input of the next**. For example:

```
grep "404" access.log | wc -l
```

`grep` prints every line of the web server log containing `404`. Instead of going to the screen, those lines go into `wc -l`, which counts them. The result is the **number of requests that got a 404 error**. Pipes let you build complex jobs out of small commands. `cmd | tee out.txt` both shows the output on screen **and** saves it to a file.

**Running commands depending on success.** Every command ends with an **exit status**: 0 means success, anything else means failure.
- `cmd1 && cmd2` runs `cmd2` only if `cmd1` **succeeded**. For example, `make && ./program` runs the program only if it compiled.
- `cmd1 || cmd2` runs `cmd2` only if `cmd1` **failed**.

### Key points

| Syntax | Meaning |
|---|---|
| `cmd > f` | stdout to f (**overwrite**) |
| `cmd >> f` | stdout to f (**append**) |
| `cmd < f` | stdin from f |
| `cmd 2> f` | stderr (fd 2) to f |
| `cmd > f 2>&1` or `cmd &> f` | stdout **and** stderr to f |
| `cmd > /dev/null` | Discard the output |
| `cmd1 \| cmd2` | Pipe: output of cmd1 becomes input of cmd2 |
| `cmd \| tee f` | Show and save |
| `cmd1 && cmd2` / `cmd1 \|\| cmd2` | Run cmd2 only if cmd1 succeeds / fails |

- `grep "404" access.log | wc -l` = number of lines containing 404.

## Shell scripting

### What happens

A **shell script** is a text file of commands that the shell runs one after another, so a task you'd type by hand can be automated. Here's a small script, followed by an explanation of each part:

```bash
#!/bin/bash
# backup.sh: an example script
name="Rahim"
echo "Hello, $name"
today=$(date +%F)
count=$((3 + 4))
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
    echo $i
    i=$((i + 1))
done
```

- **`#!/bin/bash`**, the first line, is the **shebang**. It tells the OS which program should run this script, here `bash`.
- Lines starting with **`#`** are **comments** and are ignored.
- **`name="Rahim"`** creates a variable. There must be **no spaces** around the `=`; `name = "Rahim"` would be read as running a command called `name`.
- **`$name`** uses the variable's value, so `echo "Hello, $name"` prints `Hello, Rahim`.
- **`$(date +%F)`** is **command substitution**: it runs `date +%F` and puts its output (such as `2026-12-19`) into the variable. The older way to write it uses backquotes: `` `date +%F` ``.
- **`$((3 + 4))`** does **arithmetic**, so `count` becomes 7.
- **`if [ -f /etc/passwd ]; then ... elif ...; then ... else ... fi`** is a decision. The part in square brackets is a **test** (explained below); here it checks whether `/etc/passwd` exists and is a regular file. `elif` means "else if", and the block ends with `fi` ("if" backwards). The spaces inside `[ ` and ` ]` are required.
- **`for f in *.log; do ... done`** repeats the body once for every file whose name ends in `.log`, with `f` holding the name each time.
- **`while [ $i -le 3 ]; do ... done`** repeats the body as long as the test is true. Here `i` starts at 1 and goes up by one each time, so it prints 1, 2, 3 and stops.

To run the script, first make it executable with `chmod +x backup.sh` (note 18), then run `./backup.sh`. Or run it without changing permissions: `bash backup.sh`.

### Special variables

When a script is run as `./backup.sh /home docs`, the shell fills in some variables automatically:
- **`$0`** is the script's name: `./backup.sh`.
- **`$1`** is the first argument (`/home`), **`$2`** the second (`docs`), and so on.
- **`$#`** is the **number** of arguments: 2.
- **`$@`** and **`$*`** are all the arguments together.
- **`$?`** is the **exit status** of the last command that ran: **0 means success**.
- **`$$`** is the PID of the shell running the script.
- **`$!`** is the PID of the last command started in the background.

### Tests

Inside `[ ]`, these tests are available:
- Files: `-f file` (a regular file exists), `-d dir` (a directory exists), `-e path` (anything exists at that path), `-r`, `-w`, `-x` (the file is readable, writable, executable).
- Strings: `-z str` (the string is empty), `-n str` (it's not empty), `a = b` (equal), `a != b` (not equal).
- Numbers use letters instead of symbols, because `<` and `>` mean redirection to the shell: `-eq` (equal), `-ne` (not equal), `-lt` (less than), `-le` (less or equal), `-gt` (greater than), `-ge` (greater or equal).

### More scripting features

- **`read name`** waits for the user to type a line, and stores it in the variable `name`.
- **`export VAR`** makes a variable visible to programs started from the script (child processes). Without `export`, only the script itself sees it.
- **`case`** chooses between several options:
  ```bash
  case $answer in
      yes) echo "OK" ;;
      no)  echo "Cancelled" ;;
      *)   echo "Please type yes or no" ;;
  esac
  ```
  Each option ends with `;;`, `*` matches anything else, and the block ends with `esac` ("case" backwards).
- **Functions**: `greet() { echo "Hi $1"; }` defines a function, and `greet Rahim` calls it, printing `Hi Rahim`. Inside a function, `$1` is the function's own first argument.
- **Quoting**: **double quotes** still replace variables, so `"$HOME"` becomes `/home/rahim`. **Single quotes** keep text exactly as typed, so `'$HOME'` prints `$HOME`.

### Startup files and shells

When bash starts, it runs some files automatically, which is where people put their aliases and settings:
- `~/.bashrc` runs for **every interactive shell** (every new terminal window).
- `~/.bash_profile` or `~/.profile` runs for **login shells** (when you log in).
- `/etc/profile` runs for **all users'** login shells.

There are several shells:
- `sh` is the original **Bourne shell**.
- `bash` is the **Bourne Again shell**, the default on Linux.
- `zsh` has been the default on macOS since Catalina.
- Others include `csh` and `tcsh`, `ksh` and `fish`.

`echo $SHELL` shows your shell, and `chsh` changes it.

### Key points

- **Shebang** `#!/bin/bash` names the interpreter. Run with `chmod +x s.sh; ./s.sh` or `bash s.sh`.
- `name="x"` (**no spaces** around `=`); `$name`; `$(cmd)` command substitution; `$((3 + 4))` arithmetic.
- `if [ test ]; then … elif …; else … fi`; `for … in …; do … done`; `while [ … ]; do … done`; `case … esac`.
- **`$0`** script name, **`$1`** first argument, **`$#`** number of arguments, `$@` / `$*` all arguments, **`$?`** exit status (0 = success), `$$` shell PID, `$!` last background PID.
- Tests: `-f` file, `-d` directory, `-e` exists, `-r -w -x`, `-z` empty, `-n` not empty, `=`, `!=`; numbers `-eq -ne -lt -le -gt -ge`.
- `read`, `export`, functions `f() { …; }`.
- **Double quotes** expand variables; **single quotes** keep text literal.
- `~/.bashrc` (every interactive shell), `~/.bash_profile` / `~/.profile` (login), `/etc/profile` (all users).
- Shells: `sh`, **`bash`** (Linux default), **`zsh`** (macOS default), `csh`/`tcsh`, `ksh`, `fish`.

## Run levels, systemd targets and kernel modules

### What happens

Linux can boot into different **modes**, for example a full graphical desktop, or text-only, or a minimal mode for repairs. Older systems called these **run levels** and numbered them. systemd calls them **targets**:

| Run level | Mode | systemd target |
|---|---|---|
| 0 | Halt (power off) | `poweroff.target` |
| 1 | Single user, for repairs | `rescue.target` |
| 3 | Multi-user, text only | `multi-user.target` |
| 5 | Multi-user, graphical | `graphical.target` |
| 6 | Reboot | `reboot.target` |

`systemctl get-default` shows which target the system boots into. `systemctl isolate rescue.target` switches to rescue mode right now.

Much of the kernel's driver code is in **kernel modules**: pieces that can be loaded into the running kernel and removed again, without rebooting.
- `lsmod` lists the loaded modules.
- `modprobe name` loads a module, along with any other modules it depends on.
- `insmod file` loads one module file, without handling dependencies.
- `rmmod name` removes a module.
- `modinfo name` shows information about a module.

### Key points

- Run levels / targets: **0** poweroff, **1** rescue (single user), **3** multi-user text, **5** graphical, **6** reboot. `systemctl get-default`, `systemctl isolate`.
- Modules: `lsmod` list, **`modprobe`** load with dependencies, `insmod` load one file, `rmmod` remove, `modinfo` info.

## Text editors

### What happens

On servers there's usually no graphical editor, so you need a terminal editor.

**vi** (and its improved version **vim**) is on almost every UNIX system. It confuses beginners because it has **modes**, and the same key does different things in different modes:

- When vi opens a file, it's in **normal mode**. Keys are **commands**, not text. For example, `dd` deletes the current line, `yy` copies it, `p` pastes, `u` undoes, and `/word` searches for `word`.
- To type text, switch to **insert mode** with `i` (insert before the cursor), `a` (append after the cursor) or `o` (open a new line below). Now keys type text. Press **Esc** to go back to normal mode.
- From normal mode, typing `:` opens **command-line mode** at the bottom of the screen, for commands such as:
  - `:w` save (write).
  - `:q` quit. It refuses if there are unsaved changes.
  - `:wq` save and quit. `ZZ`, typed in normal mode, does the same.
  - `:q!` quit **without saving**, throwing away the changes.

**nano** is simpler: you just type, and the commands are listed at the bottom of the screen. `Ctrl+O` saves and `Ctrl+X` exits.

### Key points

- **vi/vim modes:** **normal** (commands; the default), **insert** (`i`, `a`, `o`; `Esc` to leave), **command-line** (`:`).
- `:w` save, `:q` quit, **`:wq`** or `ZZ` save and quit, **`:q!`** quit without saving.
- `dd` delete line, `yy` copy line, `p` paste, `u` undo, `/text` search.
- **nano:** `Ctrl+O` save, `Ctrl+X` exit.

## Revision sheet

| Command | Does |
|---|---|
| `pwd`, `cd`, `ls -la`, `ls -lh` | Where am I, move, list all incl. hidden / human sizes |
| `mkdir -p a/b`, `rmdir`, `rm -rf dir` | Make nested dirs, remove empty dir, remove recursively (dangerous) |
| `cp -r`, `mv`, `touch`, `ln -s target link` | Copy, move/rename, empty file / update time, symbolic link |
| `cat`, `less`, `head -n 20`, `tail -f log` | Show, page, first lines, follow a growing log |
| `wc -l`, `sort`, `uniq -c`, `cut -d: -f1`, `awk`, `sed 's/a/b/g'` | Count lines, sort, count duplicates, extract fields, text processing |
| `grep pattern file` | `-i` ignore case, `-v` invert, `-r` recursive, `-n` line numbers, **`-c` count**, `-l` file names, `-w` whole word, `-E` extended regex |
| `find /var -name "*.log" -size +100M -mtime -7 -type f` | Search the live file system; `-exec rm {} \;` |
| `locate`, `which`, `whereis` | Database search, path of command, binary + man page |
| `ps aux` / `ps -ef` | **Snapshot** of processes |
| `top` / `htop` | **Live** view |
| `kill PID` / `kill -9 PID` | **SIGTERM (15)** polite / **SIGKILL (9)** can't be caught; `killall`, `pkill` |
| `nice -n 10 cmd`, `renice` | Priority −20 (highest) to 19 (lowest) |
| `cmd &`, `jobs`, `fg`, `bg`, `nohup` | Background, list, foreground, resume in background, survive logout |
| `df -h` / `du -sh dir` | **Free space per file system** / **space used by a directory** |
| `free -h` | RAM and swap |
| `uptime`, `uname -a`, `hostname`, `whoami`, `id`, `who`, `w` | Load, kernel, name, user, IDs, logged-in users |
| `tar -czvf b.tar.gz dir`, `tar -xzvf b.tar.gz` | Create / extract (`-c -x -t -z -j -f -v`) |
| `ssh user@host` | Remote shell, **TCP 22**; `-p` port |
| `scp`, `rsync -avz` | Copy over SSH (`-P` port) / incremental sync |
| `ip addr`, `ip route`, `ping`, `traceroute`, `dig`, `nslookup` | Network config and tests |
| `netstat -tulnp` / `ss -tulnp` | **Listening** ports with processes |
| `wget`, `curl` | Download / HTTP requests |
| `mount`, `umount`, `lsblk`, `fdisk -l`, `mkfs` | File systems and disks |
| `systemctl start/stop/restart/status/enable` | Services; `enable` = at boot |
| `crontab -e` | `min hour dom month dow cmd`; `0 2 * * *` daily 02:00; `*/5 * * * *` every 5 min |
| `useradd`, `usermod -aG`, `passwd`, `userdel`, `groupadd` | Users and groups |
| `sudo`, `visudo`, `su -` | Run as root per sudoers / edit sudoers safely / switch user |
| `apt`/`dpkg`; `yum`/`dnf`/`rpm` | Packages: Debian/Ubuntu; RHEL/CentOS/Fedora |
| `>`, `>>`, `<`, `2>`, `2>&1`, `\|`, `tee`, `&&`, `\|\|` | Overwrite, append, input, errors, both, pipe, show + save, if success, if failure |
| Signals | 1 HUP, 2 INT (Ctrl+C), 9 KILL, 15 TERM, 19 STOP, 20 TSTP (Ctrl+Z) |
| Script variables | `$0` name, `$1` arg, `$#` count, `$?` exit status, `$$` PID, `$!` last bg PID |
| Process states | R, S, D (disk I/O), T, Z (zombie) |
| Targets | 0 poweroff, 1 rescue, 3 multi-user, 5 graphical, 6 reboot |
| Modules | `lsmod`, `modprobe`, `insmod`, `rmmod`, `modinfo` |
| vi | `i` insert, `Esc`, `:w`, `:q`, `:wq`/`ZZ`, `:q!`, `dd`, `yy`, `p`, `u` |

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
