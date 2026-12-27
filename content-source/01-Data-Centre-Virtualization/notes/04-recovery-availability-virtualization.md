# 4. Disaster Recovery, High Availability and Virtualization

## RPO and RTO

### What happens

A system is backed up every 6 hours, at 06:00, 12:00 and 18:00. It fails at 16:00, and service returns at 19:00 using the 12:00 backup.

Everything entered between 12:00 and 16:00 is lost: 4 hours of data. Users were without service from 16:00 to 19:00: 3 hours.

Management sets limits for both before any disaster. The **Recovery Point Objective (RPO)** is the most data loss that is acceptable, measured in time. The **Recovery Time Objective (RTO)** is the longest acceptable time to restore service.

### Key points

- RPO looks **back** from the failure and decides how often to back up or replicate.
- RTO looks **forward** from the failure and decides what kind of recovery site is needed.
- With a backup every 6 hours, the worst-case data loss is 6 hours, so an RPO of 1 hour is not met.
- **Synchronous replication:** a write is confirmed only after both sites have it. RPO is close to zero, but distance adds delay to each write.
- **Asynchronous replication:** a write is confirmed locally and sent afterwards. It is faster over long distances, but the last few writes can be lost.

## Recovery sites

### Key points

| Site | What is ready | Recovery time | Cost |
|---|---|---|---|
| Hot | Equipment running, data nearly current | Minutes to hours | Highest |
| Warm | Equipment present, data must be restored | Hours to days | Medium |
| Cold | Space, power and cooling only | Days to weeks | Lowest |

- **BCP** (business continuity plan) keeps the whole business operating. **DRP** (disaster recovery plan) restores the IT systems, and is one part of the BCP.

## High availability and fault tolerance

### What happens

In a **high availability (HA)** cluster, a standby server watches the active one through regular **heartbeat** messages. When the heartbeats stop, the standby takes over. This is **failover**. It takes some seconds, and requests in progress may fail.

In a **fault-tolerant** system, two units carry out the same work at the same moment. If one fails, the other is already in the same state, so users see no interruption. This needs fully duplicated hardware and costs more.

### Key points

- HA = very little downtime. Fault tolerance = no interruption for the failures it is designed for.
- **Active-passive:** one node works, one waits. **Active-active:** all nodes work and share the load.
- **Split brain:** the link between nodes breaks and both believe they are active. A **quorum** (majority vote) prevents it.
- Availability = MTBF ÷ (MTBF + MTTR). With MTBF 990 hours and MTTR 10 hours: 990 ÷ 1000 = 99%.
- In **series** (all needed), multiply: 0.99 × 0.99 = 98.01%.
- In **parallel** (one is enough): 1 − (0.01 × 0.01) = 99.99%.
- Neither HA nor fault tolerance replaces backup, because deleted or corrupted data is copied to both nodes.

## Virtualization and hypervisors

### What happens

A physical server running one application often uses a small part of its CPU. **Virtualization** lets several **virtual machines (VMs)** share that server. Each VM has its own operating system and sees virtual CPU, memory, disk and network devices.

The software that creates the VMs and divides the hardware between them is the **hypervisor**. A **Type 1** hypervisor runs directly on the hardware. A **Type 2** hypervisor runs as an application on a normal operating system, so requests pass through that extra layer.

A **container** works at a different level. It does not carry its own kernel. All containers on a machine share the host's kernel, and each packages only the application and its libraries. That is why a container starts in about a second and is measured in megabytes, while a VM boots a full operating system.

### Key points

| | Type 1 (bare metal) | Type 2 (hosted) |
|---|---|---|
| Runs on | Hardware | Host operating system |
| Performance | Higher | Lower |
| Use | Data centres | Testing on a PC |
| Examples | VMware ESXi, Microsoft Hyper-V, Xen | VirtualBox, VMware Workstation |

- KVM is part of the Linux kernel and is usually classed as Type 1.

| | Virtual machine | Container |
|---|---|---|
| Virtualizes | Hardware | Operating system |
| Kernel | Its own | Shared with the host |
| Isolation | Stronger | Weaker |
| Start time | Slower (boots an OS) | Very fast |

- Benefits: server consolidation, lower power and space, quick provisioning, snapshots, easier recovery.
- **Live migration** moves a running VM to another host with almost no interruption, so a host can be serviced.
- Risks: one host failure stops many VMs; **VM sprawl** (too many unmanaged VMs); **VM escape** (an attacker breaks out of a VM into the hypervisor).
