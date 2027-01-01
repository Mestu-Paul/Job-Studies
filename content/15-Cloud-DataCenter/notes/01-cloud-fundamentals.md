# Cloud Computing Fundamentals

Priority marks: **★★★** read first and learn to write it, **★★** read once and know the table, **★** only if time.

Related: [cyber security reading guide](../../10-Cyber-Security/README.md).

---

## 1. What cloud computing is ★★★

### What happens

**Scenario:** a bank wants to launch a new loan-application portal. The traditional way: buy servers, wait six weeks for delivery, rack them in the data centre, install the OS, and pay for them up front, whether the portal gets 100 users or 100,000. The cloud way: an engineer opens the provider's console, creates servers in minutes, pays per hour, and deletes them if the project fails.

**Cloud computing** means renting computing resources (servers, storage, databases, networks, software) **over the Internet, on demand, and paying for what you use**, instead of owning and running the hardware yourself.

The standard definition (from the US standards body NIST) gives **five essential characteristics**. A service is "cloud" only if it has all five:

| Characteristic | Meaning | Bank example |
|---|---|---|
| **On-demand self-service** | The customer creates resources alone, through a portal or API, with no human at the provider involved | An engineer creates a test server at midnight without calling anyone |
| **Broad network access** | Resources are reached over the network from any standard device | The portal is managed from a laptop or a phone browser |
| **Resource pooling** | The provider's hardware is shared by many customers (**multi-tenancy**); customers do not know or control which physical machine they are on | The bank's VM and another company's VM may run on the same physical server, kept apart by the hypervisor |
| **Rapid elasticity** | Capacity grows and shrinks quickly, often automatically, and looks unlimited to the customer | 4 servers on a normal day, 20 on salary day, back to 4 the next day |
| **Measured service** | Usage is metered (CPU-hours, GB stored, GB transferred) and billed | The monthly bill shows exactly which department used how much |

**On-premises vs cloud: the money side.**
- On-premises is **CapEx** (capital expenditure): a large payment up front for hardware that loses value, sized for the **peak** load, so it is idle most of the time.
- Cloud is **OpEx** (operating expenditure): a monthly bill that follows actual use. No large up-front cost, but a steady workload running 24×7 for years can end up **cheaper on-premises**.

### Key points

| Point | On-premises | Cloud |
|---|---|---|
| Cost model | CapEx, up front | OpEx, pay as you go |
| Time to get a server | Weeks | Minutes |
| Capacity | Fixed, sized for peak | Elastic |
| Hardware maintenance | The bank | The provider |
| Control and data location | Full | Shared; depends on contract and region |

**Exam line:** "Cloud computing is the on-demand delivery of computing resources over a network with pay-per-use billing; NIST defines it by five characteristics: on-demand self-service, broad network access, resource pooling, rapid elasticity and measured service."

---

## 2. Service models: IaaS, PaaS, SaaS ★★★

### What happens

Every IT system is a stack of layers. The service models differ only in **where the provider's responsibility stops and yours begins**.

```
                On-premises   IaaS          PaaS          SaaS
Application     [ YOU ]       [ YOU ]       [ YOU ]       [provider]
Data            [ YOU ]       [ YOU ]       [ YOU ]       [ YOU* ]
Runtime         [ YOU ]       [ YOU ]       [provider]    [provider]
Middleware      [ YOU ]       [ YOU ]       [provider]    [provider]
Operating sys.  [ YOU ]       [ YOU ]       [provider]    [provider]
Virtualization  [ YOU ]       [provider]    [provider]    [provider]
Servers         [ YOU ]       [provider]    [provider]    [provider]
Storage         [ YOU ]       [provider]    [provider]    [provider]
Networking      [ YOU ]       [provider]    [provider]    [provider]

* In SaaS you still own your data and control who in your organisation can see it.
```

- **IaaS (Infrastructure as a Service):** you rent virtual machines, disks and networks. You install and patch the OS, install the runtime, deploy the app. Most control, most work. Examples: Amazon EC2, Azure Virtual Machines, Google Compute Engine.
- **PaaS (Platform as a Service):** you upload your code; the provider runs the OS, runtime (Java, Python, .NET), scaling and patching. Examples: Google App Engine, Azure App Service, Heroku, managed databases such as Amazon RDS.
- **SaaS (Software as a Service):** you use a finished application through a browser. You only configure it and manage users. Examples: Microsoft 365, Gmail, Salesforce, Zoom.

