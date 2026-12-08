# Subnetting — step by step

## Basic: "192.168.1.0/24" mane ki?

**1. IP address = device er number.** Network e each PC, printer, phone er ekta number lage, mobile number er moto. Example: `192.168.1.5`.
4 ta number, dot diye separate, each ta **0 theke 255**.

**2. Office ke ekta address na, ekta range dite hoy.** 200 PC thakle 200 ta address lage.

**3. Range ta short e likhar notation = `/number`.**
`192.168.1.0/24` mane:

```
192 . 168 . 1 . ___
 \_____________/    \__ eta 0 theke 255 porjonto jekono value
   fixed (change hobe na)
```

→ 192.168.1.**0**, 192.168.1.**1**, … 192.168.1.**255** = **256 ta address**.

Mobile number er moto: "0171-234-5**__**" er shob number amar office er, ei kotha bolle last 2 digit change kore 100 ta number pao.

**4. /24 keno "first 3 ta number fixed"?** Each number = 8 bit. /24 = 24 bit fixed = 8 + 8 + 8 = first 3 ta number.

| Notation | Fixed | Range | Total address |
|---|---|---|---|
| 10.0.0.0/**8** | 10 | 10.\_\_\_.\_\_\_.\_\_\_ | 16,777,216 |
| 172.16.0.0/**16** | 172.16 | 172.16.\_\_\_.\_\_\_ | 65,536 |
| 192.168.1.0/**24** | 192.168.1 | 192.168.1.\_\_\_ | 256 |

**/ er por number boro → beshi bit fixed → range small.**

**5. "Bank 192.168.1.0/24 pelo" mane:** bank er network admin decide korlo, office er shob device er address hobe 192.168.1.\_\_\_ range theke.

**6. Subnetting** = ei 256 ta address ke divide kora: 0–63 Accounts, 64–127 IT, 128–191 ATM, 192–255 Guest. Each part 64 ta address = /26 (/24 er cheye 2 bit beshi fixed, tai range 4 bhager 1 bhag).

---

## Concept: subnetting asole ki?

**IP address = postal address er moto.** Ekta part bole kon **area** (network part), baki part bole kon **house** (host part).
`/prefix` bole koto bit porjonto network part. Baki bit gulo host part.

**Subnetting = ekta big network ke divide kore koyekta small network banano.**
Ekta big hall room e wall tule koyekta small room banano. Ek room theke arek room e jete **door (router)** lage.

**Keno divide korbo?** Dhoro bank 192.168.1.0/24 pelo (256 ta address, shob ek network e):
- Ekta PC broadcast korle **shob 254 ta PC** receive kore. Network e unnecessary traffic beshi.
- Accounts ar IT er PC ek network e, majhe kono wall (security boundary) nei.
- Router-router link e lage only 2 ta address. Full /24 dile 252 ta address waste.

**Kivabe divide korbo?** Prefix ta increase koro. /24 → /26 mane host part theke **2 bit** network part e borrow kora holo, tai 2^2 = **4 ta subnet**:

```
0 ─────── 63 | 64 ────── 127 | 128 ───── 191 | 192 ───── 255
  Room A      |   Room B      |   Room C      |   Room D
  (64 ta)     |   (64 ta)     |   (64 ta)     |   (64 ta)
```

Each room e:
- **First address = network address** → room er naam/ID (example: "Room B = .64")
- **Last address = broadcast** → puro room e ekshathe message pathanor address
- **Majher address gulo = PC der address** (64 − 2 = 62 ta)

**Subnet mask er kaj:** PC ke bole dey "tomar address er kototuku network part (room number)".
PC destination check kore:
- Same room e → directly pathay.
- Different room e → **default gateway (router)** e pathay.

**Tahole exam er question gulo asole 3 type:**

| Question | Asole ki jante chay |
|---|---|
| Usable host koyta? | Ekta room e koyta PC dhore? |
| Network / broadcast ki? | Ei IP **kon room e** pore, room er first ar last address ki? |
| Koyta subnet / kon prefix? | Koy part e divide korbo, ba koto boro room lagbe? |

**Block size** = ekta room er size (upore 64). Baki shob calculation niche er step gulo diye.

---

Puro jinish ta **3 ta concept** er upor based:

1. Bit value: **128 64 32 16 8 4 2 1**
2. Power of 2: 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096 …
3. **Block size** (magic number) = 256 − mask value

