# Backup, Disaster Recovery and Availability

Priority: ★★★ asked often or very likely · ★★ likely · ★ only if time.

Past-question pattern: "backup vs DR", "what are RPO and RTO", "compare DR strategies", and short numericals (availability, MTBF/MTTR, restore time, cost of downtime). Bangladesh Bank likes a bank scenario, so section 10 gives a full answer outline.

A shorter version of sections 2 and 4 is in [Big data and data security](../../17-Fintech/notes/03-big-data-data-security.md), sections 11–12. This note goes deeper.

---

## 1. Backup vs disaster recovery vs BCP ★★★

### What happens

**Scenario:** on Monday a clerk deletes 200 loan records by mistake. On Wednesday a fire destroys the bank's main server room. In both cases the bank must get back to work, but the two problems are very different.

- **Backup** is a **copy of data** kept somewhere else, so lost or damaged data can be brought back. Monday's deleted records are restored from last night's backup. The servers themselves are fine.
- **Disaster recovery (DR)** is the **plan and the spare infrastructure** to bring **IT systems** back after a major failure: the whole site is gone, so the bank needs other servers, network, storage, the data (from backup or replication) and a tested procedure to switch to them. Wednesday's fire needs DR.
- **Business continuity planning (BCP)** is wider still: how the **whole business** keeps running. It covers people, branches, manual fallback (paper vouchers when the system is down), communication with customers and the regulator, and alternate offices. DR is the IT part of BCP.

```
BCP  (whole business: people, branches, customers, regulator)
 └── DR  (IT systems: servers, network, applications at another site)
      └── Backup  (copies of data)
```

### Key points

| | Backup | Disaster recovery | BCP |
|---|---|---|---|
| Protects | Data | IT services | The whole business |
| Handles | Deletion, corruption, ransomware | Site loss: fire, flood, power, major outage | Any disruption, including staff and building |
| Answers | "Can I get the data back?" | "How fast are systems running again, and where?" | "Can we keep serving customers?" |
| Measured by | RPO (how much data lost) | RTO and RPO | Maximum tolerable downtime of each business process |
| Without the others | Data safe but nothing to run it on | Systems up, but no one knows what to do | — |

**Exam line:** "Backup protects data, disaster recovery restores IT services after a major failure, and business continuity keeps the whole business operating; backup is part of DR, and DR is part of BCP."

---

## 2. Full, incremental and differential backup ★★★

### What happens

**Scenario:** a bank branch server takes a **full backup every Friday night** and a smaller backup every other night. The server fails on **Thursday morning**. What must be restored depends on the backup type.

- **Full:** copies **everything**, every time.
- **Incremental:** copies only what changed **since the last backup of any kind** (full or incremental).
- **Differential:** copies everything that changed **since the last full backup**. It keeps growing through the week.

Say 10 GB of data changes each day and the full data set is 500 GB.

| Night | Incremental backs up | Differential backs up |
|---|---|---|
| Fri | Full: 500 GB | Full: 500 GB |
| Sat | Sat's changes: 10 GB | Sat's changes: 10 GB |
| Sun | Sun's changes: 10 GB | Sat + Sun: 20 GB |
| Mon | Mon's changes: 10 GB | Sat–Mon: 30 GB |
| Tue | Tue's changes: 10 GB | Sat–Tue: 40 GB |
| Wed | Wed's changes: 10 GB | Sat–Wed: 50 GB |

**Failure on Thursday morning. What is needed to restore?**

- **Incremental:** Friday full **+ Sat + Sun + Mon + Tue + Wed** incrementals, applied **in order**. Six sets. If Monday's incremental is damaged, everything after it is useless.
- **Differential:** Friday full **+ Wednesday's differential only**. Two sets.
- **Full every night:** only Wednesday's full. One set, but 500 GB every night.

### Key points

| | Full | Incremental | Differential |
|---|---|---|---|
| Backup time and space | Most | **Least** | Medium, grows daily |
| Restore needs | Last full | Last full + **every** incremental since | Last full + **last** differential |
| Restore speed | **Fastest** | Slowest | Medium |
| Risk | Low | One broken link breaks the chain | Low |

- Trade-off: **small, fast backups (incremental) mean slow, fragile restores**; fast restores (full) mean big, slow backups.
- Common mix: weekly full + daily incremental (saves space) or weekly full + daily differential (faster restore).

**Exam line:** "Incremental backs up changes since the last backup and is smallest but slowest to restore; differential backs up changes since the last full and needs only the last full plus the last differential to restore."

---