**Choosing a model, scenario style:**

| Situation | Model | Why |
|---|---|---|
| A startup wants to write code and deploy it, with no servers, OS or runtime to manage | **PaaS** | The provider handles everything below the code |
| A bank must run a vendor's banking software that needs a specific OS version and custom security agents | **IaaS** | Only IaaS gives control of the OS |
| A bank's HR department needs email and document sharing for 2,000 staff | **SaaS** | A finished product; nothing to build |
| A developer team wants a test server to try a new Linux tool | **IaaS** | Full OS access needed |

### Key points

| | IaaS | PaaS | SaaS |
|---|---|---|---|
| You get | VMs, storage, network | A platform to run code | A ready application |
| You manage | OS, runtime, app, data | App and data | Users, settings, data |
| Control | Highest | Medium | Lowest |
| Typical user | System administrator | Developer | End user |
| Example | EC2, Azure VM | App Engine, Heroku | Gmail, Microsoft 365 |

**Exam line:** "IaaS provides virtual infrastructure and leaves the OS and above to the customer, PaaS provides a managed platform where the customer deploys only code and data, and SaaS provides a complete application used over the Internet."

---

## 3. Shared responsibility model ★★★

### What happens

**Scenario:** a bank runs its internet-banking portal on a public cloud. One morning the provider's region has a failure; the portal is down for five hours. Customers cannot pay bills, complaints flood in, and the regulator asks for a report. Who is responsible?

In the cloud, security and reliability are **split** between the provider and the customer. The usual summary:
- The provider is responsible for **security OF the cloud**: physical data centres, hardware, the hypervisor, the provider's network, and keeping its own services up as promised in the SLA.
- The customer is responsible for **security IN the cloud**: its data, user accounts and passwords, access rights, OS patching (in IaaS), application code, encryption choices, and **how the system is designed to survive a failure**.

**For the outage scenario:**

| | Cloud provider | Bank |
|---|---|---|
| Technical | Find and fix the fault, restore the service, publish a root-cause report | Should have designed for failure: run in **two or more availability zones or regions**, with automatic failover; keep backups; have a tested DR plan |
| Contractual / legal | Pay **SLA service credits** (usually a % discount on the bill) if availability fell below the promised level; meet contract duties on notification and data protection | Remains **fully accountable to its customers and to the regulator**; an outsourced service does not outsource the responsibility |
| Communication | Notify the customer quickly through the status page and support | Inform customers (SMS, website, branches), report the incident to the regulator as its guideline requires |
| After the incident | Share root-cause analysis | Review the contract, add multi-region design, test the exit plan |

The key lesson: **SLA credits are small** (a discount on the monthly bill), while the bank's losses (lost transactions, reputation, regulatory penalty) are large. So a bank must **design for failure** itself, not rely on the provider's promise.

**An exit strategy** is also part of the bank's responsibility: a plan to move the service to another provider or back in-house if the provider fails, changes terms, or shuts down. Regulators usually expect it for critical outsourced services.

### Key points

- Provider: security **of** the cloud. Customer: security **in** the cloud.
- The split moves with the model: in IaaS the customer patches the OS; in SaaS the provider does.
- Data, identities and access are **always** the customer's responsibility.
- Accountability to customers and the regulator **never moves** to the provider.

**Exam line:** "Under the shared responsibility model the provider secures the physical infrastructure and platform, while the bank remains responsible for its data, access control and resilient design, and stays accountable to customers and the regulator even when the provider causes the outage."

---

## 4. Deployment models: public, private, hybrid, community ★★★

### What happens

The deployment model answers: **who owns the cloud and who shares it?**

- **Public cloud:** owned by a provider (AWS, Azure, Google Cloud), shared by many unrelated customers over the Internet. Cheapest to start, most elastic, least control over where data sits.
- **Private cloud:** cloud technology (self-service, virtualization, automation) used by **one organisation only**, in its own data centre or dedicated hardware at a provider. Most control and isolation, but the organisation pays for and runs the hardware.
- **Hybrid cloud:** a private cloud or on-premises system **connected** to a public cloud, with data and workloads moving between them. Sensitive parts stay private; bursty or public-facing parts use public cloud.
- **Community cloud:** shared by **several organisations with the same needs** (same regulations, same security level), for example several banks sharing a cloud built to banking rules, or government agencies sharing a government cloud. Cost is split; rules fit all members.

