# Data Centre

Priority marks: **★★★** asked before or very likely, **★★** likely, **★** only if time.

Bangladesh Bank runs its own data centre (DC) for core banking, RTGS, BACH and the regulatory systems, with a disaster recovery (DR) site far away. Most data centre questions are short scenarios: "which tier?", "how much redundancy?", "calculate PUE", "which storage?", "the site floods, what do you do?".

---

## 1. What a data centre is, and its components ★★★

### What happens

**Scenario:** a bank moves its servers out of a back room on the 3rd floor into a proper data centre. What does it need besides the servers?

A **data centre** is a building, or a secured room, built to keep IT equipment running **24 hours a day**: it gives the equipment clean power, cooling, network links and physical protection, and it is watched all the time.

```
        Utility grid (feed A)       Utility grid (feed B)
               │                          │
           [ ATS ] ◄── [ Generator ]   [ ATS ] ◄── [ Generator ]
               │                          │
            [ UPS A ]                  [ UPS B ]
               │                          │
            [ PDU A ]                  [ PDU B ]
               └──────────┐   ┌───────────┘
                          ▼   ▼
   ┌──────────────── White space (server hall) ─────────────────┐
   │  Cold aisle │ Rack │ Rack │ Hot aisle │ Rack │ Rack │ Cold  │
   │  Servers, storage (SAN), switches, routers, firewalls       │
   │  Raised floor / overhead trays for cables and cold air      │
   └─────────────────────────────────────────────────────────────┘
        ▲ cold air                       │ hot air
   [ CRAC / CRAH units ] ◄── chilled water ── [ Chillers / cooling towers ]

   Around it: fence, guards, mantrap, biometric doors, CCTV,
   fire detection (VESDA) + clean-agent gas suppression,
   NOC (network operations centre) watching everything 24x7
```

| Group | Components | Job |
|---|---|---|
| **IT equipment** | Servers, storage (SAN/NAS), switches, routers, firewalls, load balancers | Run the bank's applications and hold its data |
| **Power** | Utility feed, **ATS** (automatic transfer switch), **generator**, **UPS**, **PDU** (power distribution unit) | Give clean, uninterrupted power |
| **Cooling** | **CRAC/CRAH** units, chillers, cooling towers, containment | Remove the heat the IT equipment makes |
| **Racks and cabling** | 42U racks, structured cabling, raised floor or overhead trays | Hold and connect the equipment neatly |
| **Fire protection** | Smoke detection (VESDA), clean-agent gas suppression | Detect and stop fire without damaging equipment |
| **Physical security** | Fence, guards, mantrap, biometrics, CCTV, locked cages | Keep unauthorised people out |
| **Monitoring** | NOC, DCIM software, temperature/humidity/leak sensors | Spot problems before they become outages |

### Key points

- Four things every data centre gives: **power, cooling, connectivity, security**.
- The "white space" is the server hall; the "grey space" holds power and cooling plant.
- **Exam line:** "A data centre is a secured facility that houses IT equipment and provides it with redundant power, cooling, network connectivity, physical security and continuous monitoring."

---

## 2. Redundancy: N, N+1, 2N, 2N+1 ★★★

### What happens

**Scenario:** the server hall draws **320 kW**. The bank buys UPS units of **100 kW** each. How many should it buy?

- **N** = the number of units needed just to carry the load. 320 ÷ 100 = 3.2, so **N = 4** (always round up).
- The question is how many **spare** units to add.

| Level | Units bought | What it survives | Cost |
|---|---|---|---|
| **N** | 4 | Nothing: one UPS fails → part of the load goes down | Lowest |
| **N+1** | 5 | **One** unit failing or under maintenance | +25% here |
| **2N** | 8 (two separate sets of 4) | A whole **path** failing: set A can die, set B carries everything | Double |
| **2N+1** | 9 (two sets of 4, plus one spare) | A whole path failing **and** one more unit failing | Highest |

```
N+1:   [U][U][U][U][spare]  ── one shared path ──► load

2N:    Path A: [U][U][U][U] ──┐
                               ├──► load (dual-corded servers)
       Path B: [U][U][U][U] ──┘
```

