# Subnetting — step by step

## Ekdom shuru: "192.168.1.0/24" mane ki?

**1. IP address = device er number.** Network e prottek PC, printer, phone er ekta number lage, mobile number er moto. Jemon `192.168.1.5`.
4 ta number, dot diye alada, prottek ta **0 theke 255**.

**2. Office ke ekta na, ek gocha number dite hoy.** 200 PC thakle 200 ta address lage.

**3. Gocha ta chhoto kore likhar niyom = `/number`.**
`192.168.1.0/24` mane:

```
192 . 168 . 1 . ___
 \_____________/    \__ eta 0 theke 255 porjonto jekono kichu
   fix (bodlabe na)
```

→ 192.168.1.**0**, 192.168.1.**1**, … 192.168.1.**255** = **256 ta address**.

Mobile number er moto: "0171-234-5**__**" er shob number amar office er, ei kotha bolle shesh 2 digit bodle 100 ta number pao.

**4. /24 keno "prothom 3 ta number fix"?** Prottek number = 8 bit. /24 = 24 bit fix = 8 + 8 + 8 = prothom 3 ta number.

| Lekha | Fix | Range | Koyta |
|---|---|---|---|
| 10.0.0.0/**8** | 10 | 10.\_\_\_.\_\_\_.\_\_\_ | 16,777,216 |
| 172.16.0.0/**16** | 172.16 | 172.16.\_\_\_.\_\_\_ | 65,536 |
| 192.168.1.0/**24** | 192.168.1 | 192.168.1.\_\_\_ | 256 |

**/ er por number boro → beshi fix → range choto.**

**5. "Bank 192.168.1.0/24 pelo" mane:** bank er network admin thik korlo, office er shob device er address hobe 192.168.1.\_\_\_ theke.

**6. Subnetting** = ei 256 ta number ke bhag kora: 0–63 Accounts, 64–127 IT, 128–191 ATM, 192–255 Guest. Prottek bhag 64 ta = /26 (/24 er cheye 2 bit beshi fix, tai range 4 bhager 1 bhag).

---

## Age eta: subnetting jinish ta ki?

**IP address = thikana.** Ekta onsho bole kon **elaka** (network), baki onsho bole kon **bari** (host).
`/prefix` bole koto bit porjonto elaka. Baki bit gulo diye bari.

**Subnetting = ek ta boro network ke kete koyekta choto network banano.**
Ek ta boro hall room e deyal tule koyekta choto room banano. Room theke room e jete **door (router)** lage.

**Keno katbo?** Dhoro bank 192.168.1.0/24 pelo (256 ta address, shob ek network e):
- Ekta PC broadcast korle **shob 254 ta PC** shune. Network e hoichoi beshi.
- Accounts ar IT er PC ek network e, majhe kono deyal (security) nei.
- Router-router link e lage mathro 2 ta address. Puro /24 dile 252 ta noshto hoy.

**Kivabe katbo?** Prefix ta dane shorao. /24 → /26 mane host part theke **2 bit** network e niye gele, tai 2^2 = **4 ta tukra**:

```
0 ─────── 63 | 64 ────── 127 | 128 ───── 191 | 192 ───── 255
  Room A      |   Room B      |   Room C      |   Room D
  (64 ta)     |   (64 ta)     |   (64 ta)     |   (64 ta)
```

Prottek room e:
- **Prothom number = network address** → room er naam (jemon "Room B = .64")
- **Shesh number = broadcast** → puro room e ekshathe bola mic
- **Majher gulo = PC der address** (64 − 2 = 62 ta)

**Mask er kaj:** PC ke bole dey "tomar address er kotukhani room number".
PC destination dekhe:
- Nijer room e → shorasori pathay.
- Onno room e → **default gateway (router)** e pathay.

**Tahole exam er question gulo asole 3 rokom:**

| Question | Asole jiggesh korche |
|---|---|
| Usable host koyta? | Ek ta room e koyta PC dhore? |
| Network / broadcast ki? | Ei IP **kon room e** porche, room er prothom ar shesh number ki? |
| Koyta subnet / kon prefix? | Koy bhag e katbo, ba koto boro room lagbe? |

