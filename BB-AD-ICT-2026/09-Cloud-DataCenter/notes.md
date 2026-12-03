# Cloud Computing & Data Center — Notes

## What recent exams ask

- Cloud service models: IaaS (you rent VMs, storage, network but manage the OS and applications yourself), PaaS, SaaS — with examples and "who manages what".
- Deployment models: public, private, hybrid, community; matching a scenario to the model.
- Essential cloud characteristics: on-demand self-service, rapid elasticity, measured (metered, pay-per-use) service, resource pooling, broad network access.
- Virtualization: hypervisor Type 1 vs Type 2 with product examples; VM vs container.
- Docker (image, container, Dockerfile, Docker Hub as registry) and Kubernetes basics (pod, orchestration).
- RAID 0/1/5/6/10: striping vs mirroring vs distributed parity, minimum disks, how many disk failures each survives, usable-capacity calculations, which is fastest with no redundancy.
- Backup types (full, incremental, differential, snapshot = point-in-time), restore-set counting, RPO vs RTO.
- DR site types (hot/warm/cold), data center tiers (Tier I–IV uptime), UPS/power/cooling, PUE.
- Load balancing, high availability and failover.
- Storage: NAS vs SAN vs DAS.
- CAP theorem (a system that keeps serving on both sides of a network partition gives up consistency), CDN, edge computing.

---

## 1. Cloud basics

**NIST definition — 5 essential characteristics**

| Characteristic | Meaning | Exam cue |
|---|---|---|
| On-demand self-service | Provision resources yourself, no human at provider | "Spin up a VM from the portal in minutes" |
| Broad network access | Available over the network from any device | Phones, laptops, thin clients |
| Resource pooling | Provider's resources shared among tenants (**multi-tenancy**), location independence | Many customers on same hardware |
| **Rapid elasticity** | Scale out/in automatically with demand | "Add servers during Eid sale, remove after" |
| **Measured service** | Usage metered → **pay-as-you-go** billing | "Pay only for hours used" |

| Term | Remember |
|---|---|
| CapEx → OpEx | Cloud turns capital spending (buying servers) into operating expense (renting) |
| Scalability vs elasticity | Scalability = can grow; elasticity = grows **and shrinks automatically** |
| Vertical scaling (scale up) | Bigger machine (more CPU/RAM) — limited, may need downtime |
| Horizontal scaling (scale out) | More machines behind a load balancer — cloud-native way |
| Multi-tenancy | Many customers share infrastructure, isolated logically |
| Vendor lock-in | Hard to move workloads/data to another provider |
| SLA | Contract defining uptime, support, penalties |
| Region / availability zone | Geographic area / isolated data centers inside a region |
| Shared responsibility | Provider secures the cloud (physical, hypervisor); customer secures what they put in it (data, access, and in IaaS the OS too) |
| Cloud bursting | Private cloud overflows into public cloud at peak (a hybrid use case) |

## 2. Service models

| Layer | On-premises | IaaS | PaaS | SaaS |
|---|---|---|---|---|
| Applications | You | **You** | **You** | Provider |
| Data | You | You | You | You (your content) |
| Runtime / middleware | You | **You** | Provider | Provider |
| **Operating system** | You | **You** | Provider | Provider |
| Virtualization | You | Provider | Provider | Provider |
| Servers, storage, network | You | Provider | Provider | Provider |

| Model | You get | Examples | Typical user |
|---|---|---|---|
| **IaaS** | Virtual machines, storage, networks — **you install/patch the OS, middleware and apps** | AWS EC2, Azure Virtual Machines, Google Compute Engine, AWS S3/EBS (storage) | Sysadmins |
| **PaaS** | Platform to deploy code; provider runs OS, runtime, scaling | Google App Engine, Azure App Service, AWS Elastic Beanstalk, Heroku | Developers |
| **SaaS** | Finished application over the web | Gmail, Microsoft 365, Google Workspace, Salesforce, Dropbox, Zoom | End users |
| FaaS / serverless | Run functions on events; billed per execution; no server management | AWS Lambda, Azure Functions, Google Cloud Functions | Developers |
| Others | CaaS (containers), DBaaS, STaaS (storage), DRaaS, BaaS | — | — |

Responsibility for the customer: IaaS > PaaS > SaaS (least).
Control/flexibility for the customer: IaaS highest, SaaS lowest.

## 3. Deployment models

