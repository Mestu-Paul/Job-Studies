# Virtualization and Containers

Priority: **★★★** asked before or very likely · **★★** likely · **★** only if time.

---

## 1. What virtualization is ★★★

### What happens

**Scenario:** a bank's data centre has 24 physical servers. Each runs one application: one for the HR system, one for the loan portal, one for email, one for reports, and so on. Monitoring shows most of them use only 10–15% of their CPU all day. The bank still pays for 24 sets of hardware, power, cooling, rack space and maintenance contracts.

**Virtualization** fixes this by letting **one physical server run several independent "virtual" computers** at the same time.

- A **virtual machine (VM)** is a complete computer made in software: it has its own virtual CPU, memory, disk and network card, and runs its own operating system (Windows Server, Linux) and applications. The guest OS believes it is on real hardware.
- The **hypervisor** (also called the **virtual machine monitor, VMM**) is the software layer that sits between the hardware and the VMs. It:
  - divides the real CPU, RAM, disk and network among the VMs;
  - keeps the VMs **isolated**, so a crash or infection in one VM does not touch another;
  - schedules which VM runs on which CPU core at each moment.

```
   VM 1            VM 2            VM 3
 [HR app]      [Loan portal]    [Email]
 [Windows]       [Linux]        [Linux]
 ─────────────────────────────────────────
            Hypervisor (VMM)
 ─────────────────────────────────────────
   Physical server: CPU, RAM, disk, NIC
```

**Server consolidation:** the bank moves the 24 applications into 24 VMs running on about 5 powerful physical hosts (section 6 shows the calculation). Each application still has its own OS, but the hardware is now shared and well used.

**Benefits:**
- **Less hardware, power, cooling and space**, so lower cost.
- **Faster provisioning:** a new server is a new VM created in minutes, not a purchase that takes weeks.
- **Isolation:** each application in its own VM.
- **Easier recovery and maintenance:** VMs are files, so they can be copied, backed up, moved to another host (live migration) or restarted on another host if one fails.
- **Testing:** a copy of the production VM can be used for testing a patch.

**Drawbacks:**
- The hypervisor adds a small **performance overhead**.
- One physical host failing takes down **all its VMs** at once, so hosts must be clustered with high availability.
- **VM sprawl:** creating VMs is so easy that unused, unpatched VMs pile up.
- Licensing and skills cost.

Virtualization is the **foundation of cloud computing**: an IaaS provider sells you VMs carved out of its huge pool of physical servers.

### Key points

- VM = software computer with its own OS; hypervisor = layer that shares hardware among VMs and isolates them.
- Main reason for a bank: **consolidation** of underused servers, with faster provisioning and easier recovery.
- Risk: one host failure hits many VMs, so use clusters.

**Exam line:** "Virtualization uses a hypervisor to run several isolated virtual machines, each with its own operating system, on one physical server, which raises hardware utilisation and lowers cost."

---

## 2. Hypervisor Type 1 vs Type 2 ★★★

### What happens

The difference is **what the hypervisor sits on**.

**Type 1, bare-metal (native):** the hypervisor is installed **directly on the hardware**. There is no ordinary OS underneath; the hypervisor itself is a thin OS.
- Examples: **VMware ESXi, Microsoft Hyper-V, KVM** (built into the Linux kernel), **Xen**.
- Used in data centres and clouds.

**Type 2, hosted:** the hypervisor is an **application running on top of a normal OS** (Windows, macOS, Linux).
- Examples: **Oracle VirtualBox, VMware Workstation, VMware Fusion, Parallels**.
- Used on a developer's or trainer's laptop.

```
      Type 1 (bare-metal)                 Type 2 (hosted)

  [ VM 1 ] [ VM 2 ] [ VM 3 ]          [ VM 1 ] [ VM 2 ]   [Browser]
  ──────────────────────────          ─────────────────
       Type 1 hypervisor              Type 2 hypervisor (an app)
  ──────────────────────────          ──────────────────────────────
          Hardware                        Host OS (e.g. Windows)
                                      ──────────────────────────────
                                              Hardware
```

In Type 2, every VM request goes **VM → hypervisor app → host OS → hardware**. The extra host OS layer makes it slower, and a crash or infection of the host OS affects all VMs.