Egula parle shob question 30 second e solve hobe. Kichu memorize korte hobe na.

---

## Step 0 — /prefix mane ki?

IPv4 address = **32 bit** (4 octet × 8 bit).

`192.168.1.70/26` mane: first **26 bit = network part**, baki **32 − 26 = 6 bit = host part**.

```
192      .168      .1        .70
11000000.10101000.00000001.01000110
|<------------- 26 network bits ------------>|<-6 host->|
```

- Network bit fixed thake (oi subnet er shob PC te same).
- Host bit change kore kore different PC er address hoy.

**Host bit h = 32 − prefix.** Ei ekta number thekei baki shob calculate hoy.

---

## Step 1 — Prefix theke mask

Mask = first `prefix` ta bit 1, baki 0.

Ek octet e left theke koyta 1 ache, tar value:

| Koyta 1 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Value | 128 | 192 | 224 | 240 | 248 | 252 | 254 | 255 |

(128, +64 = 192, +32 = 224, +16 = 240, +8 = 248, +4 = 252, +2 = 254, +1 = 255 — bit value add korlei hoy.)

**Rule:** prefix ke 8 er group e bhag koro.

- /26 → 26 = 8 + 8 + 8 + **2** → 255.255.255.**192**
- /21 → 21 = 8 + 8 + **5** → 255.255.**248**.0
- /19 → 8 + 8 + **3** → 255.255.**224**.0
- /29 → 8 + 8 + 8 + **5** → 255.255.255.**248**

Reverse: mask **255.255.255.240** → 240 = 4 ta 1 → 24 + 4 = **/28**.

---

## Step 2 — Koyta address, koyta host

| Ki | Formula |
|---|---|
| Total address | **2^h** |
| Usable host | **2^h − 2** |

−2 keno? Each subnet er **first address = network address** (host bit shob 0), **last address = broadcast** (host bit shob 1). Ei duita kono PC ke assign kora jay na.

- /26 → h = 6 → 64 address, **62** host
- /24 → h = 8 → 256 address, **254** host
- /20 → h = 12 → **4096** address, **4094** host
- /30 → h = 2 → 4 address, **2** host (router-router link)

---

## Step 3 — Block size (eta-i key concept)

Mone koro: **/24** = first 3 ta number fixed, 4th number **fully free** (0–255). Kono octet er majhe boundary nei.

Kintu prefix **8, 16, 24, 32 er majhe** porle (example /26), ekta octet **half fixed, half free** hoye jay. Oi octet ta-i **interesting octet**. Shob calculation shudhu oi ekta octet e.

### 3a. Interesting octet konta?

| Prefix | Interesting octet |
|---|---|
| /9 – /15 | 2nd |
| /17 – /23 | 3rd |
| /25 – /31 | 4th |

/8, /16, /24 hole kono interesting octet nei — next octet gulo fully free.

### 3b. Oi octet e koyta bit free?

**free bit = (octet boundary) − prefix**. Octet boundary = 16 (2nd octet), 24 (3rd), 32 (4th).

- /26 → 4th octet → 32 − 26 = **6** free bit
- /21 → 3rd octet → 24 − 21 = **3** free bit

### 3c. Block size = 2^free bit

Interesting octet ta 0, 1, 2, 3 … kore ek ek kore room change kore na, **jump kore kore** room change kore. Jump er size = block size.

/26 → 2^6 = **64**. 4th octet er 0–255 ke 64 kore divide:

```
4th octet:   0 ──── 63 | 64 ──── 127 | 128 ──── 191 | 192 ──── 255
             Room 1     | Room 2      | Room 3       | Room 4
```

**Room start hoy block size er multiple e:** 0, 64, 128, 192.

| Prefix | Interesting octet | Free bit | Block | Room start |
|---|---|---|---|---|
| /25 | 4th | 7 | 128 | 0, 128 |
| /26 | 4th | 6 | 64 | 0, 64, 128, 192 |
| /27 | 4th | 5 | 32 | 0, 32, 64, 96 … |
| /28 | 4th | 4 | 16 | 0, 16, 32, 48 … |
| /29 | 4th | 3 | 8 | 0, 8, 16 … |
| /30 | 4th | 2 | 4 | 0, 4, 8 … |
| /19 | 3rd | 5 | 32 | 0, 32, 64 … |
| /20 | 3rd | 4 | 16 | 0, 16, 32 … |
| /21 | 3rd | 3 | 8 | 0, 8, 16 … |