**Hybrid vs multi-cloud.** They are different ideas:
- **Hybrid** = private + public, connected and working together.
- **Multi-cloud** = using **two or more public cloud providers** (for example AWS for one system and Azure for another). The aim is to avoid depending on one vendor (lock-in) and to survive one provider's outage.
- An organisation can be both at once.

**Which fits a bank?**

| Workload | Suggested model | Reason |
|---|---|---|
| Core banking system, customer account data | Private cloud / on-premises | Highest sensitivity; full control; **data residency**: the regulator's guideline may require customer data to stay in the country |
| Internet-banking front end, mobile app back end | Hybrid | Public cloud absorbs traffic spikes; account data is fetched from the private core |
| Email, office tools, HR | Public SaaS | Low sensitivity, standard products |
| A shared KYC or fraud-data platform for several banks | Community cloud | Same rules, shared cost |
| Development and test servers (with masked data) | Public cloud | Cheap, created and deleted on demand |

### Key points

| | Public | Private | Hybrid | Community |
|---|---|---|---|---|
| Users | Many unrelated | One organisation | One organisation, both sides | A group with shared needs |
| Cost | Lowest start-up | Highest | Medium | Shared |
| Control / security | Lowest | Highest | Mixed | High |
| Scalability | Very high | Limited by own hardware | High (burst to public) | Medium |

**Exam line:** "A bank typically uses a hybrid model: core banking and customer data in a private cloud for control and data residency, and the public cloud for elastic front-end and non-sensitive workloads."

---

## 5. Elasticity vs scalability ★★★

### What happens

**Scenario:** the internet-banking portal normally needs 4 servers. On salary day, between 9 am and 1 pm, traffic rises five times. In 2027 the bank also expects its customer base to double.

- **Scalability** is the ability of a system to **handle more load by adding resources**. It is a design property, usually about **planned, long-term growth**: the customer base doubling over a year.
- **Elasticity** is the ability to **add and remove resources automatically and quickly to match the current load**, then give them back. It is about **short-term ups and downs**: the salary-day spike.

**Two ways to scale:**
- **Vertical scaling (scale up):** give one server more CPU and RAM (4 cores → 16 cores). Simple, no code change, but there is a maximum machine size, it often needs a restart, and one server is still a single point of failure.
- **Horizontal scaling (scale out):** add more servers behind a load balancer (4 → 20). Almost unlimited and fault tolerant, but the application must be designed for it (for example, no session stored on one server only).

**Auto-scaling** is how elasticity works in practice. The bank sets rules:
- minimum 4 servers, maximum 30;
- if average CPU > 70% for 5 minutes, add 2 servers;
- if average CPU < 30% for 15 minutes, remove 1 server.

On salary day the group grows to 20 servers, and in the afternoon it shrinks back to 4. The bank pays for the 20 only for those hours. An on-premises bank would have to buy 20 servers permanently and leave 16 idle on most days.

### Key points

| | Scalability | Elasticity |
|---|---|---|
| Question it answers | Can the system grow? | Does it grow **and shrink** automatically with demand? |
| Time frame | Long term, planned | Short term, real time |
| Direction | Mainly up | Up and down |
| Example | Plan for double the customers next year | 4 → 20 → 4 servers on salary day |

- Vertical = bigger machine; horizontal = more machines.
- Elasticity needs horizontal scaling + auto-scaling + a load balancer.

**Exam line:** "Scalability is a system's capacity to handle growth by adding resources, while elasticity is the automatic, real-time addition and removal of resources to match fluctuating demand, as on a bank's salary day."

---

## 6. Serverless, FaaS and other "as a Service" ★★

### What happens

**Serverless** does not mean there are no servers. It means the customer **never sees or manages them**: no VM to create, no OS to patch, no capacity to plan. The provider runs the code when needed and charges only for the time it actually runs.