**Block size** = ek ta room koto boro (upore 64). Baki shob niche er step gulo diye hishab kora.

---

Puro jinish ta **3 ta jinish** er upor dariye ache:

1. Bit value: **128 64 32 16 8 4 2 1**
2. Power of 2: 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096 …
3. **Block size** (magic number) = 256 − mask value

Egula parle shob question 30 second e hoye jabe. Kichu mukhosto korte hobe na.

---

## Step 0 — /prefix mane ki?

IPv4 address = **32 bit** (4 octet × 8 bit).

`192.168.1.70/26` mane: prothom **26 bit = network part**, baki **32 − 26 = 6 bit = host part**.

```
192      .168      .1        .70
11000000.10101000.00000001.01000110
|<------------- 26 network bits ------------>|<-6 host->|
```

- Network bit fix thake (oi subnet er shob PC te same).
- Host bit gulo bodlie bodlie alada alada PC er address hoy.

**Host bit h = 32 − prefix.** Ei ekta number thekei baki shob ber hoy.

---

## Step 1 — Prefix theke mask

Mask = prothom `prefix` ta bit 1, baki 0.

Ek octet e bam theke koyta 1 ache, tar value:

| 1 koyta | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Value | 128 | 192 | 224 | 240 | 248 | 252 | 254 | 255 |

(128, +64 = 192, +32 = 224, +16 = 240, +8 = 248, +4 = 252, +2 = 254, +1 = 255 — bit value jog korlei hoy.)

**Niyom:** prefix ke 8 diye bhag koro.

- /26 → 26 = 8 + 8 + 8 + **2** → 255.255.255.**192**
- /21 → 21 = 8 + 8 + **5** → 255.255.**248**.0
- /19 → 8 + 8 + **3** → 255.255.**224**.0
- /29 → 8 + 8 + 8 + **5** → 255.255.255.**248**

Ulta: mask **255.255.255.240** → 240 = 4 ta 1 → 24 + 4 = **/28**.

---

## Step 2 — Koyta address, koyta host

| Ki | Formula |
|---|---|
| Total address | **2^h** |
| Usable host | **2^h − 2** |

−2 keno? Prottek subnet er **prothom address = network address** (host bit shob 0), **shesh address = broadcast** (host bit shob 1). Ei duita kono PC ke deoa jay na.

- /26 → h = 6 → 64 address, **62** host
- /24 → h = 8 → 256 address, **254** host
- /20 → h = 12 → **4096** address, **4094** host
- /30 → h = 2 → 4 address, **2** host (router-router link)

---

## Step 3 — Block size (eta-i asol chabi)

Mone koro: **/24** = prothom 3 ta number fix, 4th number **puro free** (0–255). Kono number "kata" na.

Kintu prefix **8, 16, 24, 32 er majhe** porle (jemon /26), ekta number **ardhek fix, ardhek free** hoye jay. Oi number ta-i **kata number** (boi te bole *interesting octet*). Shob hishab oi ek ta number e.

### 3a. Kata number konta?

| Prefix | Kata number |
|---|---|
| /9 – /15 | 2nd |
| /17 – /23 | 3rd |
| /25 – /31 | 4th |

/8, /16, /24 hole kono number kata na — porer number gulo puro free.

### 3b. Oi number e koyta bit free?

**free bit = (oi ghorer shesh) − prefix**. Ghorer shesh = 16 (2nd number), 24 (3rd), 32 (4th).

- /26 → 4th number → 32 − 26 = **6** free bit
- /21 → 3rd number → 24 − 21 = **3** free bit

### 3c. Block size = 2^free bit

Kata number ta 0, 1, 2, 3 … kore ek ek kore room bodlay na, **lafiye lafiye** room bodlay. Laf er size = block size.

/26 → 2^6 = **64**. 4th number er 0–255 ke 64 kore kata:

