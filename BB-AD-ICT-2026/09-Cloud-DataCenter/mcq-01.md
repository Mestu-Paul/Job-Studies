# Cloud Computing & Data Center — MCQ Set 01: Cloud models, virtualization, containers & distributed systems

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** Which of the following is NOT one of the NIST essential characteristics of cloud computing?
- a) On-demand self-service
- b) Rapid elasticity
- c) Measured service
- d) Customer ownership of dedicated hardware under long-term contracts

**2.** Which cloud characteristic makes pay-as-you-go billing possible?
- a) Measured service
- b) Broad network access
- c) Resource pooling
- d) Rapid elasticity

**3.** An online shop's platform automatically adds servers during the Eid sale and releases them when traffic drops. Which characteristic does this show?
- a) Resource pooling
- b) Rapid elasticity
- c) Broad network access
- d) Measured service

**4.** A bank rents virtual machines, storage and network from a cloud provider, but installs, patches and manages the operating system, database and applications itself. Which service model is this?
- a) SaaS
- b) PaaS
- c) IaaS
- d) FaaS

**5.** A development team uploads its Java web application to a cloud platform. The provider handles the operating system, runtime, patching and scaling. Which service model is this?
- a) PaaS
- b) IaaS
- c) SaaS
- d) DaaS

**6.** Which of the following is an example of SaaS?
- a) Amazon EC2
- b) Google App Engine
- c) VMware ESXi
- d) Microsoft 365

**7.** Which of the following is an example of IaaS?
- a) Gmail
- b) Amazon EC2
- c) Heroku
- d) Salesforce

**8.** In which service model does the customer have the least management responsibility?
- a) IaaS
- b) PaaS
- c) SaaS
- d) On-premises

**9.** Several banks share a cloud infrastructure built to meet the same central-bank regulatory and security requirements. Which deployment model is this?
- a) Public cloud
- b) Private cloud
- c) Hybrid cloud
- d) Community cloud

**10.** A bank keeps its core banking system in its own private data center but runs its public website and peak-time analytics on a public cloud, with the two environments connected. Which deployment model is this?
- a) Hybrid cloud
- b) Community cloud
- c) Public cloud
- d) Private cloud

**11.** A cloud infrastructure operated solely for one organisation, whether managed internally or by a third party, is a:
- a) Public cloud
- b) Community cloud
- c) Multi-cloud
- d) Private cloud

**12.** Which service runs code only in response to events, bills per execution, and requires no server management by the customer?
- a) AWS Lambda (serverless / FaaS)
- b) Amazon EC2
- c) VMware Workstation
- d) Docker Hub

**13.** Intel VT-x and AMD-V are:
- a) Type 2 hypervisors
- b) Container runtimes
- c) CPU extensions that support hardware-assisted virtualization
- d) RAID controllers

**14.** Which of the following is a Type 1 (bare-metal) hypervisor?
- a) Oracle VirtualBox
- b) VMware Workstation
- c) Parallels Desktop
- d) VMware ESXi

**15.** Which of the following is a Type 2 (hosted) hypervisor?
- a) Microsoft Hyper-V
- b) Oracle VirtualBox
- c) Citrix Hypervisor (Xen)
- d) VMware ESXi

**16.** The key difference between Type 1 and Type 2 hypervisors is:
- a) Type 1 runs directly on the hardware; Type 2 runs as an application on a host operating system
- b) Type 1 can run only containers
- c) Type 2 always gives better performance
- d) Type 1 needs a host operating system underneath it

**17.** Why do containers start faster and use less memory than virtual machines?
- a) They run on Type 2 hypervisors
- b) They need no CPU time
- c) They share the host OS kernel instead of booting a full guest OS
- d) They store data on RAID 0

**18.** An application runs only on Windows Server, but the only available host runs Linux. Which approach lets it run on that host?
- a) Run it in a Docker container that uses the Linux host's kernel
- b) Run it in a virtual machine with a Windows Server guest OS
- c) Put it behind a CDN
- d) Store it on a RAID 1 array

**19.** In Docker, the text file of instructions such as `FROM`, `RUN`, `COPY` and `CMD` that is used to build an image is called:
- a) docker-compose.yml
- b) Manifest
- c) Dockerfile
- d) Pod spec

**20.** In Docker, a container is:
- a) A read-only template
- b) An image registry
- c) A running instance of an image
- d) A build script

**21.** Docker Hub is:
- a) A container orchestrator
- b) The default public registry for storing and sharing Docker images
- c) Docker's command-line client
- d) A Type 1 hypervisor