| Point | Type 1 (bare-metal) | Type 2 (hosted) |
|---|---|---|
| Runs on | Hardware directly | A host operating system |
| Performance | High, near native | Lower (extra OS layer) |
| Security | Stronger: small attack surface | Weaker: host OS can be attacked |
| Management | Central tools (vCenter, SCVMM) | Simple GUI on one PC |
| Examples | ESXi, Hyper-V, KVM, Xen | VirtualBox, VMware Workstation |
| Used for | Production servers, data centres, cloud | Testing, training, desktop use |

**Which one for Bangladesh Bank?** The core banking, internet banking and payment servers run on a **Type 1** hypervisor cluster for performance, security and central management. A developer testing a new Linux script on their own laptop uses **Type 2**.

### Key points

- Type 1 = on hardware = production. Type 2 = on an OS = desktop/testing.
- Another name for Type 1 is **bare-metal** (asked in a prelim MCQ).
- KVM is Type 1 even though it lives inside Linux, because the Linux kernel itself becomes the hypervisor.

**Exam line:** "A Type 1 hypervisor runs directly on the hardware and is used for production servers; a Type 2 hypervisor runs as an application on a host OS and is used for desktop testing."

---

## 3. Full, para- and hardware-assisted virtualization ★★

### What happens

**The problem:** an OS expects to run in the CPU's most privileged mode (ring 0) so it can run **privileged instructions** such as changing memory tables or talking to devices. Inside a VM, the guest OS must **not** really do that, or it could take over the whole server. The hypervisor must catch these instructions. There are three ways.

**1. Full virtualization (with binary translation)**
- The guest OS is **unmodified**: an ordinary Windows or Linux.
- The hypervisor scans the guest's code as it runs and **rewrites (translates) the sensitive instructions** into safe calls to itself.
- Good: any OS works. Bad: translation costs performance.
- Example: early VMware Workstation and ESX.

**2. Para-virtualization**
- The guest OS is **modified** so it knows it is in a VM. Instead of running privileged instructions, it calls the hypervisor directly through **hypercalls**.
- Good: faster, no translation needed. Bad: you need a modified OS kernel, so closed systems like older Windows could not be used.
- Example: **Xen** with modified Linux.

**3. Hardware-assisted virtualization**
- The **CPU itself** has virtualization support: **Intel VT-x** and **AMD-V**. The CPU adds a special mode for the hypervisor; when the guest runs a sensitive instruction, the CPU automatically **traps** to the hypervisor.
- Good: unmodified guest OS **and** good performance. This is the normal method today (KVM, Hyper-V, ESXi all use it).
- Must be enabled in the BIOS/UEFI.

| Point | Full (binary translation) | Para-virtualization | Hardware-assisted |
|---|---|---|---|
| Guest OS modified? | No | **Yes** | No |
| Who catches privileged instructions | Hypervisor rewrites them | Guest calls hypervisor (hypercalls) | CPU traps them (VT-x / AMD-V) |
| Performance | Lower | High | High |
| Example | Early VMware | Xen (PV) | KVM, Hyper-V, ESXi today |

Modern systems often mix methods: hardware-assisted for the CPU plus **para-virtualized drivers** (for example virtio) for disk and network, because those are faster.

### Key points

- Full = unmodified OS, hypervisor translates. Para = modified OS, hypercalls. Hardware-assisted = CPU support (VT-x / AMD-V).

**Exam line:** "Full virtualization runs an unmodified guest by translating its privileged instructions, para-virtualization modifies the guest to call the hypervisor directly, and hardware-assisted virtualization uses CPU extensions such as Intel VT-x to trap them efficiently."

---

## 4. Types of virtualization ★★

### What happens

Virtualization is not only for servers. The idea "hide the physical thing, present a logical one" is used everywhere in a data centre.