### 3d. Interesting octet 3rd hole (/17 – /23)

/21 → `10.50.___.___`
- 10.50 → fixed
- 3rd octet → 3 free bit → block **8** → room: 0, 8, 16 … 120, **128**, 136 …
- 4th octet → **fully free** (0–255)

Tai ekta room = **10.50.128.0 theke 10.50.135.255**. Next room 10.50.136.0 theke.

### Shortcut (book e eta dey): 256 − mask

/26 er mask 255.255.255.**192** → 256 − 192 = **64**. Same answer.
Free bit er rule ar ei shortcut — jeta easy lage seta use koro.

---

## Step 4 — Given IP er network / broadcast / host range

**Recipe:**
1. Interesting octet identify koro, block size calculate koro.
2. Interesting octet er value ke block size er **nearest lower multiple** e round down koro → **network**. Er porer octet gulo → **0**.
3. Next subnet er start − 1 → **broadcast**. Er porer octet gulo → **255**.
4. Host range = network + 1 theke broadcast − 1.

### Example 1 — 192.168.16.70/26

- Block 64, 4th octet. Multiple: 0, **64**, 128 … → 70 pore 64 er room e.
- Network = **192.168.16.64**
- Next subnet .128 → Broadcast = **192.168.16.127**
- Host = **.65 – .126** (62 ta)

### Example 2 — 172.16.45.200/20

- /20 → 255.255.**240**.0 → block **16**, **3rd** octet.
- 16 er multiple: 0, 16, **32**, 48 → 45 pore 32 er room e.
- Network = **172.16.32.0** (4th octet 0 hoye gelo)
- Next subnet 48 → 3rd octet = 47, 4th = 255 → Broadcast = **172.16.47.255**
- Host = **172.16.32.1 – 172.16.47.254**

Note: 4th octet er 200 ke amra consider-i kori ni — interesting octet 3rd, tai shudhu 45 niye kaj.

### Example 3 — 10.50.130.7/21

- /21 → .248 → block **8**, 3rd octet. 8 er multiple: 120, **128**, 136 → 130 → 128.
- Network **10.50.128.0**, Broadcast **10.50.135.255**
- Host 10.50.128.1 – 10.50.135.254

> Trap: ekhane 10.50.130.0 ar 10.50.130.255 **valid host**! /24 er cheye boro block e .0 / .255 mane network/broadcast na-o hote pare. Shudhu puro block er first ar last address-i bad.

### Example 4 — 200.1.1.10/30

- Block 4. Multiple: 4, **8**, 12 → network **.8**, broadcast **.11**, host **.9 ar .10**.

---

## Step 5 — "At least N ta host lagbe" → kon prefix?

**2^h − 2 ≥ N** hoy emon **smallest h** khojo. Prefix = 32 − h.

| Host lagbe | h | Prefix |
|---|---|---|
| 50 | 2^6 − 2 = 62 ≥ 50 → 6 | **/26** |
| 62 | 62 ≥ 62 → 6 | **/26** |
| 64 | 62 < 64 tai 7 → 126 | **/25** ← trap |
| 500 | 2^9 − 2 = 510 → 9 | **/23** |
| 1000 | 2^10 − 2 = 1022 → 10 | **/22** |

Trap: 64 host er jonno /26 **na** — /26 e only 62 host.

---

## Step 6 — "N ta subnet lagbe" / ekta block split kora

**Borrowed bit s:** 2^s ≥ N hoy emon smallest s. New prefix = old prefix + s.

- 192.168.1.0/24 ke **6** ta subnet → 2^3 = 8 ≥ 6 → s = 3 → **/27**, each ta 30 host.
  Subnet: .0, .32, .64, .96, .128, .160, .192, .224

**Koyta subnet hobe** (ek prefix theke arek prefix e split korle) = **2^(new − old)**

- /24 → /28: 2^4 = **16** subnet
- /16 → /20: 2^4 = **16** subnet, each ta 4094 host
- /16 → /24: 2^8 = **256** subnet

---

## Step 7 — Duita IP same subnet e?

Duitar network address calculate koro. Same hole same subnet.

- 192.168.1.60/26 → network .0 · 192.168.1.70/26 → network .64 → **different subnet** (router lagbe)

## Step 8 — Ei IP ki PC ke assign kora jabe?

Network ba broadcast address hole **na**.

