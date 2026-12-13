# 06. CPU Scheduling 1: FCFS, SJF, SRTF

## Age bujho

Chef ekta, order onek. Ke age? Protita algorithm shudhu ei question er alada answer.

**3 ta sutro, er baire kichu lage na:**
- TAT = Completion − Arrival *(customer dhokar por theke khabar pawa porjonto)*
- WT = TAT − Burst *(tar moddhe koto khon shudhu boshe chilo)*
- Response = prothom CPU pawa − Arrival

Ekta-i example shob algorithm e:

| Process | Arrival | Burst |
|---|---|---|
| A | 0 | 5 |
| B | 1 | 2 |
| C | 2 | 1 |

### FCFS: je age she age

```
| A     | B   | C |
0       5     7   8
```
WT: A = 0, B = 7−1−2 = 4, C = 8−2−1 = 5 → avg **3**

C er kaj matro 1, tobu 5 boshe thaklo. Boro truck er pichone chhoto gari atke thakar moto, tai naam **convoy effect**.

### SJF: chhoto ta age, kintu majhpothe thamano jabe na

t = 0 te shudhu A ache, tai A-i cholbe. t = 5 e B(2) ar C(1) duita-i ache, chhoto C age.
```
| A     | C | B   |
0       5   6     8
```
WT: A 0, B 5, C 3 → avg **2.67**

> Common bhul: t = 0 te C ke age dewa. C tokhon **ashei nai**. Protibar dekho: *ekhon porjonto ke ke esheche?*

### SRTF: SJF, kintu thamano jay

Notun keu ashlei tulona: **kar baki kaj shobcheye kom?**
- t = 0: shudhu A → A
- t = 1: A baki 4, B 2 → B
- t = 2: B baki 1, C 1 → tie, B age esheche → B
- t = 3: A baki 4, C 1 → C
- t = 4: shudhu A
```
| A | B   | C | A       |
0   1     3   4         8
```
WT: A = 8−0−5 = 3, B = 0, C = 4−2−1 = 1 → avg **1.33**. Shobcheye kom.

## Revision sheet

**Formulas** (CT = completion, AT = arrival, BT = burst)

- Turnaround time **TAT = CT − AT**
- Waiting time **WT = TAT − BT**
- Response time = first time on CPU − AT
- Throughput = processes completed / time

**Worked example** — P1 (AT 0, BT 8), P2 (1, 4), P3 (2, 9), P4 (3, 5):

| Algorithm | Schedule | WT of P1..P4 | Avg WT |
|---|---|---|---|
| FCFS | P1 0–8, P2 8–12, P3 12–21, P4 21–26 | 0, 7, 10, 18 | 8.75 |
| SJF (non-preemptive) | P1 0–8, P2 8–12, P4 12–17, P3 17–26 | 0, 7, 15, 9 | 7.75 |
| SRTF | P1 0–1, P2 1–5, P4 5–10, P1 10–17, P3 17–26 | 9, 0, 15, 2 | 6.5 |

## Na dekhe bolo

- [ ] TAT ar WT er sutro?
- [ ] Convoy effect ki?
- [ ] Uporer A, B, C er SRTF Gantt chart na dekhe aako.

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 1–3, 5, 6, 8, 12
- [ ] Written: [written-01](../written-01.md) Q4 (FCFS, SJF, SRTF)

---

[← Thread](05-thread.md) · [Index](../README.md) · [CPU Scheduling 2: Round Robin, Priority →](07-scheduling-rr-priority.md)