| Type | What is virtualized | Bank example |
|---|---|---|
| **Server** | A physical server into many VMs | 24 applications on 5 hosts |
| **Storage** | Many disks/arrays pooled into one logical storage (SAN virtualization, vSAN) | VMs get disk space from a shared pool, not one box |
| **Network** | Logical networks on shared cables and switches: **VLAN**, **SDN** (software-defined networking: central controller programs the switches), virtual switches, virtual firewalls | Separate VLANs for ATM, branch and HR traffic on the same switches |
| **Desktop (VDI)** | Users' desktops run as VMs in the data centre; the branch PC only shows the screen | Branch officer's desktop lives in the data centre, so no customer data stays on the branch PC |
| **Application** | An app runs in an isolated package without installing on the OS (App-V, Citrix apps) | An old app needing an old Java runs isolated |
| **OS-level (containers)** | One OS kernel shared by isolated user spaces | Microservices of a mobile banking app (section 7) |

### Key points

- VDI is a strong **security** answer for branches: data stays in the data centre, lost PCs leak nothing.
- Network virtualization: VLAN (separate logical LANs), SDN (central software control).

**Exam line:** "Besides servers, storage, networks (VLAN, SDN), desktops (VDI) and applications can be virtualized."

---

## 5. Live migration, snapshot, cloning, overcommit ★★

### What happens

**Live migration (vMotion in VMware)**: moving a **running** VM from one physical host to another **without shutting it down**. Users notice nothing, or a pause of a fraction of a second.

Why: the bank needs to patch Host A tonight, so it moves its VMs to Host B first; or Host A is overloaded.

How it works (pre-copy method):
1. Both hosts share the same storage, so the VM's **disk does not move**; only its **memory** and state do.
2. The hypervisor copies all memory pages from A to B while the VM keeps running.
3. Pages that changed during the copy ("dirty pages") are copied again, in repeated shorter rounds.
4. When few dirty pages remain, the VM is **paused for a moment**, the last pages and CPU state are copied, and the VM **resumes on B**.
5. The network is told the VM's MAC address is now behind B.

**Snapshot:** a saved **point-in-time state** of a VM (disk, and optionally memory). Before patching the loan server, take a snapshot; if the patch breaks it, **revert** in minutes.
- ⚠️ **A snapshot is not a backup.** It usually lives on the **same storage** as the VM and depends on the original disk. If that storage fails or ransomware encrypts it, the snapshot is lost too. Long-kept snapshots also grow and slow the VM. Use snapshots for short-term rollback; use real backups (separate media, offsite) for recovery.

**Template and cloning:** a **template** is a master VM image (hardened OS, agents, patches) kept ready. **Cloning** makes a new VM from it in minutes, and every new server starts with the same secure baseline.

**Resource overcommit:** giving VMs **more virtual resources in total than the host physically has**, betting that they will not all use them at once. Example: a host with 32 cores runs VMs totalling 64 vCPUs (2:1 ratio). Fine for light workloads; risky for the core banking database, which needs **reserved** resources. If everybody demands at once, all VMs slow down.

### Key points

- Live migration = running VM moves host, memory copied in rounds, tiny pause.
- Snapshot = quick rollback point, **not** a backup.
- Template = standard image; overcommit = promising more than you have.

**Exam line:** "Live migration moves a running VM between hosts without downtime by copying its memory in rounds, while a snapshot records a VM's state for quick rollback but is not a substitute for backup."

---

## 6. Virtualization maths ★★★

### Formula box

| What | Formula |
|---|---|
| Max VMs on one host | For each resource: ⌊host capacity ÷ per-VM need⌋. **Answer = the smallest** (the bottleneck) |
| Hosts needed after consolidation | ⌈(number of servers × current utilisation) ÷ target utilisation⌉ (round **up**) |
| Servers saved | old count − new count; % reduction = saved ÷ old × 100 |
| Cost saving | old count × cost each − new count × cost each |
| Live-migration time | memory in **bits** ÷ bandwidth. GB → Gb: multiply by 8 |
| Fit check | Sum each resource over all VMs; every total must be ≤ host capacity |

⌊ ⌋ = round down (you cannot run 10.6 VMs). ⌈ ⌉ = round up (you cannot buy 4.1 servers).

### (a) Maximum VMs: find the bottleneck

A host has **48 cores, 256 GB RAM, 4 TB (4,000 GB) storage**. Each VM needs **4 cores, 24 GB RAM, 250 GB storage**.

