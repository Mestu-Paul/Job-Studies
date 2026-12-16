# 21. Protection and Security

**Protection** = the **internal** mechanisms that control which processes and users may access which resources (files, memory, CPU, devices).
**Security** = defending the system against **external and internal attacks** (unauthorized access, malicious changes, denial of service). Protection is one of the tools security is built on.

Malware, cryptography and network attacks are covered in detail in the Computer Security topic (`BB-AD-ICT-2026/02-Computer-Security/`). This note covers the OS side.

## Protection

### Goals and principles

- Prevent processes from accessing resources they're not allowed to, and detect errors at the interfaces between components.
- **Mechanism vs policy:** a **mechanism** decides **how** something is done (rwx bits, ACLs); a **policy** decides **what** will be done (who may read the payroll file). Keeping them separate lets policies change without changing the mechanism.
- **Principle of least privilege:** give each program, user and system only the privileges it needs to do its job, and no more. Limits damage from bugs and attacks.
- **Compartmentalization:** protect each component with its own permissions and access restrictions.
- **Need-to-know principle:** a process should access only the resources it currently needs, at that moment.
- **Defense in depth:** several layers of protection, so one failure isn't enough.

### Protection rings

CPUs provide hierarchical privilege levels called **rings**. **Ring 0** is the most privileged; higher rings are less privileged.
- Intel x86 has 4 rings (0–3). Operating systems use only two: **ring 0 = kernel mode**, **ring 3 = user mode**.
- Hypervisors run at an even more privileged level (sometimes called **ring −1**, using VT-x / AMD-V).
- ARM uses **exception levels**: EL0 (user apps), EL1 (kernel), EL2 (hypervisor), EL3 (secure monitor / TrustZone).
- Moving to a more privileged ring happens only through controlled gates: system calls, interrupts, traps.

### Domain of protection

- A computer system is a collection of **objects**: hardware (CPU, memory, printers, disks) and software (files, programs, semaphores). Each object has a unique name and a set of operations.
- A **domain** is a set of **access rights**; an access right is a pair **<object-name, rights-set>**, e.g. <file F, {read, write}>.
- A process runs in a domain, which defines what it may do. Domains can be a **user** (the user ID decides access), a **process**, or a **procedure**.
- **Static association:** the set of resources available to a process is fixed for its lifetime. **Dynamic association:** a process can **switch domains**. UNIX example: running a **setuid** program switches the process into the file owner's domain (`passwd` runs as root to update `/etc/shadow`).

### Access matrix

The general model of protection: **rows = domains**, **columns = objects**, and entry access(i, j) = the operations a process in domain Di may perform on object Oj.

| | F1 | F2 | F3 | Printer |
|---|---|---|---|---|
| D1 | read | | read | |
| D2 | | | | print |
| D3 | | read | execute | |
| D4 | read, write | | read, write | |

