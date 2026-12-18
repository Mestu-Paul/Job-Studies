# 21. Protection and Security

Each topic has two parts. **What happens** explains the idea in full sentences and follows one example step by step. **Key points** is the short list to remember for the exam. The **Revision sheet** at the end is the compact version for the last days before the exam.

Malware, cryptography and network attacks are covered in detail in the Computer Security topic (`BB-AD-ICT-2026/02-Computer-Security/`). This note covers the OS side.

## Protection vs security

### What happens

These two words sound alike, but they mean different things.

**Protection** is about the **inside** of the system. Many processes and users share one computer: its files, memory, CPU and devices. Protection is the set of **mechanisms** that decide which process or user may use which resource, and in what way. For example: Karim's process may read his own files but not Rahim's; a user program may not write into the kernel's memory.

**Security** is about defending the system against **attacks**, from outside or inside: someone breaking in, stealing data, changing data or making the system unusable. Security is the bigger goal, and protection is one of the tools it's built on. Perfect protection mechanisms are useless if, for example, an attacker simply steals an administrator's password.

### Key points

- **Protection** = **internal** mechanisms that control which processes and users can access which resources.
- **Security** = defending the system against **external and internal attacks**. Protection is one of its tools.

## Goals and principles of protection

### What happens

The goal of protection is to stop each process from using resources it isn't allowed to use, and to catch errors where components of the system meet, before one faulty part damages another. A few principles guide how this is designed.

**Mechanism vs policy.** A **mechanism** is **how** something is enforced, such as the rwx permission bits or ACLs (note 18). A **policy** is **what** is decided, such as "only the accounts department may read the payroll file". Keeping them separate means a policy can change (the HR team also needs access now) without changing the mechanism.

**Principle of least privilege.** Every program, user and system should get **only the privileges it needs** to do its job, and no more. A web server only needs to read its web files, so it shouldn't run as root. Then if an attacker takes over the web server, or it has a bug, the damage is limited to what the web server could do.

**Compartmentalization.** Each component is protected separately, with its own permissions, so that a problem in one part doesn't spread to others.

**Need-to-know principle.** A process should be able to reach only the resources it needs **right now**, at this moment of its work, not everything it might ever need.

**Defense in depth.** Several layers of protection are used, one behind another, so that breaking through one layer isn't enough.

### Key points

- **Mechanism** = **how** (rwx bits, ACLs). **Policy** = **what** (who may read the payroll file). Keep them separate.
- **Least privilege:** only the privileges needed, no more.
- **Compartmentalization:** each component protected separately.
- **Need-to-know:** only the resources needed at the moment.
- **Defense in depth:** several layers.

## Protection rings

### What happens

The most basic protection comes from the **CPU itself**. The CPU has **privilege levels**, called **rings**. Code running in **ring 0**, the innermost ring, can do anything: run every instruction, reach all memory, control devices. Code in outer rings is restricted.

Intel x86 CPUs have four rings, 0 to 3, but operating systems use only two of them:
- **Ring 0 = kernel mode**, where the OS kernel runs.
- **Ring 3 = user mode**, where normal programs run.

A user program in ring 3 can't just jump into ring 0. The only ways in are **controlled gates**: a **system call**, an **interrupt** or a **trap** (note 17). Each of these jumps to a fixed place in the kernel that the OS chose, never to an address the program picks. So a program can ask the kernel for a service, but it can't run kernel code of its own choosing.

**Hypervisors**, which run virtual machines, need to control even the kernels of the guest OSes. So modern CPUs (with Intel VT-x or AMD-V) provide a level more privileged than ring 0, sometimes called **ring −1**.

**ARM** CPUs, used in phones, use **exception levels** instead of rings, where a higher number means more privilege:
- **EL0:** user applications.
- **EL1:** the OS kernel.
- **EL2:** the hypervisor.
- **EL3:** the secure monitor (TrustZone).

### Key points

- Rings: **ring 0** = most privileged. x86 has 4 rings; OSes use **ring 0 = kernel mode**, **ring 3 = user mode**.
- Hypervisors: **ring −1** (VT-x, AMD-V).
- ARM exception levels: **EL0** apps, **EL1** kernel, **EL2** hypervisor, **EL3** secure monitor (TrustZone).
- Moving to a more privileged level only through **system calls, interrupts, traps**.

## Domains of protection