The key difference: **N+1 protects against a component failing; 2N protects against a whole path failing** (a cable, a switchboard or a breaker in path A). With N+1 there is still one shared path, so a fault in it stops everything.

### Key points

- N = what the load needs. N+1 = one spare. 2N = a complete mirror. 2N+1 = mirror plus a spare.
- Apply it to UPS, generators, cooling units and network links, not only UPS.
- **Exam line:** "N+1 adds one spare component so a single failure is tolerated, while 2N duplicates the entire system on an independent path so even a whole path can fail without an outage."

---

## 3. Uptime Institute tiers I–IV ★★★

### What happens

**Scenario:** Bangladesh Bank is building a new primary data centre for RTGS and core banking. A vendor offers Tier II and Tier III designs. Which one?

The **Uptime Institute** classifies data centres into four tiers by how much redundancy they have and whether maintenance or a failure stops them. Downtime per year below = (100% − availability) × 8,760 hours.

| Tier | Redundancy | Concurrently maintainable? | Fault tolerant? | Availability | Downtime per year |
|---|---|---|---|---|---|
| **I, basic** | N, single path | No: maintenance means shutdown | No | 99.671% | ≈ 28.8 hours |
| **II, redundant components** | N+1, single path | No (path still single) | No | 99.741% | ≈ 22.7 hours |
| **III, concurrently maintainable** | N+1, multiple paths (one active) | **Yes** | No | 99.982% | ≈ 1.6 hours (≈ 95 min) |
| **IV, fault tolerant** | 2N or 2N+1, multiple **active** paths | Yes | **Yes** | 99.995% | ≈ 26 minutes |

- **Concurrently maintainable:** any single component or path can be taken out for maintenance **without stopping** the IT load.
- **Fault tolerant:** any single **unplanned failure** (a UPS bursts, a breaker trips) is absorbed automatically with no outage.

**Answer to the scenario:** at least **Tier III**, ideally **Tier IV** for the primary site.
- RTGS and interbank settlement run all day. Tier II would need a shutdown for every maintenance job, which is unacceptable for a national payment system.
- Tier III lets engineers maintain anything without downtime. Tier IV also survives unplanned failures automatically, at a much higher cost.
- A common, defensible choice: **Tier III or IV primary site plus a geographically separate DR site**, because no tier protects against a flood or an earthquake hitting the whole building.

### Key points

- Tier number up → redundancy up → downtime down → cost up.
- Tier III's keyword: **concurrently maintainable**. Tier IV's keyword: **fault tolerant**.
- A tier is about one site; disasters need a second site (see section 10).
- **Exam line:** "A central bank's primary data centre should be at least Tier III, which allows maintenance without downtime, and preferably Tier IV, which tolerates any single failure, backed by a separate DR site."

---

## 4. Power ★★

### What happens

**Scenario:** at 2 pm the grid power fails. What happens, second by second?

```
Grid fails ─► UPS batteries carry the load instantly (0 ms break for online UPS)
          ─► Generator starts (about 10–15 s) and reaches stable speed
          ─► ATS switches the supply from grid to generator
          ─► UPS recharges; generator runs on stored diesel (often 24–72 h)
Grid returns ─► ATS switches back to grid; generator cools down and stops
```

- **Utility feed:** the grid supply. Good sites take **two feeds from different substations**.
- **ATS (automatic transfer switch):** senses the grid failure and switches to the generator without a person.
- **Generator:** diesel generator for long outages. The UPS only has to last until it is ready.
- **UPS (uninterruptible power supply):** batteries that fill the gap and clean the power.
- **PDU (power distribution unit):** the power strip inside the rack that feeds each server, often with per-outlet metering.

**UPS types:**

| Type | How it works | Switch-over gap | Use |
|---|---|---|---|
| Offline / standby | Load runs on mains; switches to battery when mains fails | A few milliseconds | Office PC |
| Line-interactive | Like offline, plus voltage correction | Short | Small server room |
| **Online double-conversion** | AC → DC → AC all the time; battery is always in the circuit | **Zero** | **Data centres** |

