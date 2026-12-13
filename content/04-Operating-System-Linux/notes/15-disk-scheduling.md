# 15. Disk Scheduling

HDD te ekta **head** track theke track e jay. Lift er moto: kom noralei fast. Kon request age?

Head 50 e, queue 30, 85, 10, 60, track 0–99, upor dike jacche:

| Algorithm | Niyom | Path | Total |
|---|---|---|---|
| FCFS | Je age | 50→30→85→10→60 | 20+55+75+50 = **200** |
| SSTF | Kacher ta | 50→60→85→30→10 | **110** |
| SCAN | Lift: shesh matha porjonto, tarpor ulta | 50→60→85→**99**→30→10 | **138** |
| C-SCAN | Shesh matha, shurute lafiye abar upor e | 50→60→85→99→**0**→10→30 | **178** |
| LOOK | SCAN, kintu shesh **request** porjonto | 50→60→85→30→10 | **110** |
| C-LOOK | C-SCAN, kintu shesh request porjonto | 50→60→85→10→30 | **130** |

- SSTF e dur er request **starve** korte pare.
- C-SCAN shobai ke shoman wait dey.
- Kichu boi C-SCAN er 99→0 laf ta gone na. Answer e likhe dio: "return jump count kora hoyeche".
- **SSD te head nei**, tai eta lage na.

## Na dekhe bolo

- [ ] SCAN ar LOOK er difference?
- [ ] Kon ta te starvation hote pare?
- [ ] SSD te keno lage na?

## Practice

- [ ] Written: [written-01](../written-01.md) Q15

---

[← Page Replacement: FIFO, LRU, Optimal](14-page-replacement.md) · [Index](../README.md) · [File System →](16-file-system.md)