### What happens

To describe protection in general, the theory uses two ideas.

**Objects.** A computer system is a collection of **objects**. Some are hardware: the CPU, memory segments, printers, disks. Some are software: files, programs, semaphores. Each object has a unique name and a set of operations that make sense for it: a file can be read and written, a printer can print, a program can be executed.

**Domains.** A **domain** is a set of **access rights**. Each access right is a pair: an object, and the set of operations allowed on it. For example, <file F, {read, write}> means "may read and write file F". A process always runs **in** some domain, and the domain decides what the process may do.

What counts as a domain depends on the system:
- Each **user** can be a domain. This is the usual case: your user ID decides what you may access.
- Each **process** can be a domain.
- Even each **procedure** (function) can be a domain.

The link between a process and its domain can be:
- **Static:** the process's rights are fixed for its whole life.
- **Dynamic:** the process can **switch** to a different domain while it runs.

UNIX gives a clear example of switching. When Karim runs `passwd`, his process normally has only Karim's rights. But `passwd` has the **setuid** bit (note 18), so while running it, the process switches into the domain of the file's owner, root. That lets it update `/etc/shadow`, which Karim himself could never change. When `passwd` ends, so does the extra power.

### Key points

- **Object** = hardware or software resource with a unique name and a set of operations.
- **Domain** = a set of **access rights**; an access right = **<object, rights-set>**, e.g. <file F, {read, write}>.
- A domain can be a **user**, a **process** or a **procedure**.
- **Static** association: fixed rights. **Dynamic**: the process can **switch domains** (UNIX **setuid**: `passwd` runs as root).

## The access matrix

### What happens

All the access rights in a system can be drawn as one big table, the **access matrix**. Each **row** is a domain, each **column** is an object, and each cell lists the operations a process in that domain may perform on that object. An empty cell means no access.

| | F1 | F2 | F3 | Printer |
|---|---|---|---|---|
| D1 | read | | read | |
| D2 | | | | print |
| D3 | | read | execute | |
| D4 | read, write | | read, write | |

Read it like this: a process in domain D1 may read files F1 and F3 and do nothing else. D2 may only print. D3 may read F2 and execute F3. D4 may read and write F1 and F3.

The matrix can also control **changes to itself**, using extra kinds of rights:

- **switch:** domains can be listed as columns too. If cell (D1, D2) holds "switch", a process in D1 may move into domain D2.
- **copy:** written with a star, such as **read\***. A process holding read\* on an object may copy the read right into another domain's cell **in the same column**, sharing its access. There are two variants: with **transfer**, the right moves to the other domain and the original is removed; with **limited copy**, the copied right has no star, so it can't be copied again.
- **owner:** a process whose domain has "owner" on an object may add or remove **any** right in that object's column, meaning it decides who may access the object.
- **control:** if cell (Di, Dj) holds "control", a process in Di may **remove** rights from domain Dj's row.

### Key points

- **Access matrix:** **rows = domains**, **columns = objects**; each cell = the allowed operations.
- **switch:** may move from Di to Dj.
- **copy (\*):** may copy the right to other domains in the same column. Variants: **transfer** (move it), **limited copy** (copy can't be copied again).
- **owner:** may add or remove any right in that column.
- **control:** may remove rights from another domain's row.

## Storing the access matrix

### What happens

A real system has thousands of users and millions of files, and most users have no rights to most files. So the matrix would be enormous and almost entirely empty (**sparse**). Nobody stores it as a full table. There are four ways to store it.

**Global table.** Store only the non-empty cells, as a list of triples <domain, object, rights>. Simple, but the list is far too large to keep in memory, and it's hard to group things (for example, to say "everyone may read this file" you'd need one triple per domain).

**Access-control list (ACL): store by column.** For each **object**, keep a list of the domains that have any rights to it, with their rights. This is the **column** of the matrix, kept with the object. For example, the ACL of `payroll.xlsx` might say "Rahim: read, write; accounts group: read". It's easy to see and change who can reach a given object. The cost is that on every access, the OS must search the object's list for the process's domain. ACLs are what file systems use: NTFS uses them, and Linux has them too (`setfacl`, note 16).