```
4th number:  0 ──── 63 | 64 ──── 127 | 128 ──── 191 | 192 ──── 255
             Room 1     | Room 2      | Room 3       | Room 4
```

**Room shuru hoy block size er gun-fol e:** 0, 64, 128, 192.

| Prefix | Kata number | Free bit | Block | Room shuru |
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

### 3d. 3rd number kata hole (/17 – /23)

/21 → `10.50.___.___`
- 10.50 → fix
- 3rd number → 3 free bit → block **8** → room: 0, 8, 16 … 120, **128**, 136 …
- 4th number → **puro free** (0–255)

Tai ek ta room = **10.50.128.0 theke 10.50.135.255**. Porer room 10.50.136.0 theke.

### Shortcut (boi te eta dey): 256 − mask

/26 er mask 255.255.255.**192** → 256 − 192 = **64**. Same answer.
Free bit er niyom ar ei shortcut — jeta shohoj lage seta use koro.

---

## Step 4 — Deoa IP er network / broadcast / host range

**Recipe:**
1. Kata number chino, block size ber koro.
2. Kata number er value ke block size er **niche er multiple** e namao → **network**. Er por er number gulo → **0**.
3. Porer subnet er shuru − 1 → **broadcast**. Er por er octet gulo → **255**.
4. Host range = network + 1 theke broadcast − 1.

### Example 1 — 192.168.16.70/26

- Block 64, 4th octet. Multiple: 0, **64**, 128 … → 70 porche 64 er ghore.
- Network = **192.168.16.64**
- Porer subnet .128 → Broadcast = **192.168.16.127**
- Host = **.65 – .126** (62 ta)

### Example 2 — 172.16.45.200/20

- /20 → 255.255.**240**.0 → block **16**, **3rd** octet.
- 16 er multiple: 0, 16, **32**, 48 → 45 porche 32 er ghore.
- Network = **172.16.32.0** (4th octet 0 hoye gelo)
- Porer subnet 48 → 3rd octet = 47, 4th = 255 → Broadcast = **172.16.47.255**
- Host = **172.16.32.1 – 172.16.47.254**

Lokkho koro: 4th octet er 200 ke amra dekhi-i ni — kata number 3rd, tai shudhu 45 niye kaj.

### Example 3 — 10.50.130.7/21

- /21 → .248 → block **8**, 3rd octet. 8 er multiple: 120, **128**, 136 → 130 → 128.
- Network **10.50.128.0**, Broadcast **10.50.135.255**
- Host 10.50.128.1 – 10.50.135.254

> Trap: ekhane 10.50.130.0 ar 10.50.130.255 **valid host**! /24 er cheye boro block e .0 / .255 mane network/broadcast na-o hote pare. Shudhu puro block er prothom ar shesh address-i baad.

### Example 4 — 200.1.1.10/30

- Block 4. Multiple: 4, **8**, 12 → network **.8**, broadcast **.11**, host **.9 ar .10**.

---

## Step 5 — "Kom-pokkhe N ta host lagbe" → kon prefix?

**2^h − 2 ≥ N** hoy emon **sobcheye choto h** khojo. Prefix = 32 − h.

| Host lagbe | h | Prefix |
|---|---|---|
| 50 | 2^6 − 2 = 62 ≥ 50 → 6 | **/26** |
| 62 | 62 ≥ 62 → 6 | **/26** |
| 64 | 62 < 64 tai 7 → 126 | **/25** ← trap |
| 500 | 2^9 − 2 = 510 → 9 | **/23** |
| 1000 | 2^10 − 2 = 1022 → 10 | **/22** |

Trap: 64 host er jonno /26 **na** — /26 e mathro 62 host.

---

## Step 6 — "N ta subnet lagbe" / ek block bhanga

**Borrow kora bit s:** 2^s ≥ N hoy emon sobcheye choto s. Notun prefix = purono + s.

- 192.168.1.0/24 ke **6** ta subnet → 2^3 = 8 ≥ 6 → s = 3 → **/27**, prottek ta 30 host.
  Subnet: .0, .32, .64, .96, .128, .160, .192, .224