| Model | Who uses it | Example cue |
|---|---|---|
| Public | Anyone; provider-owned, shared | AWS, Azure, GCP |
| Private | **One organisation** (on-premises or hosted) | Bank's own virtualised data center (VMware, OpenStack) |
| **Hybrid** | Private + public connected, workloads/data move between them | Core banking on-premises + public cloud for website or peak loads |
| **Community** | Several organisations with **shared concerns** (regulation, mission) | Several banks or government agencies sharing a compliant cloud |
| Multi-cloud | Services from more than one public provider | AWS + Azure to avoid lock-in |

## 4. Virtualization

| Term | Remember |
|---|---|
| Hypervisor / VMM | Software that creates and runs virtual machines, sharing hardware among them |
| **Type 1 (bare-metal, native)** | Runs **directly on hardware**; better performance and security; servers/data centers. **VMware ESXi, Microsoft Hyper-V, Citrix Hypervisor (Xen), KVM**, Oracle VM Server, Nutanix AHV |
| **Type 2 (hosted)** | Runs **on top of a host OS** as an application; desktops/testing. **Oracle VirtualBox, VMware Workstation/Player, VMware Fusion, Parallels Desktop** |
| Full virtualization | Guest OS unmodified; hypervisor traps/translates privileged instructions |
| Paravirtualization | Guest OS **modified** to call the hypervisor (hypercalls) — Xen |
| Hardware-assisted | CPU extensions **Intel VT-x, AMD-V** make virtualization efficient |
| Live migration | Move a running VM between hosts with no downtime (VMware vMotion) |
| VM snapshot | Point-in-time state of a VM (disk + optionally memory) — for rollback, not long-term backup |
| Server consolidation | Many under-used physical servers → VMs on fewer hosts (saves power, space) |
| VM sprawl | Uncontrolled growth of unmanaged VMs |
| Guest / host | VM's OS / physical machine's OS or hypervisor |

KVM is a Linux kernel module that turns Linux into a hypervisor — usually classed as Type 1. QEMU alone is an emulator (Type 2 style).

### VM vs container

| | Virtual machine | Container |
|---|---|---|
| Virtualizes | Hardware | **Operating system** (OS-level virtualization) |
| Contains | **Full guest OS** + app | App + libraries only; **shares host kernel** |
| Size | GBs | MBs |
| Start time | Minutes | Seconds or less |
| Isolation | Stronger (separate kernels) | Weaker (shared kernel) |
| Density | Fewer per host | Many per host |
| Runs a different OS kernel? | Yes (Windows VM on Linux host) | No — Linux containers need a Linux kernel |
| Linux building blocks | — | **Namespaces** (isolation) + **cgroups** (resource limits) |

## 5. Docker

```
Dockerfile --docker build--> Image --docker run--> Container
                               ^  |
                  docker pull  |  | docker push
                               Registry (Docker Hub / private)
```

| Term | Remember |
|---|---|
| **Dockerfile** | Text file of build instructions: `FROM`, `RUN`, `COPY`, `ADD`, `WORKDIR`, `ENV`, `EXPOSE`, `CMD`, `ENTRYPOINT` |
| **Image** | Read-only, layered template (app + dependencies) |
| **Container** | **Running instance of an image** (image + thin writable layer) |
| **Docker Hub** | Default **public registry** for images |
| Registry | Stores and distributes images (Docker Hub, private registry, cloud registries) |
| Volume | Persistent storage outside the container's writable layer (container data is lost when container is removed) |
| Docker Compose | YAML file (`docker-compose.yml`) to define and run multi-container apps |
| Docker Engine / daemon | `dockerd` runs containers; `docker` CLI talks to it |

| Command | Does |
|---|---|
| `docker build -t app:1.0 .` | Build image from Dockerfile in current dir |
| `docker pull nginx` | Download image from registry |
| `docker run -d -p 8080:80 nginx` | Create and start container (detached, host 8080 → container 80) |
| `docker ps` / `docker ps -a` | Running containers / all containers |
| `docker images` | Local images |
| `docker stop`, `docker rm`, `docker rmi` | Stop container, remove container, remove image |
| `docker exec -it <c> bash` | Shell inside running container |
| `docker logs <c>` | Container output |
| `docker push user/app:1.0` | Upload image to registry |

## 6. Kubernetes (K8s)

**Container orchestration** (originally from Google, now CNCF): automates deployment, scaling, self-healing, rolling updates, service discovery and load balancing of containers across a cluster.