- 192.168.1.127/25 → block 128 → network .0, broadcast **.127** → **na**
- 10.1.4.0/22 → block 4 (3rd octet), 4 nijei multiple → eta-i network → **na**
- 10.1.5.0/22 → network 10.1.4.0, broadcast 10.1.7.255 → **ha, valid host**

---

## Step 9 — Summarisation (supernetting)

Koyekta network ke ekta route e combine kora. Shortcut:

1. Koyta network? Seta 2^k hote hobe (2, 4, 8 …).
2. Start er number ta 2^k er multiple hote hobe.
3. New prefix = old prefix − k.

- 192.168.4.0/24 … 192.168.7.0/24 → 4 ta = 2^2, start 4 holo 4 er multiple → **192.168.4.0/22**
- 172.16.8.0/24 … 172.16.15.0/24 → 8 ta = 2^3 → **172.16.8.0/21**

Binary diye verify: 4 = 000001**00**, 7 = 000001**11** → first 6 bit common → 16 + 6 = /22 ✔

## Step 10 — VLSM

Different size er subnet. **Largest requirement first**, lowest free address theke allocate koro.

10.0.0.0/24, lagbe 60, 28, 12, 2 host:

| Lagbe | Prefix | Block | Range |
|---|---|---|---|
| 60 | /26 | 64 | 10.0.0.0 – .63 |
| 28 | /27 | 32 | .64 – .95 |
| 12 | /28 | 16 | .96 – .111 |
| 2 | /30 | 4 | .112 – .115 |

## Step 11 — Wildcard mask (ACL e lage)

**255.255.255.255 − mask.** Shortcut: interesting octet e **block − 1**, er porer shob octet 255.

- /26 → 0.0.0.**63** · /21 → 0.0.**7**.255 · /28 → 0.0.0.15

---

## Exam er jonno 30-second formula

```
h = 32 − prefix          host = 2^h − 2
block = 2^((16/24/32) − prefix)   ba   256 − mask   (interesting octet e)
network = nearest lower multiple, porer octet 0
broadcast = next network − 1, porer octet 255
```

---

## Practice (age nije solve koro, tarpor answer dekho)

1. 192.168.10.100/27 → network, broadcast, host range?
2. 172.20.77.9/19 → network, broadcast?
3. 192.168.1.200/28 → network, broadcast?
4. 10.10.10.10/23 → last usable host?
5. 100 host lagbe → kon prefix?
6. 1000 host lagbe → kon prefix?
7. 192.168.5.0/24 ke at least 10 ta equal subnet → prefix ar host per subnet?
8. 172.16.0.0/16 ke /22 te split korle koyta subnet, each ta koy host?
9. Mask 255.255.255.248 → prefix ar usable host?
10. /12 te usable host koyta?
11. 192.168.1.64/26 ki PC ke assign kora jabe?
12. 200.10.20.130/25 ar 200.10.20.126/25 same subnet e?
13. 10.1.0.0/24 – 10.1.3.0/24 summarise koro.
14. /21 er wildcard mask?
15. /20 te total address koyta?

<details>
<summary>Answers</summary>

1. Block 32 → 96 → network **192.168.10.96**, broadcast **.127**, host .97 – .126 (30)
2. /19 → .224 → block 32 (3rd) → 77 → 64 → **172.20.64.0**, broadcast **172.20.95.255**
3. Block 16 → 192 → **.192**, broadcast **.207**
4. /23 → .254 → block 2 (3rd) → 10 → network 10.10.10.0, broadcast 10.10.11.255 → last host **10.10.11.254**
5. 2^7 − 2 = 126 → **/25**
6. 2^10 − 2 = 1022 → **/22**
7. 2^4 = 16 ≥ 10 → **/28**, **14** host
8. 2^(22−16) = **64** subnet, 2^10 − 2 = **1022** host
9. 248 = 5 ta 1 → **/29**, **6** host
10. h = 20 → 2^20 − 2 = **1,048,574**
11. Block 64 → .64 nijei network address → **na**
12. Block 128 → .130 er network .128, .126 er network .0 → **na**
13. 4 ta = 2^2, start 0 → **10.1.0.0/22**
14. Block 8 → **0.0.7.255**
15. 2^12 = **4096** (usable 4094)

</details>

Aro practice: [mcq-03.md](mcq-03.md) te subnetting er question shobcheye beshi, kichu ache [mcq-02.md](mcq-02.md) ar [mcq-06.md](mcq-06.md) e.
