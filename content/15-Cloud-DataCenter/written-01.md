# Cloud, Virtualization and Data Centre: written practice 01

Bank-style questions in the format of recent exams: a situation, then "what would you do" or "calculate". Try each question on paper first, then open the model answer. **Marking points** show what an examiner looks for. If those points are in your answer, the wording does not need to match.

All numbers are original and checked by script.

---

## Q1. Pick the service model ★★★ (6 marks)

Bangladesh Bank's IT department has three needs:
- (a) email and office documents for 3,000 staff;
- (b) a developer team building a small loan-calculator web app, which only wants to upload its code;
- (c) an old reporting application that needs a specific OS version and custom drivers.

For each, choose IaaS, PaaS or SaaS, and say **who patches the operating system** in each case.

<details><summary>Model answer</summary>

| Need | Model | Why | Who patches the OS |
|---|---|---|---|
| (a) Email and documents | **SaaS** | The bank only uses a finished application; nothing to build or run | Provider |
| (b) Upload code only | **PaaS** | The platform supplies the OS, runtime, scaling and deployment; the team manages only its code and data | Provider |
| (c) Specific OS and drivers | **IaaS** | Only IaaS gives control of the OS: the bank gets a virtual machine and installs what it needs | **Bank** |

**Marking points:**
- The correct model for each need.
- The reason, stated as **who manages which layer**.
- The OS is patched by the customer only in IaaS.
- Bonus: whatever the model, the bank still owns its **data and user access**.

</details>

---

## Q2. A cloud outage and the SLA ★★★ (10 marks)

A bank runs internet banking on a public cloud, in **one region only**. On salary day the region goes down for **5 hours**. The SLA promises **99.95% monthly availability** for a 30-day month.

(a) Calculate that month's availability, and state whether the SLA was breached.
(b) What are the responsibilities of the provider and of the bank?
(c) How should the bank redesign so this does not happen again?

<details><summary>Model answer</summary>

**(a)**
- Total time = 30 × 24 = 720 hours.
- Availability = (720 − 5) / 720 × 100 = **99.31%** (99.306%).
- Allowed downtime at 99.95% = 0.0005 × 720 = 0.36 hours = **21.6 minutes**.
- 5 hours is far more than 21.6 minutes, so the **SLA is breached**.

**(b) Shared responsibility.**
- *Provider:*
  - keep the infrastructure (data centre, hardware, network, hypervisor) running;
  - restore service;
  - report the cause (root-cause analysis);
  - pay the **service credit** the SLA sets.
- *Bank:*
  - **remains accountable** to its customers and to the regulator: outsourcing the infrastructure does not outsource that accountability;
  - inform customers and offer other channels (branches, ATM, app fallback);
  - report the incident to the regulator as its ICT guideline requires;
  - review the contract: SLA credits are usually small compared with the real loss;
  - own its architecture choices: running in one region was the **bank's** design decision.

**(c) Redesign.**
- Deploy across **multiple availability zones and at least two regions** (active-active, or warm standby with automatic failover through DNS or a global load balancer).
- Replicate the database to the second region.
- Test failover regularly (DR drills).
- Consider a **multi-cloud** or on-premises fallback for the most critical service.
- Add monitoring and alerting with a defined incident-response plan.

**Marking points:**
- Correct availability and allowed downtime.
- "Breached".
- Shared responsibility, with the bank still accountable.
- The SLA credit does not cover the real loss.
- Multi-region design.

</details>

---

## Q3. Availability of a system ★★★ (8 marks)

A payment portal has three parts **in series**:
1. a load balancer with 99.99% availability;
2. a web tier of **two identical web servers in parallel**, each 99.5%, where either one alone can serve all traffic;
3. one database server at 99.9%.

(a) Find the availability of the web tier and of the whole system.
(b) About how many hours per year is the system down?
(c) Which part should be improved first, and how?

<details><summary>Model answer</summary>