| Object / component | Role |
|---|---|
| Cluster | Control plane + worker nodes |
| Node | Worker machine (VM or physical) running pods |
| **Pod** | **Smallest deployable unit**; one or more containers sharing network (IP) and storage |
| Deployment | Declares desired number of pod replicas; handles rolling updates/rollback |
| ReplicaSet | Keeps the specified number of pods running |
| Service | Stable IP/DNS name + load balancing across pods |
| Ingress | HTTP(S) routing from outside into services |
| Namespace | Virtual cluster partition |
| ConfigMap / Secret | Configuration / sensitive data |
| kube-apiserver | Front door of control plane (all commands go through it) |
| **etcd** | Distributed key-value store of all cluster state |
| kube-scheduler | Assigns pods to nodes |
| controller-manager | Reconciliation loops (desired vs actual state) |
| **kubelet** | Agent on each node; makes sure pod containers run |
| kube-proxy | Network rules for Services on each node |
| `kubectl` | Command-line client |
| Helm | Package manager (charts) |
| HPA | Horizontal Pod Autoscaler — scales pods on CPU/metrics |

## 7. RAID

| Level | Technique | Min disks | Usable capacity (N disks of size S) | Failures survived | Notes |
|---|---|---|---|---|---|
| **RAID 0** | **Block striping, no redundancy** | 2 | N × S (100%) | **0** | **Fastest**; one failure loses everything |
| **RAID 1** | **Mirroring** | 2 | S (50% for 2 disks) | 1 (N − 1 in an N-way mirror) | Good read, simple |
| RAID 2 | Bit striping + Hamming code | — | — | — | Obsolete |
| RAID 3 | Byte striping + **dedicated** parity | 3 | (N − 1) × S | 1 | Rare |
| RAID 4 | Block striping + **dedicated** parity disk | 3 | (N − 1) × S | 1 | Parity disk is a write bottleneck |
| **RAID 5** | Block striping + **distributed parity** | **3** | **(N − 1) × S** | **1** | Most common; write penalty 4 |
| **RAID 6** | Block striping + **double distributed parity** | **4** | **(N − 2) × S** | **2** | Safer for big disks/long rebuilds; write penalty 6 |
| **RAID 10 (1+0)** | **Stripe of mirrors** | **4** (even) | **N/2 × S** (50%) | **1 guaranteed**; up to one per mirror pair | Fast + redundant; loses data if **both disks of one pair** fail |

- Parity uses **XOR**: P = D1 ⊕ D2 ⊕ …; a lost block = XOR of all the others.
- Worked capacities (6 × 2 TB): RAID 0 = 12 TB, RAID 5 = 10 TB, RAID 6 = 8 TB, RAID 10 = 6 TB, RAID 1 (two disks) = 2 TB.
- Efficiency: RAID 5 = (N − 1)/N (4 disks → 75%); RAID 6 = (N − 2)/N.
- RAID 01 (0+1) = mirror of stripes — less fault-tolerant than RAID 10.
- Hot spare = idle disk that automatically replaces a failed one. Rebuild = reconstructing data onto it.
- JBOD = just a bunch of disks (no RAID).
- **RAID is not backup**: it survives disk failure but copies deletions, corruption and ransomware instantly.

## 8. Backup

| Type | Copies | Backup speed / size | Restore needs | Archive bit |
|---|---|---|---|---|
| **Full** | Everything selected | Slowest, largest | **Just the full** (fastest restore) | Cleared |
| **Incremental** | Changes **since last backup of any type** | **Fastest, smallest** | Full + **every** incremental since, in order (slowest restore) | Cleared |
| **Differential** | Changes **since last full** | Grows each day | Full + **latest** differential only | **Not** cleared |
| Synthetic full | Full built from previous full + incrementals | No load on source | Like full | — |
| Mirror | Exact copy, deletions mirrored | — | — | — |
| **Snapshot** | **Point-in-time** image of a volume/VM (often copy-on-write) | Seconds | Rollback to that moment | — |
| CDP | Continuous data protection — every change captured | — | Any point in time | — |

**Restore counting** (full on Sunday night, nightly backups Mon–Fri, failure Thursday morning → last backup is Wednesday night):
- Incremental: Sunday full + Mon + Tue + Wed = **4 sets**
- Differential: Sunday full + Wednesday differential = **2 sets**

**3-2-1 rule**: 3 copies of data, on 2 different media, 1 off-site (plus, today, 1 offline/immutable against ransomware).
Backup media: tape (LTO, cheap, long-term, offline), disk, cloud.

## 9. Recovery objectives and availability

| Term | Meaning | Mnemonic |
|---|---|---|
| **RPO** (Recovery Point Objective) | Maximum acceptable **data loss**, measured in time back from the incident → drives **backup/replication frequency** | **P**oint = how far back (data) |
| **RTO** (Recovery Time Objective) | Maximum acceptable **downtime** — time to restore service | **T**ime = how long down |
| MTBF | Mean time between failures (repairable) | Higher = better |
| MTTR | Mean time to repair | Lower = better |
| MTTF | Mean time to failure (non-repairable part) | — |
| Availability | MTBF / (MTBF + MTTR) | — |
| BIA | Business impact analysis — sets RPO/RTO per system | — |
| BCP vs DRP | Business continuity (keep business running) vs disaster recovery (restore IT) | DRP is part of BCP |