**FaaS (Function as a Service)** is the main form of serverless. You write a small function; the provider runs it **in response to an event** and bills per call and per millisecond.

Example: whenever a customer uploads a cheque image to cloud storage, a function starts automatically, resizes the image, runs a check, stores the result and stops. With no uploads, nothing runs and the cost is zero. Examples: AWS Lambda, Azure Functions, Google Cloud Functions.

**Limits to know:**
- **Cold start:** if the function has not run recently, the first call waits while the provider starts it (from a fraction of a second to a few seconds). Bad for latency-critical paths such as card authorisation.
- Functions have a **maximum run time** and keep no state between calls.
- Strong **vendor lock-in**: each provider's function platform differs.
- For a steady, always-busy workload, serverless can cost **more** than a normal server.

**Other "as a Service" names:**

| Name | What you get |
|---|---|
| **STaaS** (Storage as a Service) | Rented storage paid per GB: object storage such as Amazon S3, used for backups and archives |
| **DBaaS** | A managed database: the provider handles installation, patching and backups |
| **DRaaS** | Disaster recovery as a service: the provider keeps a replica and runs failover |
| **SECaaS** | Security services (email filtering, DDoS protection) from the cloud |

### Key points

- Serverless = no server management, pay per execution, scales to zero.
- FaaS = event-triggered functions.
- Good for: event processing, scheduled jobs, spiky light workloads. Not for: long-running, latency-critical or steady heavy workloads.

**Exam line:** "Serverless computing lets developers run event-driven functions (FaaS) without managing servers, paying only for execution time, at the cost of cold-start delays and vendor lock-in."

---

## 7. Multi-tenancy in SaaS ★★

### What happens

**Multi-tenancy** means **one running copy of an application serves many customers (tenants)**, each seeing only its own data. Gmail is one system serving millions of organisations. This is how SaaS keeps costs low: one code base, one upgrade for everyone.

The design question: **how do you keep tenants' data apart in the database?**

**Scenario:** a fintech company builds an online shop platform for 500 merchants (vendors). Should all merchants share one database, or does each get its own?

| | One shared database (a `tenant_id` column in every table) | Separate database per tenant |
|---|---|---|
| Cost | Lowest; one database to run | Highest; 500 databases |
| Isolation | Weakest; one missing `WHERE tenant_id = ?` leaks data to another tenant | Strongest; a bug cannot cross tenants |
| Backup / restore of one tenant | Hard | Easy |
| Per-tenant customisation | Hard | Easy |
| Operations (upgrades, schema changes) | One change | 500 changes |
| "Noisy neighbour" (one tenant slows others) | Yes | No |

**Answer pattern:** for many small merchants, a **shared database with `tenant_id` and row-level security** is the economical choice. For large or regulated tenants (a bank as a tenant, with contract and audit needs), give **a separate database**. Many platforms mix both: shared for small tenants, dedicated for premium ones. A middle option is **one database with a separate schema per tenant**.

### Key points

- Multi-tenancy = one instance, many isolated customers; it is what makes SaaS cheap.
- The trade-off is always **cost and simplicity vs isolation and customisation**.

**Exam line:** "SaaS relies on multi-tenant architecture, where one application instance serves many tenants; a shared database is cheaper, while a database per tenant gives stronger isolation and easier per-tenant backup at higher cost."

---

## 8. Service Level Agreement (SLA) ★★★

### What happens

An **SLA** is the part of the contract where the provider **promises measurable service levels** and states what happens if it fails. Without an SLA, "the service should be good" cannot be enforced.

**What an SLA contains:**
- **Availability** target, for example 99.9% per month, and how it is measured.
- **Performance**: response time, throughput.
- **Support**: response time for a critical ticket (say 15 minutes), support hours, escalation path.
- **Recovery**: RTO and RPO commitments, backup frequency.
- **Security and data**: encryption, data location, breach notification time, data return and deletion at contract end.
- **Service credits**: the compensation when the target is missed.
- **Exclusions**: planned maintenance, customer's own faults, force majeure.

**Allowed downtime for each availability level:**

| Availability | "Nines" | Downtime per year | Downtime per 30-day month |
|---|---|---|---|
| 99% | two | 87.6 hours (3.65 days) | 7.2 hours |
| 99.9% | three | 8.76 hours | 43.2 minutes |
| 99.99% | four | 52.56 minutes | 4.32 minutes |
| 99.999% | five | 5.26 minutes | 26 seconds |