**22.** Which command lists the Docker containers that are currently running?
- a) `docker images`
- b) `docker pull`
- c) `docker build`
- d) `docker ps`

**23.** The smallest deployable unit in Kubernetes is the:
- a) Node
- b) Pod
- c) Container
- d) Cluster

**24.** Kubernetes is mainly used for:
- a) Container orchestration — deploying, scaling and self-healing containers across a cluster
- b) Building container images from source code
- c) Acting as a Type 2 hypervisor
- d) Managing RAID arrays

**25.** Kubernetes stores all cluster configuration and state in:
- a) kubelet
- b) kube-proxy
- c) Docker Hub
- d) etcd

**26.** During a network partition, a distributed database keeps accepting reads and writes on both sides of the split. According to the CAP theorem, which property does it give up?
- a) Consistency
- b) Availability
- c) Partition tolerance
- d) Durability

**27.** In the CAP theorem, "P" stands for:
- a) Performance
- b) Persistence
- c) Partition tolerance
- d) Privacy

**28.** The main purpose of a Content Delivery Network (CDN) is to:
- a) Encrypt data at rest
- b) Serve cached content from servers close to users, reducing latency and load on the origin server
- c) Provide RAID protection for web servers
- d) Assign IP addresses to clients

**29.** A bank wants its branch CCTV cameras to analyse video locally and send only alerts to the central cloud, reducing latency and WAN bandwidth. This is an example of:
- a) Grid computing
- b) Mainframe computing
- c) A cold site
- d) Edge computing

**30.** Adding more servers behind a load balancer to handle growing traffic is called:
- a) Vertical scaling
- b) Thin provisioning
- c) Horizontal scaling (scale out)
- d) Failback

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | d | NIST's five: on-demand self-service, broad network access, resource pooling, rapid elasticity, measured service. Cloud avoids owning dedicated hardware |
| 2 | a | Measured service = usage is metered, so it can be billed per use |
| 3 | b | Automatic scale-out and scale-in with demand = rapid elasticity |
| 4 | c | IaaS gives infrastructure only; the customer manages the OS, middleware and apps |
| 5 | a | PaaS: provider manages OS and runtime; customer supplies the code and data |
| 6 | d | Microsoft 365 is a finished application delivered over the web. EC2 = IaaS, App Engine = PaaS, ESXi = hypervisor |
| 7 | b | EC2 rents virtual machines = IaaS. Heroku = PaaS; Gmail, Salesforce = SaaS |
| 8 | c | In SaaS the provider runs everything up to the application; the customer manages only data and user settings |
| 9 | d | Community cloud = shared by organisations with common concerns (regulation, security, mission) |
| 10 | a | Private + public connected, with workloads split between them = hybrid |
| 11 | d | Private cloud = single organisation, regardless of who operates or hosts it |
| 12 | a | Lambda is FaaS/serverless: event-driven, per-execution billing. EC2 is IaaS with servers you manage |
| 13 | c | VT-x/AMD-V let the CPU run guest code directly and trap privileged operations efficiently |
| 14 | d | ESXi installs directly on server hardware. VirtualBox, Workstation and Parallels run on a host OS |
| 15 | b | VirtualBox is a hosted (Type 2) hypervisor. Hyper-V, Xen and ESXi are Type 1 |
| 16 | a | Type 1 = bare metal (no host OS); Type 2 = application on a host OS, so slightly more overhead |
| 17 | c | Containers are OS-level virtualization using namespaces and cgroups on the shared host kernel |
| 18 | b | A container cannot bring its own kernel; a Windows application needs a Windows kernel, so use a VM with a Windows guest |
| 19 | c | Dockerfile → `docker build` → image. docker-compose.yml defines multi-container apps |
| 20 | c | Image = read-only template; container = running instance with a writable layer |
| 21 | b | Docker Hub is the default public registry used by `docker pull` / `docker push` |
| 22 | d | `docker ps` lists running containers (`-a` for all). `docker images` lists images |
| 23 | b | A pod wraps one or more containers that share network and storage. Container is the trap |
| 24 | a | Kubernetes orchestrates containers; images are built by Docker/other build tools |
| 25 | d | etcd is the distributed key-value store holding cluster state. kubelet is the node agent |
| 26 | a | Serving on both sides of a partition means the sides can diverge → consistency is sacrificed (AP system) |
| 27 | c | CAP = Consistency, Availability, Partition tolerance |
| 28 | b | CDN edge servers (PoPs) cache static content near users |
| 29 | d | Edge computing processes data near its source, sending only results to the cloud |
| 30 | c | Scale out = more machines; scale up (vertical) = a bigger machine |

</details>
