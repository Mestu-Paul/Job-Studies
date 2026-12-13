# 13. Virtual Memory, Page Fault, Thrashing

## Age bujho

Kitchen er table chhoto, kintu recipe er shob jinish eksathe lage na. Ja **ekhon** lage ta table e (RAM), baki store room e (disk). Tai RAM 8 GB holeo 20 GB er kaj cholte pare.

**Page fault:** haat barale, jinish table e nei.
1. Page table e bit = invalid → OS er kache trap
2. Address ta legal kina check. Na hole program bondho (segmentation fault)
3. Khali frame khojo, na thakle ekta **victim** shorao
4. Victim bodlano (**dirty**) hole age disk e likho
5. Dorkari page disk theke ano
6. Page table update
7. **Shei instruction abar** shuru theke

### Thrashing

Table eto chhoto je chef shara din store room e doure, ranna hoy na. CPU utilization pore jay. OS bhabe "CPU khali", aro process ane, obostha **aro kharap**.
Fix: process **komao**, RAM barao, working set follow koro.

## Revision sheet

### Virtual memory

| Term | Remember |
|---|---|
| Virtual memory | Run programs **larger than physical memory**; only needed pages in RAM |
| Demand paging | Load page only when referenced (lazy swapper) |
| Page fault | Referenced page **not in memory** (valid–invalid bit = invalid) → trap to OS → find free frame (or victim) → read page from disk → update table → restart instruction |
| Swap space / page file | Disk area holding paged-out pages (Linux swap partition/file, Windows pagefile.sys) |
| Dirty (modify) bit | Page changed → must be written back to disk when replaced; clean pages just dropped |
| Copy-on-write | After fork, parent and child share pages until one writes |
| Locality of reference | Programs reuse recent/nearby addresses — why caching and paging work |
| Working set | Pages used in the last Δ references; give each process its working set |
| EAT with faults | EAT = (1 − p) × memory time + p × fault service time |

## Na dekhe bolo

- [ ] Page fault er step gula bolo.
- [ ] Dirty bit keno lage?
- [ ] Thrashing hole process barabe na komabe?

## Practice

- [ ] MCQ: [set 3](../mcq-03.md) question 11, 13, 14, 18–20
- [ ] Written: [written-01](../written-01.md) Q13

---

[← Paging, Address Translation, TLB](12-paging-tlb.md) · [Index](../README.md) · [Page Replacement: FIFO, LRU, Optimal →](14-page-replacement.md)
