# 1. Data Centre: Components, Tiers, Power and Cooling

## What a data centre contains

### What happens

A **data centre** is a facility that houses servers, storage and network equipment, together with the power, cooling and security needed to keep them running all the time.

Suppose a customer checks an account balance in a mobile app. The request enters the data centre through a router, passes a firewall, and reaches a load balancer. The load balancer picks one of several application servers. That server asks the database server for the balance, and the database reads it from a storage system. The reply returns by the same route.

If any one device on this path exists only once, its failure stops the service. Such a device is a **single point of failure (SPOF)**. Much of data centre design is about finding each SPOF and adding a second path or a spare unit.

### Key points

- IT equipment: servers, storage, switches, routers, firewalls, load balancers, racks, cabling.
- Support equipment: utility feed, transfer switch, UPS, generator, PDU, cooling units, fire suppression, access control.
- Rack height is measured in **rack units**: 1U = 1.75 inches. A standard full rack is 42U.
- **Three-tier network:** access (connects servers), aggregation (joins access switches, applies policy), core (fast backbone).
- **Spine-leaf network:** every leaf switch connects to every spine switch, so any two servers on different leaves are the same number of hops apart. It suits heavy server-to-server (**east-west**) traffic. Client-to-server traffic is **north-south**.

## Redundancy: N, N+1, 2N

### What happens

Let **N** be the number of units needed to carry the full load. Say the servers need 400 kW and each UPS module supplies 100 kW. Then N is 4.

With exactly 4 modules, one failure leaves only 300 kW, so the load cannot be carried. With 5 modules (**N+1**), one can fail or be taken out for service and the other 4 still supply 400 kW. With 8 modules arranged as two separate systems of 4 (**2N**), a whole system can fail and the other still carries everything.

### Key points

- N = no spare. N+1 = one spare unit. 2N = a complete second system. 2(N+1) = two systems, each with its own spare.
- N+1 protects against a unit failing. 2N also protects against a whole distribution path failing.

## Tiers

### What happens

The Uptime Institute classifies data centres into four tiers. The easiest way to separate them is to ask two questions: can equipment be serviced without shutting down, and can the site survive an unexpected failure?

In **Tier I** there is one path for power and cooling and no spare components, so both maintenance and failure cause downtime. **Tier II** adds spare components, but there is still one path, so work on the path means a shutdown. **Tier III** has more than one distribution path, so any component can be taken out for planned work while the servers keep running. An unplanned fault can still cause an outage. **Tier IV** is built so that a single unplanned failure also does not affect the servers.

### Key points

| Tier | Name | Paths | Commonly quoted availability | Downtime per year |
|---|---|---|---|---|
| I | Basic capacity | One | 99.671% | 28.8 hours |
| II | Redundant components | One | 99.741% | about 22 hours |
| III | **Concurrently maintainable** | Multiple, one active | 99.982% | about 1.6 hours |
| IV | **Fault tolerant** | Multiple, all active | 99.995% | about 26 minutes |

- Tier III handles **planned** work without downtime. Tier IV also handles an **unplanned** failure.
- The percentages are the figures exams use. The tier itself is defined by the design, not by the percentage.
- Downtime per year = (1 − availability) × 8760 hours. For 99.9%: 0.001 × 8760 = 8.76 hours.

## Power

### What happens

When the utility supply fails, a generator needs some seconds to start and reach a stable voltage. Servers cannot wait that long. The **UPS** (uninterruptible power supply) feeds them from batteries during the gap. The **automatic transfer switch (ATS)** detects the failure and moves the load to the generator once it is stable. When utility power returns, the ATS moves the load back and the batteries recharge.

### Key points

- UPS covers minutes; the generator covers hours or days, as long as there is fuel.
- **Online (double conversion) UPS:** the load always runs through the inverter, so transfer time is zero. This is the usual data centre choice.
- **Line-interactive UPS:** corrects voltage and switches to battery in a few milliseconds.
- **Offline (standby) UPS:** the load runs on mains and switches to battery on failure. Cheapest, with the longest transfer time.
- **PDU** (power distribution unit) delivers power to the equipment in the rack. Servers with two power supplies should connect to two separate PDUs.

## Cooling, hot aisle and cold aisle

### What happens

A server pulls in cool air at the front and blows out hot air at the back. If every rack faces the same way, the hot exhaust of one row goes straight into the intake of the next row, and the last rows overheat.

To prevent this, racks are placed so that fronts face fronts and backs face backs. The aisle between two fronts receives cool air and is the **cold aisle**. The aisle between two backs collects exhaust and is the **hot aisle**. Adding doors and panels to stop the two air streams mixing is called **containment**.

### Key points

- Cold aisle = server fronts face each other. Hot aisle = server backs face each other.
- Result: less mixing, lower cooling cost, fewer hot spots.
- **CRAC** units cool with a refrigerant and compressor. **CRAH** units use chilled water.
- **PUE = total facility power ÷ IT equipment power.** The ideal value is 1.0, and lower is better.
- Example: the facility uses 900 kW and the IT equipment uses 600 kW. PUE = 900 ÷ 600 = 1.5, so every 1 kW of computing needs another 0.5 kW of overhead.
- Clean-agent gas (such as FM-200) is used for fire suppression near servers because water damages equipment.
