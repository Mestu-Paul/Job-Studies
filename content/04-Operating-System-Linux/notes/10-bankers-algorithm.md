# 10. Banker's Algorithm

## Age bujho

### Banker's algorithm, golpo diye

Bank er cash limited. Protita customer age bolche **max koto** loan lagbe. Bank dekhe: ekhon joto cash ache ta diye **ontoto ekjon** er baki puro dewa jay? Gele she kaj shesh kore **shob ferot** dibe, cash barbe, tarpor porer jon.

Chhoto example, Available = (1, 1):

| | Allocation | Max | Need = Max − Alloc |
|---|---|---|---|
| P0 | 1 0 | 3 2 | 2 2 |
| P1 | 1 1 | 2 1 | 1 0 |
| P2 | 2 1 | 4 3 | 2 2 |

1. P0 er need (2,2) > (1,1), na. P1 er (1,0) ≤ (1,1), **hobe**. Shesh e P1 tar **Allocation** ferot dey: (1,1) + (1,1) = **(2,2)**
2. P0 (2,2) ≤ (2,2), hobe → (2,2) + (1,0) = **(3,2)**
3. P2 (2,2) ≤ (3,2), hobe → (3,2) + (2,1) = **(5,3)**

Safe sequence: **P1, P0, P2**. Safe.

> Common bhul: ferot e **Need** jog kora. Jog hobe **Allocation**.
> Check: sheshe Available = total resource hote hobe. Na hole kothao bhul.

**Request ashle 3 step:** Request ≤ Need? → Request ≤ Available? → dhore nao dile, tarpor abar safe kina dekho.

**Unsafe mane deadlock na.** Mane bank ar guarantee dite parche na.

## Revision sheet

**Banker's**: Need = Max − Allocation. Safe if some order exists where each process's Need ≤ Available (then Available += its Allocation).
**Safe state → no deadlock. Unsafe → deadlock *possible*, not certain.**

## Na dekhe bolo

- [ ] Need er sutro?
- [ ] Process shesh hole Available e ki jog hoy?
- [ ] Unsafe mane ki deadlock?

## Practice

- [ ] MCQ: [set 2](../mcq-02.md) question 24, 27, 29
- [ ] Written: [written-01](../written-01.md) Q8

---

[← Deadlock](09-deadlock.md) · [Index](../README.md) · [Memory Allocation ar Fragmentation →](11-memory-fragmentation.md)