**A/B feeds:** each server has **two power supplies**. One is plugged into PDU A (UPS A), the other into PDU B (UPS B). If one side fails, the server keeps running on the other. This is what makes 2N useful.

### Key points

- Order: grid → ATS → (generator as backup) → UPS → PDU → server.
- The UPS bridges seconds; the generator covers hours.
- **Exam line:** "Data centres use online double-conversion UPS to bridge the gap until diesel generators start via an automatic transfer switch, and feed dual-corded servers from separate A and B power paths."

---

## 5. Cooling ★★

### What happens

**Scenario:** the server hall's temperature keeps rising even though the air conditioners run at full power. An engineer sees that hot air from the back of one rack row is being sucked into the front of the next row.

Almost **all** electrical power used by IT equipment turns into heat. If the heat is not removed, servers slow down (thermal throttling) and then shut themselves off.

**Hot aisle / cold aisle:** racks are placed in rows so that **fronts face fronts** and **backs face backs**.

```
  Cold aisle    Rack row →   Hot aisle   ← Rack row    Cold aisle
   (intake)    [front  back]  (exhaust)  [back  front]   (intake)
     ❄ ──►       ──► ──►       🔥 🔥       ◄── ◄──       ◄── ❄
                               │
                       hot air back to CRAC/CRAH
```

- Cold air comes up through the raised floor into the **cold aisle**; servers take it in at the front and blow hot air out the back into the **hot aisle**.
- **Containment:** close the cold aisle (or the hot aisle) with doors and a roof so hot and cold air never mix. This fixes the scenario above and saves a lot of energy.

**Cooling equipment:**
- **CRAC (computer room air conditioner):** has its own refrigerant compressor, like a big AC.
- **CRAH (computer room air handler):** no compressor; blows air over coils filled with **chilled water** from central chillers. Used in large sites.
- **Free cooling:** use cool outside air or water when the weather allows, instead of running compressors.
- **In-row and liquid cooling:** cooling units placed between racks, or water/coolant piped directly to hot chips. Needed for high-density racks such as AI servers.

**Temperature:** ASHRAE recommends server inlet air of roughly **18–27 °C**, with humidity controlled to avoid both static (too dry) and condensation (too wet).

### Key points

- Hot/cold aisle + containment = stop hot and cold air mixing.
- CRAC has a compressor; CRAH uses chilled water.
- **Exam line:** "Data centres arrange racks in hot and cold aisles with containment so servers draw cool air and exhaust heat without mixing, using CRAC or CRAH units and free cooling where the climate allows."

---

## 6. PUE and DCiE ★★★

### What happens

**Scenario:** the bank's data centre electricity bill is huge. Management asks: "how much of this power actually runs servers, and how much is wasted on cooling and other overhead?"

- **PUE (Power Usage Effectiveness)** = **Total facility power ÷ IT equipment power**
- **DCiE (Data Centre infrastructure Efficiency)** = **IT equipment power ÷ Total facility power × 100%** = 1 ÷ PUE × 100%

| PUE | DCiE | Meaning |
|---|---|---|
| 1.0 | 100% | Ideal: every watt goes to IT (impossible in practice) |
| 1.2 | 83% | Excellent (large modern cloud sites) |
| 1.5 | 67% | Good |
| 2.0 | 50% | Average older site: as much power on overhead as on IT |
| 2.5+ | 40% or less | Inefficient |

**Lower PUE is better. Higher DCiE is better.**

**What counts as IT and what counts as facility (the common trap):**
- **IT equipment:** servers, storage, network switches/routers/firewalls.
- **Facility overhead:** cooling, lighting, **UPS losses**, PDU/transformer losses, security systems, offices in the building.

UPS losses and lighting are **not** IT, even though they are "in the data centre".

#### Worked example (a): PUE from a load breakdown

A bank's DC draws: servers 450 kW, storage 120 kW, network 80 kW, cooling 260 kW, UPS losses 45 kW, lighting 15 kW, security and office 10 kW.