## 3. The 3-2-1 rule, offline copies and test restores ★★★

### What happens

**Scenario:** ransomware encrypts a bank's file server. The IT team goes to the backup server, which sat on the same network with the same admin password, and finds the backups encrypted too.

The **3-2-1 rule** prevents this:
- **3** copies of the data (the live data + 2 backups),
- on **2** different kinds of media (for example disk and tape, or disk and cloud storage),
- with **1** copy **off-site** (another city, or a cloud region).

Modern addition, **3-2-1-1-0**:
- **1** copy **offline or immutable** (cannot be changed or deleted for a set period, even by an admin), so ransomware cannot reach it;
- **0** errors after a **test restore**.

A backup that has never been restored is only a hope. Banks schedule regular **restore drills**: pick a backup, restore it to a test server, check the data opens and matches.

**RAID is not backup.** RAID 1, 5, 6 and 10 keep a server running when a **disk** fails. But a deleted record, a ransomware attack or a fire affects every disk in the array at once. RAID gives **availability**, backup gives **recoverability**. RAID levels are explained in [Disk scheduling and RAID](../../04-Operating-System-Linux/notes/15-disk-scheduling.md).

### Key points

- 3 copies, 2 media, 1 off-site; plus 1 offline/immutable, 0 restore errors.
- Backups need their own separate credentials, network segment and encryption.
- Test restores prove a backup works; record restore time, because it feeds RTO.

**Exam line:** "Follow the 3-2-1 rule with at least one offline or immutable copy, and prove backups with regular test restores; RAID protects against disk failure, not data loss."

---

## 4. RPO and RTO ★★★

### What happens

**Scenario:** a bank's card-management system is backed up every 4 hours (00:00, 04:00, 08:00, 12:00, 16:00, 20:00). The server fails at **14:50**. The team restores the 12:00 backup on a spare server, and the system is back at **17:20**.

```
        last backup          failure                  service back
           12:00              14:50                      17:20
  ───────────┼──────────────────┼──────────────────────────┼──────► time
             │◄──── data lost ─►│◄────── downtime ────────►│
             │   2 h 50 min     │        2 h 30 min        │
                  (RPO side)             (RTO side)
```

- **RPO (Recovery Point Objective):** the **maximum data loss** the business accepts, measured as **time back from the failure**. "We can lose at most X hours of transactions." It looks **backward**.
- **RTO (Recovery Time Objective):** the **maximum downtime** the business accepts, from the failure until service is back. It looks **forward**.

Check against the targets, **RPO = 4 h** and **RTO = 3 h**:
- Data lost = 14:50 − 12:00 = **2 h 50 min** ≤ 4 h → **RPO met**.
- Downtime = 17:20 − 14:50 = **2 h 30 min** ≤ 3 h → **RTO met**.

What controls each one:
- **RPO is set by how often data is copied.** Backups every 4 h give an RPO of up to 4 h. Replication every minute gives about 1 minute. Synchronous replication gives nearly zero.
- **RTO is set by how ready the recovery site is**: how long to get hardware, restore data and start applications (section 5).

Smaller RPO and RTO cost more. Each system gets targets according to how critical it is: core banking and RTGS need minutes; the staff canteen menu system can wait a day.

### Key points

| | RPO | RTO |
|---|---|---|
| Question | How much **data** can we lose? | How long can we be **down**? |
| Direction | Backward from the failure | Forward from the failure |
| Reduced by | More frequent backup, replication | Hot/warm standby, automation, tested runbooks |
| Zero means | No data loss (synchronous replication) | No downtime (active-active) |

- "Is the RTO met?" → actual downtime ≤ RTO. "Is the RPO met?" → time since last good copy ≤ RPO.

**Exam line:** "RPO is the maximum acceptable data loss measured in time before the failure, set by backup or replication frequency; RTO is the maximum acceptable downtime after the failure, set by the DR strategy."

---

## 5. DR strategies and recovery sites ★★★

### What happens