**Koyta subnet hobe** (ek prefix theke arek prefix e bhangle) = **2^(notun − purono)**

- /24 → /28: 2^4 = **16** subnet
- /16 → /20: 2^4 = **16** subnet, prottek ta 4094 host
- /16 → /24: 2^8 = **256** subnet

---

## Step 7 — Duita IP ek subnet e?

Duitar network address ber koro. Same hole same subnet.

- 192.168.1.60/26 → network .0 · 192.168.1.70/26 → network .64 → **alada subnet** (router lagbe)

## Step 8 — Ei IP ki PC ke deoa jabe?

Network ba broadcast hole **na**.

- 192.168.1.127/25 → block 128 → network .0, broadcast **.127** → **na**
- 10.1.4.0/22 → block 4 (3rd octet), 4 nije multiple → eta-i network → **na**
- 10.1.5.0/22 → network 10.1.4.0, broadcast 10.1.7.255 → **ha, valid host**

---

## Step 9 — Summarisation (supernet)

Koyekta network ke ek route e jora. Shortcut:

1. Koyta network? Ta 2^k hote hobe (2, 4, 8 …).
2. Shuru-r number ta k er multiple hote hobe.
3. Notun prefix = purono − k.

- 192.168.4.0/24 … 192.168.7.0/24 → 4 ta = 2^2, 4 ta 4 er multiple → **192.168.4.0/22**
- 172.16.8.0/24 … 172.16.15.0/24 → 8 ta = 2^3 → **172.16.8.0/21**

Binary diye jachai: 4 = 000001**00**, 7 = 000001**11** → prothom 6 bit common → 16 + 6 = /22 ✔

## Step 10 — VLSM

Alada alada size er subnet. **Boro ta age**, niche theke boshao.

10.0.0.0/24, lagbe 60, 28, 12, 2 host:

| Lagbe | Prefix | Block | Range |
|---|---|---|---|
| 60 | /26 | 64 | 10.0.0.0 – .63 |
| 28 | /27 | 32 | .64 – .95 |
| 12 | /28 | 16 | .96 – .111 |
| 2 | /30 | 4 | .112 – .115 |

## Step 11 — Wildcard mask (ACL e lage)

**255.255.255.255 − mask.** Shortcut: kata number e **block − 1**, er por shob 255.

- /26 → 0.0.0.**63** · /21 → 0.0.**7**.255 · /28 → 0.0.0.15

---

## Exam e 30 second er formula

```
h = 32 − prefix          host = 2^h − 2
block = 2^((16/24/32) − prefix)   ba   256 − mask   (kata number e)
network = niche er multiple, porer octet 0
broadcast = porer network − 1, porer octet 255
```

---

## Practice (age nije koro, tarpor answer kholo)

1. 192.168.10.100/27 → network, broadcast, host range?
2. 172.20.77.9/19 → network, broadcast?
3. 192.168.1.200/28 → network, broadcast?
4. 10.10.10.10/23 → last usable host?
5. 100 host lagbe → kon prefix?
6. 1000 host lagbe → kon prefix?
7. 192.168.5.0/24 ke kom-pokkhe 10 ta equal subnet → prefix ar host per subnet?
8. 172.16.0.0/16 ke /22 te bhangle koyta subnet, prottek ta koy host?
9. Mask 255.255.255.248 → prefix ar usable host?
10. /12 te usable host koyta?
11. 192.168.1.64/26 ki PC ke deoa jabe?
12. 200.10.20.130/25 ar 200.10.20.126/25 ek subnet e?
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
11. Block 64 → .64 nije network address → **na**
12. Block 128 → .130 er network .128, .126 er network .0 → **na**
13. 4 ta = 2^2, 0 shuru → **10.1.0.0/22**
14. Block 8 → **0.0.7.255**
15. 2^12 = **4096** (usable 4094)

</details>

Aro practice: [mcq-03.md](mcq-03.md) te subnetting er question shobcheye beshi, kichu ache [mcq-02.md](mcq-02.md) ar [mcq-06.md](mcq-06.md) e.