**Capability list: store by row.** For each **domain**, keep a list of the objects it can access, with the rights. This is the **row** of the matrix, kept with the domain. Each entry is called a **capability**: a protected, unforgeable "ticket" that names an object and the rights over it. Holding the capability **is** the proof of permission, so checks are fast: there's no list to search. The problem is **revocation**, taking access away: the capabilities for one object are scattered across many domains' lists, so finding and removing them all is hard. Capabilities are used in the Mach and Hydra systems, in **Linux capabilities** (which split root's powers into separate pieces, such as `CAP_NET_ADMIN` for network configuration, so a program can get one power without full root), and in **Android permissions**.

**Lock–key.** A compromise between the two. Each object has a list of **locks** (unique bit patterns), and each domain has a list of **keys**. A process may access an object if one of its domain's keys matches one of the object's locks. Taking access away is easy: change the lock, and the old keys stop working.

**What real systems do.** Most systems **combine** ACLs and capabilities. When a process **opens** a file, the OS checks the file's ACL once. If access is allowed, it returns a **file descriptor** (note 16). The file descriptor then works like a capability: later reads and writes just present it, without checking the ACL again.

### Revoking access

Taking rights away raises several questions. Should it happen **immediately** or later? Should it apply to **some** users (selective) or **everyone** (general)? Should it remove **some** rights (partial) or **all** of them (total)? Is it **temporary** or **permanent**?

With an ACL, revocation is easy: just delete the entry from the object's list. With capabilities it's hard, because the capabilities are spread around. Systems use several methods for it:
- **Reacquisition:** capabilities are deleted regularly, and processes must ask for them again.
- **Back-pointers:** each object keeps pointers to all of its capabilities.
- **Indirection:** capabilities point to a table entry, not directly to the object, so deleting the entry cancels them all.
- **Keys:** as in the lock–key scheme.

### Key points

| Method | Stores | Pros / cons |
|---|---|---|
| **Global table** | Triples <domain, object, rights> | Simple; too big; grouping is hard |
| **ACL** | Each **column** with its **object** | Easy to see and change access to an object; search on every access. Files (NTFS, `setfacl`) |
| **Capability list** | Each **row** with its **domain**; a capability = unforgeable ticket | Fast checks; **hard to revoke**. Mach, Hydra, Linux capabilities (`CAP_NET_ADMIN`), Android permissions |
| **Lock–key** | Locks on objects, keys in domains | Compromise; easy revocation (change the lock) |

- Real systems: check the **ACL** at `open()`; the **file descriptor** then acts as a **capability**.
- Revocation questions: immediate/delayed, selective/general, partial/total, temporary/permanent. Easy with ACLs; hard with capabilities (reacquisition, back-pointers, indirection, keys).

## Access control models

### What happens

There are a few overall approaches to **who decides** what access is allowed.

**DAC (Discretionary Access Control).** The **owner** of an object decides who may access it, "at their discretion". If Rahim owns a file, he can run `chmod` to let anyone read it. UNIX rwx permissions and Windows ACLs are DAC. It's flexible, but it depends on every owner making good choices.

**MAC (Mandatory Access Control).** A **system-wide policy**, set by administrators, decides access, and owners **can't override** it. Users and objects get **labels**, such as Top Secret, Secret or Unclassified, and the system enforces rules between them, for example "a user cleared for Secret can't read a Top Secret file", no matter what the file's owner wants. It's used in military and government systems. On Linux, **SELinux** and **AppArmor** add MAC; Windows has **Mandatory Integrity Control**.

**RBAC (Role-Based Access Control).** Permissions are given to **roles**, not to individual users. In a bank, there might be roles such as Teller, Manager and Auditor, each with its own set of permissions. Each user is then assigned one or more roles. When someone changes jobs, you change their role instead of editing hundreds of permissions. It fits how organizations work and supports least privilege. Solaris 10, many databases and enterprise systems use RBAC.

**ABAC (Attribute-Based Access Control).** Decisions are based on **attributes** of the user, the resource and the situation, such as department, time of day or location. For example: "staff of the loans department may view loan files, but only during office hours and only from the office network".

### Key points

- **DAC:** the **owner** decides. UNIX rwx, Windows ACLs.
- **MAC:** a **system-wide policy** decides; owners can't override. Labels (Top Secret, Secret). Military; **SELinux**, **AppArmor**, Windows Mandatory Integrity Control.
- **RBAC:** permissions go to **roles**; users get roles. Easy to manage; supports least privilege.
- **ABAC:** decisions based on attributes (department, time, location).

## Other protection mechanisms

### What happens

- **Sandboxing.** A program is run with strictly limited access, for example no access to the file system and no network, so that even if it's malicious or gets taken over, it can do very little harm. Web browsers run each website's code in a sandbox, every Android app runs in its own sandbox, and Linux's `seccomp` limits which system calls a process may make.
- **Code signing.** Programs are **digitally signed** by their developer. Before running a program or loading a driver, the OS checks that the signature is valid, which proves who made the program and that it hasn't been changed since. Examples: Windows driver signing, macOS Gatekeeper, and iOS, which runs only signed apps.
- **Language-based protection.** The programming language or its runtime enforces access rules itself. Java is the classic example: its **type safety** stops a program from treating memory as the wrong type, the JVM's **bytecode verifier** checks code before running it, **class loaders** keep code from different sources apart, and **stack inspection** checks the permissions of every method in the call chain before a sensitive operation.
- **System integrity protection.** Even root can't modify the core system files. macOS **SIP** works this way, so that malware that gains root still can't change the OS itself.

### Key points

- **Sandboxing:** strictly limited access (browsers, Android apps, Linux `seccomp`).
- **Code signing:** the OS checks the digital signature before running (Windows driver signing, macOS Gatekeeper, iOS).
- **Language-based protection:** Java type safety, bytecode verifier, class loaders, stack inspection.
- **System integrity protection:** even root can't change core system files (macOS SIP).

## Security goals and violations

### What happens

Security is usually described with three goals, the **CIA triad**:
- **Confidentiality:** only authorized people can **read** the data. Broken when a customer database is stolen.
- **Integrity:** data isn't **changed** without authorization. Broken when someone alters account balances.
- **Availability:** the system is **usable** when it's needed. Broken when an attack takes the bank's website offline.

Two more goals are often added: **authentication** (being sure who a user really is) and **non-repudiation** (someone who did something can't later deny it, for example because they digitally signed it).

The kinds of security violations follow from these goals:
- **Breach of confidentiality:** reading or stealing data without permission.
- **Breach of integrity:** changing data without permission.
- **Breach of availability:** destroying data, or vandalism.
- **Theft of service:** using resources without permission, for example running a cryptocurrency miner on someone else's server.
- **Denial of service (DoS):** stopping legitimate users from using the system.

Security has to be applied at **four levels**, because an attacker will use the weakest one:
- **Physical:** locked server rooms, so nobody can just walk off with a disk.
- **Network:** firewalls and encryption.
- **Operating system:** protection, authentication, updates.
- **Application:** secure programs without exploitable bugs.

On top of these is the **human** factor. **Phishing** (fake emails that trick people into giving away passwords) and **social engineering** (manipulating people, for example by phoning and pretending to be IT support) are often the easiest way in. People are usually the weakest link.

### Key points

- **CIA triad:** **confidentiality** (only authorized reading), **integrity** (no unauthorized changes), **availability** (usable when needed). Plus **authentication** and **non-repudiation**.
- Violations: breach of confidentiality, integrity, availability; **theft of service**; **DoS**.
- Four levels: **physical, network, operating system, application**, plus the **human** factor (phishing, social engineering), often the weakest link.

## Program threats

### What happens

These are threats that come from **programs**, whether malicious programs or bugs in legitimate ones.

**Trojan horse.** A program that **looks useful**, and may even work, but secretly does something harmful as well. A classic example is **login spoofing**: a program that draws a fake login screen exactly like the real one. A user types their user name and password, the fake program records them, shows "wrong password" and then starts the real login screen, so the user doesn't notice anything.

**Trap door (back door).** A hidden way in, deliberately left in a program by its programmer, that **bypasses normal security**. For example, a login program that lets anyone in who types a particular secret user name.

**Logic bomb.** Code hidden in a program that does nothing until a certain **condition** is met, and then does damage. For example, code written by a programmer that deletes the company's files on a certain date, or when the programmer's name is removed from the payroll.

**Buffer overflow (stack overflow).** This is a **bug** that an attacker can exploit. A program reserves, say, 100 bytes on the stack for a user's input, but doesn't check the length of what it receives. The attacker sends 300 bytes. The extra bytes overwrite whatever is stored on the stack after the buffer, including the **return address**: the address the function will jump back to when it finishes. The attacker fills the input with their own machine code and sets the return address to point at it. When the function returns, the CPU jumps into the attacker's code. Several defenses work against this:
- **Bounds checking:** the program checks the length before copying.
- **Stack canaries:** a secret value is placed just before the return address. If an overflow overwrites the return address, it overwrites the canary too, and the program detects this before returning.
- **NX bit / DEP (Data Execution Prevention):** the stack and heap are marked as **not executable**, so the CPU refuses to run code placed there.
- **ASLR (Address Space Layout Randomization):** the stack, heap and libraries are placed at random addresses each time the program runs, so the attacker can't know which address to jump to.

**Virus.** Code that **attaches itself** to a legitimate program or file. When that program is run, the virus runs too, and copies itself into other programs or files. A virus needs a **host** to live in, and usually needs a **user action** (running the infected program) to spread.

**Worm.** A **standalone** program, needing no host, that spreads **by itself** across a network by exploiting weaknesses in systems. It copies itself from machine to machine without anyone running it. The **Morris worm** of 1988 was the first famous example.

**Others:**
- **Spyware** secretly collects data about the user.
- **Ransomware** encrypts the user's files and demands payment to unlock them.
- A **rootkit** hides itself deep in the OS so that it keeps privileged access without being detected.

### Key points

| Threat | Definition |
|---|---|
| **Trojan horse** | Looks useful, secretly harmful (**login spoofing**) |
| **Trap door / back door** | Hidden entry left by the programmer, bypasses security |
| **Logic bomb** | Harm only when a condition is met (a date, a name removed from payroll) |
| **Buffer / stack overflow** | Write past a buffer to overwrite the return address and run injected code. Defenses: bounds checking, **stack canaries**, **NX bit / DEP**, **ASLR** |
| **Virus** | Attaches to a program; spreads when it runs; needs a host and user action |
| **Worm** | Standalone; spreads **by itself** over the network (Morris worm, 1988) |
| **Spyware / ransomware / rootkit** | Collects data / encrypts and demands payment / hides in the OS |

## System and network threats

### What happens

- **Port scanning.** Before attacking, an attacker probes a host's network ports to find out which services are running and which might be weak. `nmap` is the standard tool. A scan isn't an attack in itself, but it's often the first step of one.
- **Denial of service (DoS).** The attacker floods a system with so much traffic or so many requests that real users can't use it. In a **DDoS (distributed denial of service)**, the flood comes from thousands of machines at once, usually a **botnet**: a network of computers the attacker has taken over.
- **Zombie systems.** Those taken-over computers are called **zombies**. Their owners usually don't know, and the attacker uses them for DDoS attacks, spam, or to hide where an attack is really coming from.
- **Privilege escalation.** An attacker who gets in as an ordinary user exploits a bug to gain **more rights** than allowed, typically going from a normal user to root.

### Key points

- **Port scanning:** probe ports to find services and weaknesses (`nmap`).
- **DoS:** overload the system; **DDoS** uses many machines (a **botnet**).
- **Zombie:** a compromised host controlled by an attacker.
- **Privilege escalation:** gaining more rights than allowed (user → root).

## User authentication

### What happens

Before giving a user any rights, the OS must be sure **who they are**. This is **authentication**. There are three kinds of proof, called **factors**:
- **Something you know:** a password or PIN.
- **Something you have:** a phone, a smart card or a hardware security key.
- **Something you are:** a fingerprint or face scan (**biometrics**).

Using **two or more different** factors is **multi-factor authentication (MFA)**, or **2FA** with two. For example, a password plus a code sent to your phone. A stolen password alone is then not enough.

**How passwords are stored.** The OS must never store passwords as plain text, or anyone who reads the file gets every password. Instead it stores a **hash** of each password. A hash is a **one-way function**: easy to compute from the password, but practically impossible to reverse. When you log in, the OS hashes what you typed and compares it with the stored hash.

There's still a weakness. If two users have the same password, they'd have the same hash. And an attacker could compute the hashes of millions of common passwords in advance (a **rainbow table**) and just look stolen hashes up. So the OS adds a **salt**: a random value, different for each user, that is mixed into the password before hashing and stored next to the hash. Now identical passwords produce different hashes, and precomputed tables are useless, because they'd have to be rebuilt for every possible salt. On Linux, salted hashes are kept in `/etc/shadow` (note 18), using SHA-512 or yescrypt. On Windows they're in the **SAM** database.

**One-time passwords (OTP)** can be used only for **one** login. Examples are SMS codes and the six-digit codes from authenticator apps, which change every 30 seconds (**TOTP**, time-based one-time password). Even if someone sees the code, it's useless a moment later.

**Password attacks and defenses.** Attackers try to get passwords by guessing, by **brute force** (trying every possible combination), by **dictionary attacks** (trying common words and known leaked passwords), by **shoulder surfing** (watching someone type), and by **sniffing** (capturing them from network traffic). Defenses include requiring **long passwords**, **locking the account** after several failed attempts, and **password aging** (forcing a change after some time).

### Key points

- Factors: **something you know** (password, PIN), **something you have** (phone, smart card, key), **something you are** (biometrics). Two or more = **MFA / 2FA**.
- Passwords stored as a **hash** (one-way), with a random **salt** per user so identical passwords differ and **rainbow tables** fail. Linux `/etc/shadow` (SHA-512, yescrypt); Windows **SAM**.
- **OTP:** valid for one login (SMS, authenticator apps, **TOTP**).
- Attacks: guessing, **brute force**, **dictionary**, shoulder surfing, sniffing. Defenses: long passwords, **account lockout**, password aging.

## OS security features

### What happens

**Limiting administrator power.**
- On Windows, **UAC (User Account Control)** makes even administrators run normally with **standard rights**. When a program needs admin rights, a prompt asks for consent first. So malware running in the user's session can't silently gain full control.
- On Linux, **`sudo`** does a similar job. The user works as a normal user and runs single commands as root when needed, as allowed by `/etc/sudoers`, and each use is logged.
- **SELinux** and **AppArmor** add mandatory access control to Linux (see above). SELinux uses **labels** on every process and file and is used by RHEL and Fedora. AppArmor uses **profiles based on file paths** and is used by Ubuntu.

**Encryption.** If a laptop is stolen, file permissions don't help, because the thief can read the disk from another computer. **Full-disk encryption** protects against that: **BitLocker** on Windows, **LUKS** on Linux, **FileVault** on macOS. On Windows, **EFS** can also encrypt individual files on NTFS.

**Hardware support.** A **TPM (Trusted Platform Module)** is a security chip on the motherboard. It stores encryption keys safely (BitLocker can keep its key there) and **measures** the boot process, recording what code was loaded. **Secure Boot** allows only **digitally signed** boot loaders and kernels to run, which blocks malware that tries to load before the OS ([note 02](02-boot-process.md)).

**Network and malware defenses.** A **firewall** filters network traffic according to rules. Windows has Windows Defender Firewall; Linux has `iptables` / `nftables`, with friendlier front-ends `ufw` (Ubuntu) and `firewalld` (RHEL). **Antivirus** software such as Windows Defender detects malware in two ways: **signature-based**, matching known malware patterns, and **behavior-based (heuristic)**, spotting suspicious actions.

**Audit logs** record security events, such as logins, failed logins and permission changes, so that attacks can be detected and investigated. On Windows this is the Security log in Event Viewer; on Linux, `/var/log/auth.log` and the `auditd` service (note 17).

**Security ratings.** The US Department of Defense's old **Orange Book (TCSEC)** rated how secure a system was, from **D** (minimal protection) through **C1, C2, B1, B2, B3** up to **A1** (verified design). It has been replaced by the international **Common Criteria**, which rates systems at evaluation assurance levels **EAL 1 to 7**.

### Key points

| Feature | What it does |
|---|---|
| **UAC** (Windows) | Admins run with standard rights; prompt before elevation |
| `sudo` (Linux) | Run one command as root, logged, per `/etc/sudoers` |
| **SELinux / AppArmor** | Linux MAC: SELinux labels (RHEL, Fedora); AppArmor path-based profiles (Ubuntu) |
| **BitLocker / LUKS / FileVault** | Full-disk encryption: Windows / Linux / macOS |
| **EFS** | Windows per-file encryption on NTFS |
| **TPM** | Chip that stores keys and measures the boot |
| **Secure Boot** | Only signed boot loaders and kernels run |
| **Firewall** | Filters traffic: Windows Defender Firewall; `iptables` / `nftables`, `ufw`, `firewalld` |
| **Antivirus** | Signature-based and behavior-based (heuristic) detection |
| **Audit logs** | Windows Security log; Linux `/var/log/auth.log`, `auditd` |
| **Orange Book (TCSEC)** | D, C1, C2, B1, B2, B3, A1 (highest); replaced by **Common Criteria** (EAL 1–7) |

## Intrusion detection

### What happens

Prevention never stops every attack, so systems also try to **detect** attacks while they happen.

An **IDS (intrusion detection system)** watches activity and **raises an alert** when it sees an attack. An **IPS (intrusion prevention system)** goes one step further and also **blocks** the attack automatically.

There are two ways to recognize an attack:
- **Signature-based detection** compares activity with a database of **known attack patterns**, the same way antivirus software matches malware signatures. It's accurate for known attacks, but it **can't detect new ones** that aren't in the database yet.
- **Anomaly detection** first learns what **normal** behavior looks like on the system, then flags anything that's **different**: for example, a user who normally logs in during the day suddenly downloading gigabytes at 3 a.m. It can catch new, never-seen-before (**zero-day**) attacks. But unusual isn't always malicious, so it raises more **false positives** (alarms about harmless activity).

An IDS can watch from two places:
- A **host-based IDS (HIDS)** runs on one machine and watches its files, logs and processes. Examples are OSSEC, and Tripwire, which detects changes to important files by checking them against stored checksums.
- A **network-based IDS (NIDS)** watches the network traffic of many machines. Examples are Snort and Suricata.

A **honeypot** is a **decoy** system set up to look like a real, attractive target. It has no real users, so anyone who connects to it is probably an attacker. Watching what they do there reveals their methods without risking real systems.

### Key points

- **IDS** detects and alerts; **IPS** also blocks.
- **Signature-based:** known patterns; can't detect new attacks. **Anomaly-based:** learns normal behavior; catches **zero-day** attacks but more **false positives**.
- **HIDS** (one host: OSSEC, Tripwire) vs **NIDS** (network: Snort, Suricata).
- **Honeypot:** a decoy that attracts attackers to study them.

## Revision sheet

| Term | Remember |
|---|---|
| Protection vs security | Internal access control vs defense against attacks |
| Mechanism vs policy | How vs what |
| Least privilege | Only the privileges needed, nothing more |
| Rings | Ring 0 = kernel, ring 3 = user (x86 has 4 rings; OSes use 2) |
| Domain | Set of <object, rights>; UNIX setuid = domain switch |
| Access matrix | Rows = domains, columns = objects; rights: copy (\*), owner, control, switch |
| ACL | Column of the matrix, stored per object; easy revocation |
| Capability list | Row of the matrix, stored per domain; fast checks, hard revocation |
| Lock–key | Objects have locks, domains have keys |
| DAC / MAC / RBAC | Owner decides / system policy decides (SELinux) / permissions via roles |
| Trojan / trap door / logic bomb | Disguised harm / hidden entry / triggered by condition |
| Virus vs worm | Needs a host program vs spreads by itself |
| Buffer overflow defenses | Bounds checking, canaries, NX/DEP, ASLR |
| Password storage | Salted hash; Linux `/etc/shadow`, Windows SAM |
| MFA | Know + have + are |
| IDS signature vs anomaly | Known patterns, no zero-days vs deviations, more false positives |
| Orange Book | D, C1, C2, B1, B2, B3, A1 (highest); replaced by Common Criteria |

## Self-check (without looking)

- [ ] What is the difference between protection and security?
- [ ] Explain the principle of least privilege with an example.
- [ ] What is a protection domain? How does setuid change the domain?
- [ ] Draw a small access matrix. Which part is an ACL and which is a capability list?
- [ ] Why is revocation easier with ACLs than with capabilities?
- [ ] DAC vs MAC vs RBAC: one example each.
- [ ] Trojan horse vs trap door vs logic bomb.
- [ ] Virus vs worm.
- [ ] What is a salt, and why is it added to a password before hashing?
- [ ] Name three defenses against buffer overflow.
- [ ] Signature-based vs anomaly-based intrusion detection.

## Practice

- [ ] MCQ: [set 5](../mcq-05.md) question 40
- [ ] More: Computer Security MCQs in `BB-AD-ICT-2026/02-Computer-Security/`

---

[← Windows Commands and Shortcuts](20-windows-commands.md) · [Index](../README.md) · [Final Revision →](22-final-revision.md)