**(a)**
- Web tier (parallel) = 1 − (1 − 0.995)² = 1 − 0.005² = 1 − 0.000025 = **0.999975** (99.9975%).
- System (series) = 0.9999 × 0.999975 × 0.999 = **0.998875** (about 99.89%).

**(b)** Downtime = (1 − 0.998875) × 8,760 ≈ **9.85 hours per year**.

**(c)** The **database** (99.9%) is now the weakest part and a **single point of failure**.
- Add a standby database with replication and automatic failover: a cluster.
- With two databases in parallel, the database tier becomes 1 − 0.001² = 0.999999, and the system rises to about **99.987%**. Downtime falls to about **1.1 hours per year**.

For comparison, with only **one** web server the system would be 0.9999 × 0.995 × 0.999 ≈ 99.39%, about 53 hours of downtime per year. Redundancy is what made the web tier strong.

**Marking points:**
- The parallel formula.
- Series multiplication.
- Downtime converted to hours.
- Names the single point of failure, with the fix.

</details>

---

## Q4. Backups and the restore ★★★ (8 marks)

A bank takes a **full backup every Friday at 11 pm** and an **incremental backup** at 11 pm on Saturday, Sunday, Monday, Tuesday and Wednesday. The server's disk fails on **Thursday at 2 pm**.

(a) Which backups are needed to restore, and in what order?
(b) How much data, in hours of work, is lost?
(c) If differential backups were used instead, which backups would be needed?
(d) The full backup is 1.2 TB and restores at 250 MB/s (1 TB = 1,000,000 MB). How long does the full backup alone take to restore?

<details><summary>Model answer</summary>

**(a)** Restore the Friday **full** first. Then restore **every incremental in order**: Saturday, Sunday, Monday, Tuesday, Wednesday. That is 6 backups, and if any one of them is missing or damaged, the chain after it is lost.

**(b)** The last backup was Wednesday 11 pm and the failure came Thursday 2 pm, so about **15 hours** of changes are lost, unless transaction logs were saved separately.

**(c)** **Friday full + Wednesday differential** only: 2 backups. A differential holds every change since the last full, so the newest one is enough.

**(d)**
- Time = 1,200,000 MB ÷ 250 MB/s = 4,800 seconds = **80 minutes** (1 h 20 min).
- In practice it takes longer, because the incrementals must be applied and the data verified.

**Also write:**
- This backup plan gives an RPO of up to 24 hours, which is too weak for core banking. Add log shipping or replication.
- Keep copies by the **3-2-1 rule** (3 copies, 2 media, 1 off-site), with one copy offline or immutable against ransomware.

**Marking points:**
- The correct chain, in order.
- Lost data = time since the last backup.
- The differential needs only the full plus the last differential.
- Correct unit conversion.

</details>

---

## Q5. RPO and RTO check ★★★ (8 marks)

Core banking has targets of **RPO 15 minutes** and **RTO 2 hours**. Data is copied to the DR site **every 10 minutes** (asynchronous replication). On the incident day:
- the last successful copy was at **09:40**;
- the primary site fails at **09:47**;
- service is running at the DR site at **11:20**.

(a) Were the RPO and RTO met?
(b) Which DR strategy do these targets suggest, and which would you avoid?
(c) How could the RPO be made zero?

<details><summary>Model answer</summary>

**(a)**
- Data lost = 09:47 − 09:40 = **7 minutes**, which is ≤ 15, so the **RPO is met**. The worst case with 10-minute copies is just under 10 minutes, still within the RPO.
- Downtime = 11:20 − 09:47 = **1 hour 33 minutes**, which is ≤ 2 hours, so the **RTO is met**.

**(b)**
- A 2-hour RTO needs a **warm standby** (a hot site would also do). Servers at the DR site are already running at reduced size, data is continuously replicated, and failover is mostly automated.
- **Backup and restore** (a cold site) would take many hours or days, so avoid it.
- A pilot light is risky for core banking at a 2-hour target.

