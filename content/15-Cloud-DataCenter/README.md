# Cloud, Virtualization and Data Centre: reading guide

The 2026 Bangladesh Bank AD (ICT) notice names "data centre, cloud computing and virtualization". The priorities below come from:
- the Bangladesh Bank past written papers (see the [written plan](../../Study-Plan/06-BB-Written-Plan.md), section 2a): none asked cloud directly, but they asked **applied, bank-setting** questions, with numbers, in every other area;
- the prelim MCQs in `BB-AD-ICT-2026/98-Question-Bank/`: RAID 6 (asked three times), incremental backup, Type-1 hypervisor, Docker volume, Kubernetes;
- the coverage of the cloud written question set in the coaching PDFs. About a quarter of it is **maths**: availability, MTBF/MTTR, RTO checks, VM capacity, consolidation, PUE. Much of the rest is **scenario** questions, for example "a bank's cloud goes down", "a startup picks a service model" or "a data centre sits in a flood zone".

Every section carries a priority mark:
- **★★★** very likely: read first, and learn to write it and to do the maths.
- **★★** likely: read once, and know the table.
- **★** only if time.

**Short on time? Read the ★★★ sections and do every worked example once.** The maths gives sure marks, and each type takes two minutes once you know the formula.

## Notes and reading order

| # | Note | Main ★★★ items | Time |
|---|---|---|---|
| 1 | [01-cloud-fundamentals.md](notes/01-cloud-fundamentals.md) | NIST characteristics, IaaS/PaaS/SaaS, shared responsibility (cloud outage scenario), deployment models, elasticity vs scalability, SLA and the "nines" | 60 min |
| 2 | [02-virtualization-containers.md](notes/02-virtualization-containers.md) | Hypervisor Type 1 vs 2, consolidation, **VM maths**, VM vs container | 45 min |
| 3 | [03-backup-dr-availability.md](notes/03-backup-dr-availability.md) | Full/incremental/differential, 3-2-1, RPO/RTO, DR strategies, **availability maths** (MTBF/MTTR, series/parallel) | 60 min |
| 4 | [04-data-centre.md](notes/04-data-centre.md) | Components, N/N+1/2N, Tiers I–IV, **PUE/DCiE maths**, DAS/NAS/SAN, flood/earthquake site scenario | 50 min |
| 5 | [written-01.md](written-01.md) | Bank-style scenario and maths questions with model answers: do them **after** the notes | 45 min |

This fits the 6 January slot (3 hours) if you read only the ★★★ sections on the first pass.

## Formula sheet (all maths in this topic)

| What | Formula | Watch out |
|---|---|---|
| Availability from downtime | (total time − downtime) / total time × 100 | A 30-day month has 720 hours |
| Availability from MTBF | MTBF / (MTBF + MTTR) | Same time units on both |
| Allowed downtime | (1 − availability) × period | 99.9% of a year is about 8.76 hours |
| Series (all must work) | A₁ × A₂ × … | The total is **lower** than the weakest part |
| Parallel (one is enough) | 1 − (1 − A₁)(1 − A₂)… | The total is **higher** than the best part |
| Is RTO met? | actual recovery time ≤ RTO | Convert both to minutes |
| Data lost (RPO check) | failure time − last good copy ≤ RPO | |
| Restore time | data size / speed | 1 GB = 1000 MB (or 1024: state which); bytes × 8 = bits |
| Max VMs on a host | min(CPU ÷ per-VM CPU, RAM ÷ per-VM RAM, disk ÷ per-VM disk) | The **smallest** result wins |
| Servers after consolidation | ⌈servers × current util ÷ target util⌉ | Always round **up** |
| Live-migration time | memory (GB × 8 = Gb) ÷ bandwidth (Gbps) | Bits vs bytes |
| PUE | total facility power ÷ IT power | UPS losses, cooling and lighting are **not** IT |
| DCiE | IT power ÷ total facility power × 100 = 1/PUE × 100 | |
| Energy cost | kW × hours × rate | One year = 8,760 hours |

## The ten most likely questions

1. IaaS vs PaaS vs SaaS, with who manages what; pick a model for a scenario. → 01
2. A bank's service on a public cloud goes down: who is responsible for what (shared responsibility, SLA). → 01
3. Public / private / hybrid / community cloud: which for a bank, and why. → 01
4. Availability maths: from downtime, from MTBF/MTTR, series/parallel; the downtime for 99.9% / 99.99%. → 03, 01
5. RPO and RTO with a timeline; is the target met? → 03
6. Backup types and which backups a restore needs; the 3-2-1 rule. → 03
7. DR strategies (backup-restore, pilot light, warm standby, active-active) or hot/warm/cold sites. → 03
8. Type 1 vs Type 2 hypervisor; VM vs container; consolidation maths. → 02
9. Tiers I–IV and N / N+1 / 2N redundancy. → 04
10. PUE/DCiE calculation and how to improve it; DAS/NAS/SAN for a given need. → 04

## Related

- RAID levels: [disk scheduling and RAID](../04-Operating-System-Linux/notes/15-disk-scheduling.md).
- Data security, backup and incident response in banks: [big data and data security](../17-Fintech/notes/03-big-data-data-security.md), sections 9–14.
- Security controls referred to in the cloud notes: [cyber security guide](../10-Cyber-Security/README.md).
- Older short notes and MCQs: `BB-AD-ICT-2026/09-Cloud-DataCenter/` and `content-source/01-Data-Centre-Virtualization/`.