- IT power = 450 + 120 + 80 = **650 kW**
- Facility overhead = 260 + 45 + 15 + 10 = 330 kW
- Total = 650 + 330 = **980 kW**
- **PUE** = 980 ÷ 650 = **1.51**
- **DCiE** = 650 ÷ 980 × 100 = **66.3%**

#### Worked example (b): savings after an upgrade

IT load is 500 kW. Containment and free cooling bring PUE down from **1.8** to **1.3**. Electricity costs **BDT 11 per kWh**; the DC runs all year (8,760 hours).

- Old total = 500 × 1.8 = 900 kW
- New total = 500 × 1.3 = 650 kW
- Power saved = 900 − 650 = **250 kW**
- Percentage saved = 250 ÷ 900 × 100 = **27.8%**
- Annual energy saved = 250 × 8,760 = **2,190,000 kWh**
- Annual cost saved = 2,190,000 × 11 = **BDT 24,090,000** (about BDT 2.41 crore)

Note: the IT load did not change; only the overhead fell.

#### Worked example (c): find the IT load

A DC draws 1,400 kW in total and its PUE is 1.75.
- IT load = Total ÷ PUE = 1,400 ÷ 1.75 = **800 kW**
- Overhead = 1,400 − 800 = **600 kW**

#### Practice

1. A server room's IT equipment uses 300 kW and the whole facility uses 480 kW. Find PUE and DCiE.

<details><summary>Answer</summary>

PUE = 480 ÷ 300 = **1.6**; DCiE = 300 ÷ 480 × 100 = **62.5%**.

</details>

2. IT load 1,000 kW; PUE improves from 1.9 to 1.5; electricity BDT 10 per kWh, running all year. Find power saved, percentage saved, annual kWh and annual cost saved.

<details><summary>Answer</summary>

Old total 1,900 kW, new total 1,500 kW → saved **400 kW**; 400 ÷ 1,900 = **21.1%**; 400 × 8,760 = **3,504,000 kWh**; × 10 = **BDT 35,040,000**.

</details>

### Key points

- PUE = Total ÷ IT (≥ 1, lower is better). DCiE = IT ÷ Total × 100 (≤ 100%, higher is better).
- Only servers, storage and network are IT. Cooling, lighting, UPS losses are overhead.
- Annual energy = kW × 24 × 365 = kW × 8,760.
- **Exam line:** "PUE is total facility power divided by IT equipment power; a PUE close to 1 means little energy is spent on cooling and other overhead."

---

## 7. Storage: DAS, NAS, SAN and object storage ★★★

### What happens

**Scenario:** the bank's core-banking database is 20 TB, runs thousands of transactions per second, and must be shared by a cluster of database servers so one can take over if another fails. Which storage?

```
DAS:   [Server]──SATA/SAS──[Disks]          one server owns its disks

NAS:   [Server]─┐
       [Server]─┼── Ethernet LAN ──[NAS box]   shared FILES (NFS / SMB)
       [PC]    ─┘

SAN:   [DB server 1]─┐
       [DB server 2]─┼── dedicated FC / iSCSI network ──[Storage array]
       [DB server 3]─┘      shared BLOCKS, looks like a local disk
```

| Point | DAS | NAS | SAN | Object storage |
|---|---|---|---|---|
| Connection | Directly attached cable | Normal LAN (Ethernet) | **Dedicated storage network** | Internet / HTTP API |
| Access level | Block | **File** | **Block** | **Object** (file + metadata + ID) |
| Protocol | SATA, SAS, NVMe | **NFS, SMB/CIFS** | **Fibre Channel (FC), iSCSI**, FCoE | HTTP REST (S3 API) |
| Sharing | One server only | Many users share files | Many servers share volumes | Any application, anywhere |
| Speed | Fast, but not shared | Medium (shares the LAN) | **Very fast, low latency** | Slower, very scalable |
| Cost | Lowest | Medium | Highest | Low per TB |
| Bank use | A branch server's local disk | Shared department folders, scanned documents | **Core banking DB, VMs, clusters** | Backups, archives, statements, images |