| Resource | Calculation | VMs |
|---|---|---|
| CPU | 48 ÷ 4 | 12 |
| RAM | 256 ÷ 24 = 10.67 → round down | **10** |
| Storage | 4,000 ÷ 250 | 16 |

**Answer: 10 VMs**, because **RAM runs out first**. CPU alone would allow 12, but the 11th VM has no memory. (Ignoring hypervisor overhead; in practice the hypervisor keeps a few GB, so 9 is safer.)

### (b) Consolidation

The bank has **24 servers**, each at **12%** CPU. Target utilisation after virtualization: **70%** (leave room for peaks). Assume the same capacity per server.

- Total work = 24 × 12 = 288 "percent-servers"
- Hosts needed = 288 ÷ 70 = 4.11 → round up → **5 hosts**
- Servers saved = 24 − 5 = **19**
- Reduction = 19 ÷ 24 × 100 = **79.2%**

Why not 100% target? A host at 100% has no room for spikes or for taking over VMs from a failed host. 60–80% is normal.

### (c) Cost saving

Each server costs **BDT 1.5 lakh per year** (power, cooling, support, space).

- Before: 24 × 1.5 = **BDT 36 lakh**
- After: 5 × 1.5 = **BDT 7.5 lakh**
- Saving: **BDT 28.5 lakh per year** (79.2%)

Add in a written answer: the new hosts may cost more each, and hypervisor licences are extra, so real saving is somewhat lower.

### (d) Live-migration time

A VM has **32 GB** of memory. Link between hosts: **10 Gbps**.

- 32 GB × 8 = **256 Gb** (network speed is in **bits**, memory in **bytes**)
- Time = 256 ÷ 10 = **25.6 seconds**
- Over a 1 Gbps link: 256 ÷ 1 = 256 s = **4 min 16 s**. This is why migration networks are 10 Gbps or faster.

Assumptions to state: 1 GB = 8 Gb (ignoring the GB vs GiB difference), no protocol overhead, no dirty pages re-copied. The real time is a little longer.

### (e) Can the host fit these VMs?

Host: **32 cores, 128 GB RAM, 3 TB (3,000 GB)**. Requested: three VMs of (8 cores, 32 GB, 600 GB) and one VM of (4 cores, 16 GB, 500 GB).

| Resource | Needed | Available | Left (headroom) |
|---|---|---|---|
| CPU | 3×8 + 4 = 28 cores | 32 | 4 cores (12.5%) |
| RAM | 3×32 + 16 = 112 GB | 128 | 16 GB (12.5%) |
| Storage | 3×600 + 500 = 2,300 GB | 3,000 | 700 GB (23.3%) |

**Yes, it fits**, since every total is within capacity. Comment for full marks: CPU and RAM headroom is only 12.5%; after hypervisor overhead and with no room to absorb VMs from a failed host, this is **tight**. Recommend a second host in a cluster.

### Practice

1. A host has 64 cores, 512 GB RAM and 6 TB storage. Each VM needs 8 cores, 48 GB RAM and 800 GB. How many VMs, and what is the bottleneck?
2. 40 servers run at 18% CPU. Target is 75%. How many hosts, how many saved, and what percentage reduction? How long does a 64 GB VM take to migrate over 25 Gbps?

<details>
<summary>Answers</summary>

1. CPU 64 ÷ 8 = 8; RAM 512 ÷ 48 = 10.67 → 10; storage 6,000 ÷ 800 = 7.5 → **7**. **7 VMs, storage is the bottleneck.**
2. 40 × 18 ÷ 75 = 9.6 → **10 hosts**; saved **30**; reduction **75%**. Migration: 64 × 8 = 512 Gb ÷ 25 = **20.48 s**.

</details>

### Key points

- Max VMs: smallest of the per-resource answers, rounded **down**.
- Hosts needed: rounded **up**.
- Bytes to bits: × 8.
- Always add one line on assumptions (no overhead) and headroom.

---

## 7. Containers vs virtual machines ★★★

### What happens

**Scenario:** the bank's mobile app backend is split into small services: login, balance, fund transfer, notifications. On salary day the fund-transfer service needs 10 copies; at night it needs 2. Starting a full VM takes minutes and each VM carries a whole OS. The bank wants something lighter.