**(c)**
- Use **synchronous replication**: a transaction commits only after both sites have written it, so no committed data is lost (RPO = 0).
- The cost is added latency, so the sites must be fairly close, typically within tens of kilometres, or a third far-away site is added with asynchronous copying.

**Marking points:**
- Correct time subtraction for both.
- RPO relates to data loss, RTO to downtime.
- A suitable strategy, with the reason.
- Synchronous replication and its distance trade-off.

</details>

---

## Q6. Server consolidation ★★★ (8 marks)

A bank has **36 physical servers**, each at about **10% CPU use**. It plans to virtualize them, aiming for **65%** CPU use on the hosts.
- Each new host: 48 cores, 384 GB RAM, 8 TB storage.
- Each VM needs: 6 cores, 40 GB RAM, 600 GB storage.

(a) How many hosts are needed (equal capacity assumed)? How many servers are saved?
(b) How many VMs can one host run? Which resource limits it?
(c) A 24 GB VM is live-migrated over a 10 Gbps link. What is the ideal migration time?
(d) Give two risks of consolidation and how to reduce them.

<details><summary>Model answer</summary>

**(a)**
- Hosts = ⌈36 × 10 / 65⌉ = ⌈5.54⌉ = **6 hosts**. Always round up: 5 would exceed the 65% target.
- Saved = 36 − 6 = **30 servers**, an 83% reduction.

**(b)**

| Resource | Calculation | VMs |
|---|---|---|
| CPU | 48 ÷ 6 | 8 |
| RAM | 384 ÷ 40 = 9.6 | 9 |
| Storage | 8,000 ÷ 600 = 13.3 | 13 |

The smallest wins: **8 VMs**, limited by **CPU**. This ignores hypervisor overhead and overcommit.

**(c)**
- 24 GB = 24 × 8 = 192 Gb.
- 192 ÷ 10 = **19.2 seconds**.
- In reality it takes longer, because memory pages change during the copy and must be sent again.

**(d)**
- **One host failure takes down many applications.** Fix: run a cluster with **N+1 hosts** and high availability, so VMs restart on another host. Here, use 7 hosts instead of 6.
- **Noisy neighbour / resource contention.** Fix: resource reservations and limits, plus monitoring.
- **Hypervisor vulnerability, or VM escape.** Fix: patch the hypervisor, and separate sensitive workloads onto their own hosts.

**Marking points:**
- The consolidation formula with rounding up.
- The minimum across resources.
- GB converted to Gb (× 8).
- Two risks, each with a mitigation.

</details>

---

## Q7. PUE and cost ★★★ (8 marks)

A bank's data centre draws:
- IT equipment: **500 kW**;
- cooling: 240 kW;
- UPS losses: 35 kW;
- lighting: 15 kW;
- security and other: 10 kW.

(a) Calculate PUE and DCiE.
(b) A cooling upgrade brings PUE down to **1.3** with the same IT load. Find the power saved, the yearly energy saved, and the yearly saving at BDT 11 per kWh.
(c) Give three ways to lower PUE.

<details><summary>Model answer</summary>

**(a)**
- Total = 500 + 240 + 35 + 15 + 10 = **800 kW**.
  - Only the IT equipment is the IT load. UPS losses and lighting are facility overhead.
- PUE = 800 ÷ 500 = **1.6**.
- DCiE = 500 ÷ 800 × 100 = **62.5%**.

**(b)**
- New total = 500 × 1.3 = 650 kW.
- Saved = 800 − 650 = **150 kW** (18.75% of the total).
- Yearly energy = 150 × 24 × 365 = **1,314,000 kWh**.
- Yearly cost saved = 1,314,000 × 11 = **BDT 14,454,000** (about BDT 1.45 crore).