**Answer to the scenario:** a **SAN**. It gives block-level access (databases want raw blocks, not files), very low latency on its own network (Fibre Channel does not compete with user traffic), and shared volumes so a clustered database can fail over. It usually sits on RAID-protected arrays with redundant controllers and dual fabrics.

### Key points

- Block → DAS and SAN. File → NAS. Object → cloud storage (S3 style).
- NAS = storage **on** the network (file server). SAN = a network **of** storage (block devices).
- **Exam line:** "For a high-performance core-banking database, a SAN is preferred because it provides shared block-level storage over a dedicated, low-latency Fibre Channel or iSCSI network."

---

## 8. Network architecture: three-tier vs spine-leaf ★★

### What happens

**Scenario:** in the bank's old DC, the web server talking to the application server talking to the database (all inside the DC) is slow, and the links at the top are overloaded.

**Traditional three-tier:**

```
              [Core]      [Core]
               /   \      /   \
        [Aggregation] [Aggregation]
          /    \          /    \
     [Access] [Access] [Access] [Access]
        |        |        |        |
     servers  servers  servers  servers
```

Built for **north-south** traffic (users outside ↔ servers). Server-to-server traffic may climb to the core and back down, with different hop counts, and spanning tree blocks some links.

**Spine-leaf:**

```
     [Spine 1]   [Spine 2]   [Spine 3]
       │ ╲ ╱ │ ╲ ╱ │ ╲ ╱ │
       │ ╱ ╲ │ ╱ ╲ │ ╱ ╲ │
     [Leaf 1]  [Leaf 2]  [Leaf 3]  [Leaf 4]
        |         |         |         |
     servers   servers   servers   servers
```

**Every leaf connects to every spine.** Any server reaches any other in exactly **leaf → spine → leaf** (the same number of hops), and all links are active (ECMP load sharing). It suits **east-west** traffic (server ↔ server), which dominates in virtualised and cloud DCs. To grow, add a leaf (more servers) or a spine (more bandwidth).

| Point | Three-tier | Spine-leaf |
|---|---|---|
| Traffic it suits | North-south | **East-west** |
| Hops between servers | Varies | **Always equal** |
| Link use | Some blocked by spanning tree | All active (ECMP) |
| Scaling | Harder | Add leaves or spines |

### Key points

- Spine-leaf = two layers, full mesh between them, predictable latency.
- **Exam line:** "Modern data centres use spine-leaf, where every leaf switch connects to every spine, giving equal-hop, low-latency paths for heavy east-west traffic between servers."

---

## 9. Physical and logical security ★★

### What happens

**Scenario:** a contractor who came to fix the air conditioner walked into the server hall behind an employee and plugged a laptop into a switch.

Security is built in **layers** (defence in depth), so getting past one layer is not enough.

```
Perimeter ─► Building ─► Lobby/mantrap ─► Server hall ─► Cage ─► Rack
 fence,       guards,     one person per   biometric +    locked    rack lock,
 bollards,    ID check,   entry (stops     card, CCTV     cage for  port locks
 CCTV         visitor log tailgating)      everywhere     the bank
```

**Physical controls:** fence and barriers, guards, visitor log and escort, **mantrap** (two doors, only one opens at a time, stops tailgating, the problem in the scenario), card + **biometric** access, CCTV with recordings kept, locked cages and racks, disabled unused switch ports.

**Logical controls:** firewalls and segmentation (DMZ, separate management network), IAM with least privilege and MFA for admins, privileged access management and session recording, logging and SIEM monitoring, encryption of data at rest.

**Fire suppression:** detection first (very early smoke detection, **VESDA**, samples the air continuously). Suppression uses **clean-agent gas** (FM-200, Novec 1230) or inert gas, which puts out fire **without water**, leaves no residue and does not damage electronics. Water sprinklers (pre-action type) are only a last backup.

### Key points

- Physical: layers from fence to rack; mantrap stops tailgating.
- Logical: firewall, segmentation, IAM/MFA, monitoring.
- **Exam line:** "Data centre security combines layered physical controls such as mantraps, biometrics and CCTV with logical controls such as firewalls, segmentation, strong access management and monitoring."