A **container** packages **an application with its libraries and settings**, but **not a whole OS**. All containers on a host **share the host's OS kernel**. The kernel keeps them apart using features such as **namespaces** (each container sees its own processes, network and files) and **cgroups** (limits on CPU and memory per container).

```
        Virtual machines                         Containers

 [App A]   [App B]   [App C]          [App A]   [App B]   [App C]
 [Libs]    [Libs]    [Libs]           [Libs]    [Libs]    [Libs]
 [Guest OS][Guest OS][Guest OS]       ─────────────────────────────
 ─────────────────────────────        Container engine (e.g. Docker)
          Hypervisor                  ─────────────────────────────
 ─────────────────────────────              Host OS (one kernel)
           Hardware                   ─────────────────────────────
                                                Hardware
```

| Point | Virtual machine | Container |
|---|---|---|
| What it contains | Full guest OS + app | App + its libraries only |
| Kernel | Each VM has its own | **Shared** host kernel |
| Size | Gigabytes | Megabytes |
| Start time | Minutes | Seconds or less |
| Density | Tens per host | Hundreds per host |
| Isolation | **Strong** (hardware-level, via hypervisor) | Weaker (process-level; a kernel flaw affects all) |
| Different OS on one host | Yes (Windows and Linux VMs together) | No: Linux containers need a Linux kernel |
| Best for | Whole servers, legacy apps, strong isolation, mixed OS | Microservices, fast scaling, CI/CD, "works on my machine" problems |

**They are not rivals.** In practice containers often run **inside VMs**: the VM gives strong isolation between teams or customers, containers give speed inside it. Most cloud Kubernetes services work this way.

**Which for the bank?** The core banking database: a VM (or physical server), for strong isolation and steady reserved resources. The mobile-app microservices: containers, for fast scaling on salary day.

### Key points

- Container = app + libraries, shares the host kernel; VM = full OS on a hypervisor.
- Containers: light, fast, dense. VMs: stronger isolation, any OS.
- Isolation tools: namespaces and cgroups.

**Exam line:** "A VM virtualizes hardware and runs a full guest OS, while a container virtualizes the OS and shares the host kernel, so containers are lighter and start faster but are less isolated."

---

## 8. Docker basics ★★

### What happens

**Docker** is the most common tool to build and run containers. The words you need:

| Term | Meaning |
|---|---|
| **Image** | A read-only **template**: app + libraries + settings. Built in layers |
| **Container** | A **running instance** of an image. Many containers can run from one image |
| **Dockerfile** | A text file of instructions to **build** an image |
| **Registry** | A store for images: Docker Hub (public) or a private registry in the bank |
| **Volume** | Storage **outside** the container's own layer, so data **survives** when the container is deleted or replaced |
| **Port mapping** | Links a host port to a container port so outside users can reach it |

Image vs container is like class vs object in OOP: the image is the definition, the container is a running instance.