Backups every 6 hours → worst-case data loss (RPO) = 6 hours. Synchronous replication → RPO ≈ 0.

| Availability | Downtime per year |
|---|---|
| 99% | 3.65 days (87.6 h) |
| 99.9% ("three nines") | 8.76 h |
| 99.99% | **52.6 min** |
| 99.999% ("five nines") | 5.26 min |

Downtime = (1 − availability) × 525,600 minutes per year.

## 10. Disaster recovery sites

| Site | Has | Recovery time | Cost |
|---|---|---|---|
| **Hot** | Fully equipped, running, **data replicated in (near) real time** | Minutes to hours | Highest |
| **Warm** | Hardware and connectivity, data not current (restore from backups) | Hours to a day or two | Medium |
| **Cold** | **Only space, power, cooling, cabling** — no ready systems | Days to weeks | Lowest |
| Mobile site | Trailer/container data center | Varies | — |
| Reciprocal agreement | Two organisations host each other | Varies | Low, unreliable |
| DRaaS / cloud DR | Replicate to cloud, spin up on demand | Minutes to hours | Pay per use |

DC and DR sites should be in different seismic/flood zones and on different power grids.

## 11. Data center tiers (Uptime Institute)

| Tier | Key phrase | Redundancy | Commonly cited availability | Downtime/year |
|---|---|---|---|---|
| I | Basic capacity | No redundant components, single path (N) | 99.671% | ≈ 28.8 h |
| II | Redundant capacity components | N + 1 components, single path | 99.741% | ≈ 22 h |
| III | **Concurrently maintainable** | N + 1, multiple paths (one active) — any component can be serviced without shutdown | 99.982% | ≈ 1.6 h |
| IV | **Fault tolerant** | 2N / 2(N + 1), multiple **active** paths — survives any single failure | 99.995% | ≈ 26 min |

Higher tier = higher uptime and cost. Exam answer for "concurrently maintainable" = Tier III; "fault tolerant" = Tier IV.

## 12. Power, cooling, physical

| Item | Remember |
|---|---|
| UPS — offline/standby | Load on mains; switches to battery on failure (few ms transfer time); cheapest; PCs |
| UPS — line-interactive | Adds voltage regulation (AVR); small servers |
| **UPS — online (double-conversion)** | Load **always** runs from inverter (AC → DC → AC); **zero transfer time**, best protection; data centers |
| Generator | Diesel generator for long outages; UPS bridges the start-up gap |
| ATS | Automatic transfer switch: mains ↔ generator |
| PDU | Power distribution unit in racks |
| N, N+1, 2N | Exact need / one spare / fully duplicated |
| **PUE** | **Total facility power ÷ IT equipment power**. Ideal = 1.0; lower is better. Facility 1.5 MW, IT 1.0 MW → PUE 1.5 |
| DCiE | 1 / PUE × 100% (PUE 1.5 → 66.7%) |
| Cooling | CRAC/CRAH units, **hot-aisle/cold-aisle** containment (servers front-to-front take in cold air, back-to-back exhaust hot), raised floor, in-row cooling. ASHRAE recommended inlet ≈ 18–27 °C |
| Humidity | Too low → static discharge; too high → condensation/corrosion |
| Fire | Clean-agent gas suppression (FM-200, Novec 1230, inert gas) — not water sprinklers on live IT; VESDA = very early smoke detection |
| Physical security | Mantrap, biometrics, CCTV, access logs |

## 13. Load balancing and high availability

| Algorithm | Picks |
|---|---|
| Round robin | Next server in turn |
| Weighted round robin | More requests to stronger servers |
| **Least connections** | Server with fewest active connections (good for long sessions) |
| Least response time | Fastest-responding server |
| IP hash / source hash | Same client IP → same server (session persistence) |

| Term | Remember |
|---|---|
| Layer 4 vs Layer 7 LB | Uses IP/port vs HTTP content (URL, cookies, headers) |
| Health check | LB stops sending traffic to a failed server |
| Sticky session | Client pinned to one server |
| Examples | HAProxy, Nginx, F5 BIG-IP, cloud load balancers |
| High availability (HA) | Design to minimise downtime: remove **single points of failure (SPOF)** |
| **Active–passive** | Standby takes over when **heartbeat** from active stops (**failover**); switching back = failback |
| **Active–active** | All nodes serve traffic; survivors absorb load on failure |
| Clustering | Group of servers acting as one (failover or load-sharing) |
| Fault tolerance vs HA | Fault tolerant = zero interruption (duplicate hardware); HA = very short interruption |