---

## 10. Site selection and natural hazards ★★★

### What happens

**Scenario:** a bank's data centre is in an area of Dhaka that floods in heavy monsoon rain, and Dhaka lies in a zone with real earthquake risk. How can the DC be protected?

**Reduce the risk at the current site:**
- **Flood:** put the server hall on an **upper floor**, never the basement; raise the floor and plinth; move generators, fuel tanks and electrical panels above the flood level; water-leak sensors; drainage and pumps; sealed cable entries.
- **Earthquake:** a building designed to the national building code for seismic loads; **seismic-rated racks** bolted to the floor and braced; base isolation for critical equipment; secured overhead cable trays.
- **Power and access:** stock enough diesel for several days, with contracts for refuelling; more than one road and more than one fibre route into the site.

**Accept that one site can still be lost, so add a DR site:**
- Place it **far enough away** and in a **different flood and seismic zone** (for example, a different division of the country), so the same disaster cannot hit both.
- Replicate data to it continuously (synchronous for very low RPO if close enough, asynchronous if far).
- Test failover regularly, at least once or twice a year, as part of the BCP.

**Good site factors in general:** low flood and seismic risk, stable power from two substations, multiple telecom carriers, away from airports, chemical plants and rivers that burst their banks, good road access, skilled staff nearby.

### Key points

- Protect the site (upper floor, raised plinth, seismic racks), **and** have a DR site in a different hazard zone.
- No tier rating protects against a regional disaster.
- **Exam line:** "A data centre in a flood and earthquake-prone area should be raised and seismically hardened, with critical plant above flood level, and backed by a replicated DR site in a different hazard zone that is regularly tested."

---

## 11. Types of data centre ★

| Type | Who owns and runs it | Example use |
|---|---|---|
| Enterprise | The organisation itself, on its own premises | Bangladesh Bank's own DC |
| Colocation | A provider rents space, power and cooling; the customer brings its own servers | A bank rents racks in a commercial DC for its DR site |
| Cloud / hyperscale | A cloud provider; huge sites with hundreds of thousands of servers | AWS, Azure, Google regions |
| Edge | Small DCs close to users or devices | Low-latency processing near a city or factory |
| Modular / containerised | Prefabricated units shipped and installed quickly | Fast expansion or temporary capacity |

---

## 12. Green data centre practices ★

- Measure and lower **PUE**: containment, free cooling, higher (but safe) inlet temperatures.
- **Server virtualisation and consolidation**: fewer, busier servers.
- Efficient equipment: high-efficiency UPS, variable-speed fans, modern servers.
- Renewable power (solar on site, green power contracts) and heat reuse.
- Retire idle "zombie" servers; recycle e-waste properly.

---

## Quick revision

| Topic | Remember |
|---|---|
| Components | Power, cooling, connectivity, security, monitoring |
| N / N+1 / 2N / 2N+1 | Needed / one spare / full mirror path / mirror + spare |
| Tier I–IV | 99.671% (≈ 28.8 h) / 99.741% (≈ 22.7 h) / 99.982% (≈ 1.6 h) / 99.995% (≈ 26 min) |
| Tier III vs IV | Concurrently maintainable vs fault tolerant |
| Power chain | Grid → ATS ← generator → online UPS → PDU A/B → dual-PSU server |
| Cooling | Hot/cold aisle + containment; CRAC (compressor) vs CRAH (chilled water); 18–27 °C |
| PUE | Total ÷ IT; lower is better; UPS losses and lighting are overhead |
| DCiE | IT ÷ Total × 100; higher is better |
| Annual energy | kW × 8,760 |
| DAS / NAS / SAN / object | Direct block / file over LAN (NFS, SMB) / block over FC or iSCSI / HTTP objects |
| Core banking DB | SAN |
| Spine-leaf | Every leaf to every spine; equal hops; east-west |
| Fire | VESDA detection + clean-agent gas, not water |
| Flood/earthquake | Upper floor, raised plant, seismic racks + DR site in another hazard zone |