Formula: allowed downtime = total time × (1 − availability). Each extra nine cuts the downtime by 10 times.

**Worked example.** The SLA promises 99.9% monthly. In a 30-day month (720 hours) the service is down for 2 hours.
- Actual availability = (720 − 2) / 720 × 100 = **99.72%**.
- 99.72% < 99.9%, so the SLA is **breached**; allowed downtime was only 43.2 minutes.
- The bank claims the service credit written in the contract (for example, 10% of that month's bill).

**Why SLAs matter:** they set clear expectations, make the provider accountable, let the bank plan its own design (if the provider promises 99.9% but the bank needs 99.99%, the bank must add redundancy itself), and give evidence for the regulator.

### Key points

- SLA = measurable promises + remedies.
- Know the nines table and the formula.
- A credit compensates the bill, not the bank's real loss.

**Exam line:** "An SLA defines the provider's measurable commitments such as availability, support response, RTO/RPO and data handling, and the service credits payable when they are missed; 99.9% availability allows about 8.76 hours of downtime a year."

---

## 9. Load balancing ★★

### What happens

A **load balancer** sits in front of a group of servers and **spreads incoming requests among them**, so no single server is overloaded and a failed server is skipped.

```
                         ┌──► Web server 1
Customers ──► Load  ─────┼──► Web server 2
              balancer   └──► Web server 3  (failed: health check removes it)
```

How it works:
1. Customers connect to one address (the load balancer), not to individual servers.
2. The load balancer picks a server using an **algorithm** and forwards the request.
3. **Health checks**: every few seconds it asks each server (for example, requests `/health`). A server that fails to answer is taken out of rotation until it recovers.
4. With auto-scaling, new servers register themselves and start receiving traffic.

**Common algorithms:**

| Algorithm | How it picks | Good for |
|---|---|---|
| Round robin | 1, 2, 3, 1, 2, 3 ... in turn | Identical servers, similar requests |
| Weighted round robin | Stronger servers get more turns | Servers of different sizes |
| Least connections | The server with the fewest active connections | Requests of very different lengths |
| IP hash | A hash of the client's IP always picks the same server | Keeping a user on one server (session stickiness) |

**Layer 4 vs Layer 7:**
- **L4 (transport layer)** decides only by IP address and port. Very fast, does not read the content.
- **L7 (application layer)** reads the HTTP request (URL, headers, cookies). It can send `/loan/*` to loan servers and `/cards/*` to card servers, terminate TLS, and work with a WAF. Slower but smarter.

### Key points

- Load balancing = distribute load + remove failed servers + enable horizontal scaling.
- The load balancer itself must be redundant (a pair), or it becomes a single point of failure.

**Exam line:** "A load balancer distributes client requests across a pool of servers using algorithms such as round robin or least connections, and uses health checks to stop sending traffic to failed servers."

---

## 10. Cloud security and data privacy controls ★★

### What happens

Moving to the cloud does not remove any security duty; the bank's part of the shared responsibility model (section 3) needs these controls. Details of each are in the [cyber security notes](../../10-Cyber-Security/README.md).

| Area | Controls |
|---|---|
| **Protect the data** | Encryption **at rest** (AES-256 on disks, databases, backups) and **in transit** (TLS); **key management**: the bank holds its own keys, ideally in an HSM (hardware security module), so the provider cannot read the data; data masking or tokenization in test systems |
| **Control who gets in** | IAM (identity and access management) with **least privilege** and role-based access; **MFA** for all admin accounts; no shared root account; review access regularly |
| **Protect the network** | Private subnets for databases; **security groups** (cloud firewall rules per server); **WAF** in front of web apps; DDoS protection; private link or VPN to the bank's data centre |
| **Watch and record** | Central logging of every admin action, SIEM alerts, configuration monitoring (a storage bucket accidentally made public is a very common cloud breach) |
| **Survive loss** | Backups in another region, tested restores, immutable copies against ransomware |
| **Stay legal** | **Data residency**: keep customer data in approved locations as the regulator's guideline may require; audit rights in the contract; breach notification duties |
| **Overall approach** | **Zero trust**: never trust by network location; verify every user, device and request |

### Key points

- Most cloud breaches come from the **customer's misconfiguration** (open storage, weak IAM), not from the provider.
- "Bring your own key" keeps the bank in control of its encrypted data.

**Exam line:** "A bank secures cloud data with encryption at rest and in transit under its own key management, strict IAM with MFA and least privilege, network controls such as security groups and a WAF, continuous logging, cross-region backups and data-residency compliance."

---

## 11. Cloud vs cluster vs grid vs distributed computing ★

### Key points

| | Distributed computing | Cluster computing | Grid computing | Cloud computing |
|---|---|---|---|---|
| Idea | The general idea: many computers working together over a network | Many similar computers, tightly connected in **one place**, acting as **one system** | Many **different** computers in **different places and organisations** sharing idle power for a big task | Resources delivered **as a paid service on demand** |
| Ownership | Any | One organisation | Many organisations | Provider; customers rent |
| Hardware | Any | Usually identical | Mixed | Virtualized pools |
| Example | Any networked system | A database cluster for failover | Scientific projects using volunteers' PCs | AWS, Azure |

Distributed computing is the parent idea; cluster, grid and cloud are kinds of it.

**Exam line:** "A cluster is tightly coupled identical machines in one place, a grid is loosely coupled machines across organisations, and cloud delivers virtualized resources as an on-demand, metered service."

---

## 12. Automation vs orchestration; provisioning vs scheduling ★

### Key points

| Term | Meaning | Example |
|---|---|---|
| **Automation** | One task done by a script or tool without a human | A script that creates one VM |
| **Orchestration** | Many automated tasks **coordinated in the right order** into a full workflow | Create network → VMs → database → deploy app → register with load balancer → run tests (tools: Terraform, Kubernetes, Ansible) |
| **Resource provisioning** | **Giving** resources to a user or service: deciding what and how much, and creating it | Allocate 3 VMs with 8 GB RAM for the loan portal |
| **Resource scheduling** | Deciding **when and on which physical host** each workload runs | Place a VM on the least-loaded host; run the nightly batch at 2 am |

Automation is a single step; orchestration is the whole sequence. Provisioning answers "what and how much", scheduling answers "where and when".

---

## 13. Advantages and risks of cloud for a bank ★★

### Key points

| Advantages | Risks and their answers |
|---|---|
| No large up-front hardware cost | **Vendor lock-in** → use portable tools (containers, Terraform), keep an exit plan |
| New services launched in days | **Provider outage** → multi-zone or multi-region design, DR plan |
| Elastic capacity for peaks | **Data sovereignty** (data stored abroad, foreign law access) → in-country region or private cloud, contract clauses |
| Built-in backups, DR options and security tools | **Surprise cost** (forgotten resources, data transfer fees) → budgets, alerts, tagging |
| Provider handles hardware and physical security | **Less control and visibility** → audit rights, logs, certifications (ISO 27001, SOC 2) |
| Global reach, managed services (AI, analytics) | **Misconfiguration breaches** → least privilege, configuration monitoring |

**Exam line:** "Cloud gives a bank cost flexibility, speed and elasticity, but it must manage vendor lock-in, outages, data sovereignty, cost control and misconfiguration through design, contracts and governance."

---

## Quick revision

| # | Question | One-line answer |
|---|---|---|
| 1 | Five NIST characteristics | On-demand self-service, broad network access, resource pooling, rapid elasticity, measured service |
| 2 | IaaS / PaaS / SaaS | You manage OS and up / only code and data / only users and data |
| 3 | Startup wants to deploy code only | PaaS |
| 4 | Shared responsibility | Provider: security **of** the cloud; customer: security **in** the cloud |
| 5 | Who answers to the regulator in an outage | The bank, always |
| 6 | Hybrid vs multi-cloud | Private + public together vs two or more public providers |
| 7 | Elasticity vs scalability | Automatic up-and-down with demand vs ability to grow |
| 8 | 99.9% availability per year | About 8.76 hours of downtime allowed |
| 9 | Serverless drawback | Cold start and vendor lock-in |
| 10 | Most common cause of cloud breaches | Customer misconfiguration |