## 14. Storage: DAS, NAS, SAN, object

| | DAS | NAS | SAN |
|---|---|---|---|
| Connection | Directly to one server (SATA, SAS, USB) | Ordinary **Ethernet/IP LAN** | **Dedicated storage network** — **Fibre Channel**, **iSCSI**, FCoE |
| Access level | Block | **File-level** | **Block-level** |
| Protocols | SATA/SAS/SCSI | **NFS** (Unix/Linux), **SMB/CIFS** (Windows) | FC, iSCSI (SCSI over IP) |
| Appears to host as | Local disk | Shared network folder/drive | **Local disk (LUN)** |
| Sharing | Not shared | Many clients share files | Many servers, each gets LUNs |
| Use | Single server, cheap | File shares, home folders | Databases, virtualization clusters, high performance |

- LUN = logical unit number (a slice of SAN storage). HBA = host bus adapter (FC card in a server). Zoning/LUN masking control access.
- **Object storage**: data + metadata + unique ID in flat buckets, accessed by HTTP REST API — AWS S3, Azure Blob. Scales massively; for backups, media, data lakes.
- Block vs file vs object: block = raw volumes (SAN, EBS); file = hierarchy of folders (NAS); object = buckets via API.
- Thin provisioning (allocate on write), deduplication, tiering (SSD → HDD → tape/cloud).

## 15. Distributed systems: CAP, CDN, edge

**CAP theorem (Brewer)**: a distributed data store can guarantee at most two of
- **C**onsistency — every read sees the latest write
- **A**vailability — every request gets a (non-error) response
- **P**artition tolerance — keeps working despite network splits between nodes

Partitions are unavoidable in real networks, so during a partition you choose:
- **CP**: refuse/timeout some requests to stay consistent (e.g. HBase, ZooKeeper, typical MongoDB config)
- **AP**: **keep serving on both sides of the partition, accept stale/conflicting data → gives up consistency** (e.g. Cassandra, DynamoDB, CouchDB) → eventual consistency
- CA only possible with no partitions (single-node RDBMS).

ACID (RDBMS: strong consistency) vs **BASE** (Basically Available, Soft state, Eventually consistent — NoSQL).

**CDN (Content Delivery Network)**: geographically distributed edge servers / PoPs **cache content close to users** → lower latency, less load and bandwidth on the origin server, absorbs DDoS. Best for static content (images, JS, CSS, video). Examples: Akamai, Cloudflare, Amazon CloudFront. Users are directed to the nearest PoP via DNS or anycast.

**Edge computing**: process data **near where it is generated** (IoT sensors, ATMs, CCTV, branch devices) instead of a central cloud → low latency, less bandwidth, works offline. **Fog computing** = intermediate layer between edge devices and cloud (local gateways). Edge = near the device; cloud = centralised.

Other terms: **grid computing** (loosely coupled resources across organisations for one big task), **cluster computing** (tightly connected local machines acting as one), **utility computing** (metered like electricity), **serverless** (no server management, per-execution billing), **microservices** (app split into small independently deployable services, often in containers), **Infrastructure as Code** (Terraform, Ansible).

## Common traps

- IaaS: **you** manage the OS. PaaS: provider manages the OS, you manage the app. SaaS: provider manages everything except your data/settings.
- VirtualBox and VMware **Workstation** = Type 2; VMware **ESXi**, Hyper-V, Xen, KVM = Type 1.
- Container ≠ VM: containers share the host kernel.
- Image = template; container = running instance. Dockerfile builds an image. Docker Hub = registry.
- Pod (not container) is the smallest Kubernetes unit.
- RAID 0 has **no** redundancy despite the word "RAID". RAID 5 min 3 disks, RAID 6 min 4, RAID 10 min 4.
- RAID 10 guaranteed tolerance = 1 disk (it can survive more only if they are in different mirror pairs).
- Incremental = since last **any** backup; differential = since last **full**.
- RPO = data loss (backup frequency); RTO = downtime (restore speed).
- Hot site = fastest and most expensive; cold site = empty room.
- Tier III = concurrently maintainable; Tier IV = fault tolerant.
- PUE closer to 1.0 is better (not higher).
- NAS = file-level over Ethernet; SAN = block-level over FC/iSCSI.
- CAP: "keeps answering during a partition" → gives up **consistency**.