Extra rights that control the matrix itself:
- **switch:** a process in Di may switch to domain Dj (domains as objects).
- **copy (\*):** a right marked read\* can be copied to other domains in the same column. Variants: **transfer** (the right moves, the original is removed) and **limited copy** (the copy can't be copied again).
- **owner:** the owner of an object can add and remove any right in that column.
- **control:** a process in Di can remove rights from the row of domain Dj.

### Implementing the access matrix

The matrix is large and mostly empty (sparse), so it's stored in other forms:

| Implementation | How | Pros / cons |
|---|---|---|
| **Global table** | A list of triples <domain, object, rights-set> | Simple, but too large for memory; grouping is hard |
| **Access-control list (ACL)** | Each **column** stored with its **object**: list of <domain, rights> for that object | Easy to see and change who can access an object; checking needs a search on every access. Used for files (NTFS, Linux `setfacl`) |
| **Capability list** | Each **row** stored with its **domain**: list of <object, rights> the domain holds. A **capability** is like an unforgeable ticket; holding it is proof of permission | Fast checks; hard to **revoke** access, because capabilities are scattered. Used in Mach, Hydra, Linux capabilities (split root powers like `CAP_NET_ADMIN`), Android permissions |
| **Lock–key** | Each object has a list of **locks** (bit patterns), each domain a list of **keys**; access allowed if a key matches a lock | Compromise between ACLs and capabilities; revocation is easy (change the lock) |

Most systems combine ACLs and capabilities: the ACL is checked when a file is **opened**, and the returned **file descriptor** acts like a capability for later reads and writes.

**Revocation of access rights** raises questions: immediate or delayed? selective (some users) or general (all)? partial (some rights) or total? temporary or permanent? Easy with ACLs (delete from the list); hard with capabilities (methods: reacquisition, back-pointers, indirection, keys).

### Access control models

- **DAC (discretionary access control):** the **owner** decides who can access the object. UNIX rwx permissions and Windows ACLs.
- **MAC (mandatory access control):** a **system-wide policy** set by administrators decides access; owners **can't** override it. Labels (Top Secret, Secret…) on users and objects. Used in military systems; **SELinux** and **AppArmor** in Linux, Mandatory Integrity Control in Windows.
- **RBAC (role-based access control):** permissions are given to **roles** (Teller, Manager, Auditor), and users are assigned roles. Easier to manage in organizations, and supports least privilege. Solaris 10, many databases and enterprise systems.
- **ABAC (attribute-based):** decisions based on attributes (department, time, location).

### Other protection mechanisms

- **Sandboxing:** running a process with strictly limited access (no file system, no network) so it can do little harm. Browsers, Android apps, Linux `seccomp`.
- **Code signing:** programs are digitally signed; the OS checks the signature before running them (Windows driver signing, macOS Gatekeeper, iOS).
- **Language-based protection:** the programming language or runtime enforces access (Java: type safety, the JVM's bytecode verifier, class loaders, stack inspection).
- **System integrity protection:** even root can't modify core system files (macOS SIP).

## Security

### Security goals and violations

The **CIA triad**: **confidentiality** (only authorized users read data), **integrity** (data isn't changed without authorization), **availability** (the system is usable when needed). Often extended with **authentication** and **non-repudiation**.

Types of violations: breach of confidentiality (stealing data), breach of integrity (modifying data), breach of availability (destroying data, vandalism), **theft of service** (using resources without permission), **denial of service (DoS)**.

Security must be applied at four levels: **physical** (locked server rooms), **network**, **operating system**, **application**. Plus the **human** factor (phishing, social engineering), often the weakest link.

### Program threats (OS terms)

| Threat | Definition |
|---|---|
| **Trojan horse** | A program that looks useful but secretly does something harmful (e.g. a fake login screen that steals passwords: **login spoofing**) |
| **Trap door / back door** | A hidden entry point left by the programmer that bypasses normal security |
| **Logic bomb** | Code that does harm only when a condition is met (a date, an employee's name removed from payroll) |
| **Buffer / stack overflow** | Writing past the end of a buffer to overwrite the return address and run injected code. Defenses: bounds checking, **stack canaries**, the **NX bit / DEP** (data execution prevention: stack and heap not executable), **ASLR** (address space layout randomization) |
| **Virus** | Code that attaches itself to legitimate programs or files and spreads when they run; needs a host and user action |
| **Worm** | A standalone program that spreads **by itself** over the network, using system weaknesses (Morris worm, 1988) |
| **Spyware, ransomware, rootkit** | Collects data / encrypts files and demands payment / hides itself deep in the OS to keep privileged access |

### System and network threats

- **Port scanning:** probing a host's ports to find running services and weaknesses (`nmap`).
- **Denial of service (DoS):** overloading a system so legitimate users can't use it; **DDoS** uses many machines (a **botnet**).
- **Zombie systems:** compromised hosts used by attackers.
- **Privilege escalation:** gaining more rights than allowed (user → root).

### User authentication

- **Something you know** (password, PIN), **something you have** (phone, smart card, hardware key), **something you are** (fingerprint, face: **biometrics**). Using two or more = **multi-factor authentication (MFA / 2FA)**.
- **Password storage:** never in plain text. The OS stores a **hash** (one-way function) and compares hashes. A random **salt** is added to each password before hashing, so identical passwords have different hashes and precomputed (rainbow-table) attacks fail. Linux: `/etc/shadow` with SHA-512 or yescrypt; Windows: the SAM database.
- **One-time passwords (OTP):** valid for a single login (SMS codes, authenticator apps: TOTP).
- **Password attacks:** guessing, **brute force**, **dictionary attacks**, shoulder surfing, sniffing. Defenses: long passwords, account lockout after failed attempts, password aging.

### OS security features to know

| Feature | What it does |
|---|---|
| **UAC** (User Account Control, Windows) | Even administrators run with standard rights; a prompt asks for consent before elevation |
| `sudo` (Linux) | Run one command as root, logged, as allowed by `/etc/sudoers` |
| **SELinux / AppArmor** | Linux mandatory access control (SELinux: labels, RHEL/Fedora; AppArmor: path-based profiles, Ubuntu) |
| **BitLocker** (Windows), **LUKS** (Linux), **FileVault** (macOS) | Full-disk encryption |
| **EFS** | Windows per-file encryption on NTFS |
| **TPM** (Trusted Platform Module) | Hardware chip that stores keys and measures the boot process |
| **Secure Boot** | Only signed bootloaders and kernels can run ([note 02](02-boot-process.md)) |
| **Firewall** | Filters network traffic: Windows Defender Firewall; Linux `iptables` / `nftables`, `ufw`, `firewalld` |
| **Windows Defender / antivirus** | Signature-based and behavior-based (heuristic) malware detection |
| **Audit logs** | Record security events: Windows Security log (Event Viewer), Linux `/var/log/auth.log`, `auditd` |
| **Orange Book (TCSEC)** | Old US DoD rating classes for secure systems: D (minimal), C1, C2, B1, B2, B3, A1 (verified design). Replaced by the **Common Criteria** (EAL 1–7) |

### Intrusion detection

- **IDS (intrusion detection system):** detects attacks and raises alerts. **IPS (intrusion prevention system):** also blocks them.
- **Signature-based detection:** matches known attack patterns (like antivirus signatures); can't detect new attacks.
- **Anomaly detection:** learns normal behaviour and flags deviations; can detect new (**zero-day**) attacks but gives more **false positives**.
- **Host-based (HIDS)** vs **network-based (NIDS)**. Examples: Snort, Suricata (NIDS), OSSEC, Tripwire (file integrity checking).
- **Honeypot:** a decoy system that attracts attackers so their methods can be studied.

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

- [ ] MCQ: no OS set covers this note yet. For related questions, use the Computer Security MCQs in `BB-AD-ICT-2026/02-Computer-Security/`

---

[← Windows Commands and Shortcuts](20-windows-commands.md) · [Index](../README.md) · [Final Revision →](22-final-revision.md)