**(c)**
- **Hot aisle / cold aisle containment**, so hot and cold air do not mix.
- Raise the cold-aisle temperature within the recommended range (about 18–27 °C).
- **Free cooling** (outside air or water) when the weather allows.
- High-efficiency UPS, or in-row / liquid cooling.
- Consolidate by virtualization and switch off idle servers.
  - This lowers energy use, but note: PUE can rise if the facility load stays the same.

**Marking points:**
- Correct split of IT vs facility power.
- Both ratios.
- × 8,760 hours.
- Sensible improvement measures.

</details>

---

## Q8. Data centre in a risky location ★★★ (10 marks)

Bangladesh Bank's primary data centre is in Dhaka, which faces **flood and earthquake risk**.

(a) What design measures protect the primary site?
(b) Where and how should the DR site be set up?
(c) Which Uptime tier would you recommend for the primary site, and why? Explain N+1 versus 2N with a small example.

<details><summary>Model answer</summary>

**(a) The primary site.**
- **Flood:** place the data hall on upper floors (never a basement), on a raised foundation. Put generators and fuel tanks above flood level, with water sensors and drainage.
- **Earthquake:** a building designed to the seismic code, **seismically braced racks**, and flexible connections for pipes and cables.
- **Fire:** early smoke detection, and **clean-agent gas** suppression rather than water.
- **Power:** two utility feeds, UPS, and generators with fuel for at least a few days.
- **Physical security:** perimeter, mantrap, biometrics, CCTV.

**(b) The DR site.**
- Far enough away that one flood or earthquake cannot hit both. It should be in a **different seismic and flood zone**, typically hundreds of kilometres apart.
- It must still be reachable by staff and network links.
- **Replication:** asynchronous over that distance. Synchronous replication is possible only to a nearby third site.
- Run regular **DR drills**, and document failover and failback.

**(c) Tier and redundancy.**
- Recommend **Tier III at minimum**, preferably **Tier IV** for the central bank's payment systems (RTGS and similar).
  - Tier III (99.982%, about 1.6 hours of downtime a year) is **concurrently maintainable**: any part can be serviced without stopping the IT.
  - Tier IV (99.995%, about 26 minutes a year) is **fault tolerant**: it survives a single unplanned failure.
- **N+1 vs 2N example:** the load needs 4 UPS units (N = 4).
  - **N+1** installs 5, which survives one unit failure.
  - **2N** installs two complete independent sets of 4, so 8 units on separate A and B power paths, which survives the loss of an entire path.

**Marking points:**
- Specific flood and earthquake measures.
- The DR site's distance and different hazard zone.
- A tier recommendation with its meaning.
- A correct N+1 / 2N example.

</details>

---

## Q9. VM or container? ★★ (6 marks)

A bank is rebuilding its mobile-banking backend as about 20 small services (login, balance, transfer, notifications). Each service must start fast and scale on salary day. One service has its own database.

(a) VMs or containers: which, and why?
(b) What manages scaling and restarts?
(c) Where should the database's data live?

<details><summary>Model answer</summary>

**(a) Containers** (for example Docker).
- They share the host kernel, so they are small (megabytes, not gigabytes) and **start in seconds**.
- Many fit on one host.
- They behave the same from development to production.
- VMs give stronger isolation but are heavier and slower to start. Use VMs (or separate clusters) where strong isolation matters, for example the payment-transfer service.

**(b)** An orchestrator, **Kubernetes**:
- it runs pods across a cluster of nodes;
- it **restarts failed containers** (self-healing);
- it **scales** the number of replicas up and down with load (horizontal auto-scaling);
- it load-balances traffic through a Service.

**(c)** In a **persistent volume** (a Docker volume, or a Kubernetes persistent volume) or a managed database, **not inside the container**. A container's own filesystem disappears when the container is removed.

**Marking points:**
- Container with reasons (startup time, size, density).
- The isolation trade-off.
- Kubernetes self-healing and scaling.
- Volumes for persistent data.

</details>