**A tiny Dockerfile for a balance-check service:**

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8080
CMD ["python", "server.py"]
```

| Line | Meaning |
|---|---|
| `FROM python:3.12-slim` | Start from a small official image that already has Python |
| `WORKDIR /app` | Work inside the folder /app in the image |
| `COPY requirements.txt .` | Copy the dependency list in |
| `RUN pip install ...` | Install the libraries **while building** the image |
| `COPY . .` | Copy the application code in |
| `EXPOSE 8080` | Document that the app listens on port 8080 |
| `CMD [...]` | The command run **when a container starts** |

Build and run:

```
docker build -t balance-svc:1.0 .
docker run -d -p 80:8080 -v balance-logs:/app/logs balance-svc:1.0
```

- `-p 80:8080`: host port 80 → container port 8080 (port mapping).
- `-v balance-logs:/app/logs`: the **volume** `balance-logs` holds the logs. Without it, the logs vanish when the container is removed, because a container's own writable layer is **temporary**.

### Key points

- Image = template, container = running instance, Dockerfile = build recipe, registry = image store.
- **Volume = persistent data** (prelim MCQ).
- RUN runs at build time; CMD runs at container start.

**Exam line:** "Docker builds an image from a Dockerfile, runs it as containers, stores images in a registry and keeps persistent data in volumes."

---

## 9. Kubernetes basics ★★

### What happens

Running 3 containers by hand is easy. Running 300 across 20 servers, restarting failed ones, adding copies on salary day and updating without downtime is not. **Kubernetes (K8s)** is a **container orchestration** platform that does this automatically. (Prelim MCQ: "a container orchestration tool" = Kubernetes.)

| Term | Meaning |
|---|---|
| **Cluster** | The whole set of machines managed by Kubernetes |
| **Node** | One machine (VM or physical) in the cluster that runs containers |
| **Control plane** | The "brain": API server, scheduler, etcd (cluster database), controllers |
| **Pod** | The **smallest unit** Kubernetes runs: one or a few containers that share a network address |
| **Deployment** | Declares "I want 5 copies of the fund-transfer pod, version 2.1"; Kubernetes keeps it true |
| **Service** | A fixed name/IP that **load-balances** traffic to the changing set of pods |

What it does for the bank:
- **Self-healing:** a pod or node dies → Kubernetes starts replacement pods on healthy nodes.
- **Scaling:** the Horizontal Pod Autoscaler adds pods when CPU goes high (salary day) and removes them later.
- **Rolling updates and rollback:** replaces old pods with new ones a few at a time; if the new version fails, rolls back.
- **Scheduling:** places pods on nodes with free resources.

You describe the **desired state**; Kubernetes continuously makes the actual state match it (**declarative** management).

### Key points

- Kubernetes = orchestration: scheduling, self-healing, scaling, rolling updates.
- Pod = smallest unit; node = machine; service = stable address + load balancing.

**Exam line:** "Kubernetes orchestrates containers across a cluster, keeping the desired number of pods running, healing failures, scaling with load and rolling out updates."

---

## 10. Security concerns ★

### What happens

| Risk | What happens | Control |
|---|---|---|
| **VM escape** | Malware in one VM exploits a hypervisor bug and reaches the host or other VMs | Patch hypervisors quickly; keep critical VMs on separate hosts |
| **Hypervisor compromise** | Whoever controls the hypervisor controls every VM on it | Restrict and MFA-protect the management console; separate management network |
| **Noisy neighbour** | One VM or container uses too much CPU, disk or network and slows others | Resource limits and reservations, cgroups, monitoring |
| **VM sprawl** | Forgotten, unpatched VMs stay running | Inventory, owner for every VM, regular review |
| **Container images** | Public images may contain old vulnerable libraries or malware | Use trusted base images, **scan images**, private registry, sign images |
| **Shared kernel** | A kernel flaw can let a container break out to the host | Patch host kernel; do not run containers as root; run sensitive containers inside separate VMs |
| **Snapshot / image theft** | A copied VM file contains all its data | Encrypt VM disks and backups; control access to storage |

**Exam line:** "Virtualization adds risks such as VM escape, hypervisor compromise and noisy neighbours, controlled by patching, isolation, resource limits and image scanning."

---

## Quick revision

| Topic | One line |
|---|---|
| Virtualization | Hypervisor runs many isolated VMs on one server; consolidation saves cost |
| Type 1 | Bare-metal, on hardware, production: ESXi, Hyper-V, KVM, Xen |
| Type 2 | Hosted, on an OS, testing: VirtualBox, VMware Workstation |
| Full / para / HW-assisted | Translate unmodified OS / modified OS uses hypercalls / CPU traps (VT-x, AMD-V) |
| Other types | Storage, network (VLAN, SDN), desktop (VDI), application |
| Live migration | Running VM moves host; memory copied in rounds; tiny pause |
| Snapshot | Quick rollback point, **not** a backup |
| Max VMs | Smallest per-resource quotient, round down |
| Hosts needed | ⌈servers × current % ÷ target %⌉ |
| Migration time | GB × 8 ÷ Gbps |
| Container vs VM | Shares host kernel, MB, seconds / own OS, GB, minutes, stronger isolation |
| Docker | Image, container, Dockerfile, registry; **volume = persistent data** |
| Kubernetes | Orchestration: pods, nodes, services, self-healing, autoscaling |
| Risks | VM escape, noisy neighbour, sprawl, vulnerable images |
