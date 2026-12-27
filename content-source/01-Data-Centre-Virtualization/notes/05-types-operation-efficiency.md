# 5. Data Centre Types, Site Selection, Operation and Efficiency

## Types of data centre

### What happens

The types differ in who owns the building, who owns the equipment and who operates it. A bank that builds its own site controls everything and pays for everything. If it rents space in another company's building and installs its own servers, that is **colocation**. If it rents the servers as well, that is a **managed** or **cloud** service.

### Key points

| Type | Building | Equipment | Suits |
|---|---|---|---|
| Enterprise | Own | Own | Strict control, large organisations |
| Colocation | Provider | Own | Control without constructing a site |
| Managed | Provider | Usually provider | Small IT team |
| Cloud | Provider | Provider | Changing demand |
| Edge | Small sites near users | Varies | Low latency |

- **Hyperscale** means very large sites run by major cloud companies.

## Choosing a site

### Key points

- **Hazards:** low risk of flood, earthquake and fire. In Bangladesh, flood level and cyclone exposure matter most.
- **Power:** reliable supply, ideally from two substations.
- **Connectivity:** more than one fibre provider, entering by separate routes.
- **Distance:** a disaster recovery site should be far enough to avoid the same disaster. If it is too far, synchronous replication becomes slow.
- Also: physical security, room to expand, skilled staff, legal rules on where data may be kept, and cost.

## Running a data centre

### What happens

Daily operation means noticing problems before users do. Sensors report temperature, humidity and power, and monitoring software watches servers and network links. **DCIM** (data centre infrastructure management) software combines the building's data with the IT data, so staff can see, for example, that a rack is close to its power limit before adding a server.

Many outages come from human error, so changes follow a written process: request, approval, a tested plan and a way to undo the change.

### Key points

- Monitoring, preventive maintenance, change management, asset records, capacity planning, patching, restore tests, incident response.
- Physical security in layers: fence, guard, access card, biometric check, **mantrap** (two doors, only one open at a time), CCTV, locked racks.
- Common challenges: power cost, heat from dense racks, security threats, capacity growth, skilled staff, downtime.

## Energy efficiency

### What happens

A site has 1000 kW of IT load and uses 1800 kW in total, so its PUE is 1.8. Aisle containment and a higher supply temperature cut the total to 1500 kW, and PUE falls to 1.5. The site saves 300 kW continuously, which is 300 × 8760 = 2,628,000 kWh a year.

PUE has a limit. Suppose virtualization removes idle servers and the IT load falls to 600 kW while overhead falls only to 400 kW. PUE becomes 1000 ÷ 600 = 1.67, which looks worse, although the site uses far less energy. PUE should be read together with total consumption.

### Key points

- Consolidate with virtualization and switch off unused servers.
- Use hot or cold aisle containment, and blanking panels in empty rack spaces.
- Raise the supply temperature within the recommended range (ASHRAE: 18 to 27 °C).
- Use **free cooling** with outside air or water when the climate allows, and liquid cooling for dense racks.
- Use efficient UPS units and power supplies, variable-speed fans and renewable energy.
- Measure continuously. **DCiE** = IT power ÷ total power × 100%, the inverse of PUE.

## Kinds of virtualization

### Key points

| Kind | What it does | Example |
|---|---|---|
| Server | Several VMs on one machine | ESXi, KVM |
| Storage | Many disks appear as one pool | SAN virtualization |
| Network | Logical networks over physical ones | VLAN, VXLAN, SDN |
| Desktop (VDI) | User desktops run in the data centre | Citrix, Horizon |
| Application | Runs without normal installation | App-V |

- **Full virtualization:** the guest OS is unmodified. **Paravirtualization:** the guest is modified to call the hypervisor directly. **Hardware-assisted:** the CPU helps (Intel VT-x, AMD-V).
- **Software-defined data centre (SDDC):** compute, storage and network are all virtualized and controlled by software.