**Scenario:** the bank must decide how to protect two systems: **core banking** (every branch, ATM and app depends on it) and the **HR/payroll system** (used by the HR team; a day's delay is tolerable). One DR design for both would either waste money on HR or put core banking at risk.

Four common strategies, from cheapest and slowest to most expensive and fastest:

1. **Backup and restore:** only backups are kept at the DR site or in cloud storage. After a disaster, servers are set up and data is restored. Slow: hours to days.
2. **Pilot light:** a minimal version always runs at the DR site: the **database is kept replicated**, but application servers are off or tiny. In a disaster, the application servers are started and scaled up. Tens of minutes to a few hours.
3. **Warm standby:** a **smaller but fully working copy** of the whole system runs at the DR site all the time, with data replicated. In a disaster, it is scaled up and traffic is switched. Minutes.
4. **Multi-site active-active:** two or more sites run **full production at the same time** and share the load. If one fails, the others keep serving. Near-zero RTO and RPO.

| Strategy | Classic site name | What runs at DR site | RTO | RPO | Cost |
|---|---|---|---|---|---|
| Backup and restore | **Cold site** (space, power, network; no ready systems) | Nothing; backups only | Hours–days | Hours (last backup) | Lowest |
| Pilot light | Cold–warm | Replicated database only | ~1–few hours | Minutes | Low |
| Warm standby | **Warm site** (hardware ready, some data) | Small working copy | Minutes–1 hour | Seconds–minutes | Medium |
| Active-active | **Hot site** (full, live, in sync) | Full production | Near zero | Near zero | Highest |

**Choice for the scenario:**
- **Core banking:** warm standby at minimum, ideally active-active or a hot site with synchronous or near-synchronous replication, because every minute down stops all branches and payments.
- **HR/payroll:** backup and restore (cold) is enough; RTO of a day and RPO of a night's backup are acceptable, and it costs little.

In Bangladesh, banks keep a **DR site in a different seismic and flood zone** from the primary data centre (for example, primary in Dhaka, DR outside Dhaka), because a single regional disaster must not hit both.

### Key points

- Pick the strategy per system from its RTO/RPO and the cost of downtime, not one size for all.
- Cold = space only; warm = hardware + some data; hot = live, in sync.
- DR site must be far enough away to avoid the same disaster.

**Exam line:** "DR strategies range from backup-and-restore (cold site, cheapest, slowest) through pilot light and warm standby to active-active multi-site (hot site, near-zero RTO and RPO, most expensive); critical systems like core banking justify hot or warm standby."

---

## 6. Synchronous vs asynchronous replication ★★

### What happens

**Scenario:** the bank replicates its core banking database from Dhaka to a DR site 250 km away. Should a transaction wait for the DR copy before saying "done"?

- **Synchronous:** the primary writes the data, sends it to the DR site, and **waits for the DR site to confirm** before telling the customer "transaction successful". Both copies are always identical, so **RPO = 0**. But every transaction waits for the round trip, so it works only over **short distances** (usually under about 100 km) and needs a fast, reliable link.
- **Asynchronous:** the primary confirms to the customer at once and sends the change to the DR site **shortly after**. No waiting, so it works over **any distance**. But if the primary dies, the last few seconds of changes not yet sent are **lost**: RPO is small but **not zero**.

Common bank design: synchronous to a nearby second data centre in the same city + asynchronous to a far DR site.

### Key points

| | Synchronous | Asynchronous |
|---|---|---|
| Transaction waits for DR copy | Yes | No |
| RPO | Zero | Seconds–minutes |
| Distance | Short | Long |
| Effect on speed | Slower writes | No effect |

**Exam line:** "Synchronous replication gives zero data loss but adds latency and limits distance; asynchronous replication allows long distances without slowing transactions but can lose the last few seconds of data."

---

## 7. Failover, failback and DRaaS ★★

### What happens

**Scenario:** the primary data centre loses power and its generator fails.

1. **Detect:** monitoring sees the primary is not responding (heartbeats stop, health checks fail). A person or an automatic rule declares a disaster.
2. **Failover:** traffic is switched to the DR site: DNS or the load balancer points users there, the DR database is promoted to primary, applications start.
3. **Run at DR:** the bank operates from the DR site; staff follow the runbook; customers are informed if needed.
4. **Repair and resync:** the primary is fixed; changes made at DR during the outage are copied **back** to the primary.
5. **Failback:** in a planned window, traffic is switched back to the primary and the DR site returns to standby.

Failback is often harder than failover: data changed at DR must be synced back without loss, and it is done in a planned, tested way, not in a hurry.

**DRaaS (Disaster Recovery as a Service):** a cloud provider keeps replicated copies of the bank's servers and can start them in its cloud on demand. The bank pays mainly for storage until a disaster, instead of owning a second data centre. Regulators usually require that customer data stays in allowed locations and that the bank keeps control and audit rights.

### Key points

- Failover = switch to DR; failback = return to the primary after repair and resync.
- Both must be **rehearsed** in DR drills; an untested failover often fails when needed.
- DRaaS turns DR into a pay-per-use cloud service.

**Exam line:** "Failover moves services to the standby site when the primary fails; failback returns them after the primary is repaired and data resynchronised; DRaaS provides this standby capacity as a cloud service."

---

## 8. Availability maths ★★★

### What happens

**Scenario:** the bank's SLA with a cloud provider promises "99.9% availability". Is that good enough, and how do different parts combine?

**Formula box**

```
Availability (%) = (Total time − Downtime) / Total time × 100

Availability     = MTBF / (MTBF + MTTR)
   MTBF = Mean Time Between Failures = total uptime / number of failures
   MTTR = Mean Time To Repair        = total repair time / number of failures

Allowed downtime per year = (1 − A) × 8,760 hours   (365 × 24)

Series    (all must work):   A = A1 × A2 × A3 ...
Parallel  (any one enough):  A = 1 − (1 − A1) × (1 − A2) ...

Restore time = Data size / Transfer speed   (convert units first)
Downtime cost = Hours down × Loss per hour
```

**MTTF** (Mean Time To Failure) is used for parts that are **replaced, not repaired**, such as a disk or a fan. MTBF is for repairable systems.

**(a) Availability from downtime.** A 30-day month has 720 hours. The internet-banking server was down 5 h 36 min = 5.6 h.
A = (720 − 5.6) / 720 × 100 = **99.22%**.

**(b) MTBF and MTTR.** Over 2,000 hours a server failed 4 times; total repair time was 20 h.
- MTTR = 20 / 4 = **5 h**
- MTBF = (2,000 − 20) / 4 = **495 h**
- A = 495 / (495 + 5) = 495 / 500 = **99%**

Shorter repair (lower MTTR) raises availability as much as fewer failures (higher MTBF).

**(c) The "nines".**

| Availability | Downtime per year | Roughly |
|---|---|---|
| 99% ("two nines") | 87.6 h | 3.65 days |
| 99.9% | 8.76 h | ~8 h 46 min |
| 99.99% | 52.56 min | under an hour |
| 99.999% ("five nines") | 5.26 min | ~5 minutes |

So a 99.9% SLA still allows almost 9 hours down a year; that may be a whole salary day.

**(d) Series and parallel.** A request passes web server (99.9%) → application server (99.5%) → database (99.8%). All three must work, so they are **in series**:
A = 0.999 × 0.995 × 0.998 = **0.9920 → 99.20%** (about 70 h down a year). A chain is **weaker than its weakest part**.

Now two web servers behind a load balancer, **each 99%**. The service is down only if **both** fail, so they are **in parallel**:
A = 1 − (0.01 × 0.01) = 1 − 0.0001 = **99.99%**. Two ordinary servers together beat one expensive one.

Combined: that parallel pair (99.99%) in series with a 99.9% database → 0.9999 × 0.999 = **99.89%**.

**(e) Restore time.** Restore 750 GB from backup at 125 MB/s, taking 1 GB = 1,000 MB:
750,000 MB / 125 MB/s = 6,000 s = **1 h 40 min** (plus startup and checks). If the RTO is 1 hour, restoring from backup cannot meet it; a standby copy is needed.

**(f) Cost of downtime.** The bank loses Tk 15 lakh per hour when cards and the app are down.
- Without DR, recovery takes 12 h → loss = 12 × 15 = **Tk 180 lakh** (Tk 1.8 crore).
- With a warm standby, recovery takes 1 h → loss = **Tk 15 lakh**.
- Saving per incident = **Tk 165 lakh**. If the warm standby costs Tk 40 lakh a year and one such incident a year is expected, it pays for itself several times over.

### Practice

1. A server has MTBF 800 h and MTTR 2 h. Find its availability.
2. Two database servers, each 98% available, run as a cluster (parallel), behind one load balancer that is 99.9% available. Find the service availability.
3. A 2.4 TB database must be restored at 200 MB/s (1 TB = 1,000,000 MB). The RTO is 3 hours. Is it met?

<details><summary>Answers</summary>

1. A = 800 / 802 = **99.75%**.
2. Cluster = 1 − (0.02 × 0.02) = 0.9996; with the load balancer in series = 0.9996 × 0.999 = **99.86%**.
3. 2,400,000 / 200 = 12,000 s = **3 h 20 min** > 3 h → **RTO not met**. Use a faster link, restore in parallel, or keep a standby replica.

</details>

### Key points

- A = uptime / total time, or MTBF / (MTBF + MTTR).
- Series: multiply availabilities (gets worse). Parallel: 1 − multiply the unavailabilities (gets better).
- Always convert units (GB to MB, bytes to bits, hours to seconds) before dividing.

**Exam line:** "Availability equals MTBF divided by MTBF plus MTTR; components in series multiply their availabilities, while redundant components in parallel raise availability to one minus the product of their failure probabilities."

---

## 9. High availability, fault tolerance and clustering ★★

### What happens

**Scenario:** a bank's single database server fails and internet banking stops for 40 minutes while a spare is started. Management asks for "no single point of failure".

- **Single point of failure (SPOF):** any one part whose failure stops the whole service: one server, one power supply, one network switch, one ISP link, one DBA who alone knows the password.
- **High availability (HA):** the system **recovers quickly** from a failure, usually by automatic failover to a standby. There may be a **short interruption** (seconds to a few minutes). Target: 99.9–99.99%.
- **Fault tolerance (FT):** the system **keeps running with no interruption** even when a part fails, because a duplicate is running in lockstep (dual power supplies, RAID, mirrored CPUs in mainframes). Costs more.

**Clustering** joins several servers so they act as one:
- **Active-passive:** one node serves; the other waits and takes over on failure (HA with short failover).
- **Active-active:** all nodes serve and share the load; if one fails, the others carry it. Better use of hardware, but each node must have spare capacity to absorb the failed one's load.

Remove SPOFs at every layer: two power feeds + UPS + generator, dual network switches, two ISPs, load-balanced web servers, a database cluster, and a DR site.

### Key points

| | High availability | Fault tolerance |
|---|---|---|
| On failure | Short interruption, then failover | No interruption |
| How | Standby + automatic failover | Full duplicate running in parallel |
| Cost | Medium | High |
| Example | Active-passive database cluster | Dual power supply, RAID 1, mirrored servers |

**Exam line:** "High availability minimises downtime through redundancy and fast failover, while fault tolerance avoids any interruption by running duplicates; both start by removing single points of failure."

---

## 10. Model answer: "Bangladesh Bank's main data centre floods. Design the recovery." ★★★

Use this outline for any "design DR for a bank" question. Adjust names and numbers to the question.

**1. Classify systems and set targets (business impact analysis).**

| System | RTO | RPO | Strategy |
|---|---|---|---|
| RTGS, core banking, payment switch | ≤ 15 min | ~0 | Hot site / active-active, synchronous (near) + asynchronous (far) replication |
| Internet banking, email | ≤ 2 h | ≤ 15 min | Warm standby |
| HR, payroll, reporting | ≤ 24 h | ≤ 24 h | Backup and restore |

**2. Sites.** Primary data centre in one region; **DR site in a different flood and seismic zone**; optionally a near-site in the same city for synchronous replication.

**3. Data protection.** Replication for critical systems; 3-2-1 backups with an offline or immutable copy; encryption of backups and replication links.

**4. During the flood (response).**
- Detect and declare the disaster (DR committee, defined authority).
- Fail over critical systems to the DR site in priority order: network and security first, then database, then applications.
- Verify data integrity and reconcile the last transactions.
- Inform branches, customers, partner banks and regulators; switch branches to manual fallback where needed.

**5. Recovery and failback.** Repair or relocate the primary; resync data from DR; fail back in a planned window; review what happened (post-incident report).

**6. Prevention and readiness.** Raised floors and the server room above ground level, water sensors, site chosen away from flood plains; redundant power and links; **DR drills at least twice a year**; documented runbooks; BCP for staff and branches.

**Exam line:** "Classify systems by RTO and RPO, protect them with matching replication and backups to a geographically separate DR site, fail over in priority order with clear authority and communication, then fail back after resync, and test the plan regularly."

---

## Quick revision

| Topic | Remember |
|---|---|
| Backup / DR / BCP | Data / IT services / whole business; nested |
| Incremental | Since last backup; smallest; restore = full + all incrementals |
| Differential | Since last full; restore = full + last differential |
| 3-2-1 | 3 copies, 2 media, 1 off-site; + 1 offline/immutable, 0 errors |
| RAID | Availability, not backup |
| RPO | Max data loss, backward; set by backup/replication frequency |
| RTO | Max downtime, forward; set by DR readiness |
| DR strategies | Backup-restore (cold) → pilot light → warm standby → active-active (hot) |
| Sync vs async replication | RPO 0 + short distance vs small RPO + any distance |
| Failover / failback | Switch to DR / return after repair and resync |
| Availability | MTBF / (MTBF + MTTR); 99.9% ≈ 8.76 h/year down |
| Series / parallel | Multiply A / 1 − multiply (1 − A) |
| HA vs FT | Short interruption vs none |
