# Computer Security — story diye bujho

[notes.md](notes.md) er section 2 theke shesh porjonto table gulo **revision sheet**. Ei file ta prottek table er pichoner **story ar "keno"** bole.
Age ekhane ekta section poro, tarpor notes.md er oi table ta dekho — tokhon keyword gulo meaning soho mone thakbe.

Shob story ekta imaginary bank er: **IT officer Rina**, ar ek **hacker** jar target bank.

---

## 2. Risk vocabulary

### Asset, vulnerability, threat, exploit, risk — ek story te

Ekta bari er example dhoro:
- **Asset** = almari te rakha gold. Je jinish ta protect korte chao.
- **Vulnerability** = janala r lock ta bhanga. **Tomar nijer** weakness.
- **Threat** = elakar chor. **Baire theke** je kharap kichu korte pare (manush, flood, fire, insider employee).
- **Exploit** = chor er trick: bhanga lock khulbar exact technique.
- **Risk** = chor ashar **chance × gold harale koto loss**.

Ekhon bank e same jinish:
- Customer database = **asset**.
- Database server e 2 bochor patch deoa hoy ni = **vulnerability**.
- Ekta hacker group = **threat**.
- Internet e ekta Metasploit module ache je oi purono bug ta use kore server e dhuke = **exploit**.
- Risk = hacker oi server porjonto pouchanor chance × data leak er damage.

> Key point: server ta jodi internet e connected na thake, vulnerability thakleo **likelihood kom → risk kom**. Risk = Likelihood × Impact.

**Threat vs vulnerability** e shobcheye beshi bhul hoy. Mone rakho: vulnerability **tomar bhitore** (fix korte paro — patch, strong password). Threat **baire** (hacker ke tumi bondho korte paro na).

**Zero-day** = emon bug jeta vendor (Microsoft etc.) **ekhono jane na**, tai patch nei. Vendor er hate fix korar jonno "0 din" shomoy. Antivirus signature o nei, tai khub dangerous.

### Risk treatment — risk niye 4 ta kaj kora jay

Bank ekta notun "QR payment" feature launch korte chay, kintu security risk ache:

| Option | Bank ki korlo |
|---|---|
| **Avoid** | Feature tai launch korlo na. Risk er source-i nei. |
| **Mitigate / Reduce** | Launch korlo, kintu firewall, MFA, transaction limit diye risk komalo. |
| **Transfer** | Cyber insurance kinlo, ba vendor ke contract e responsibility dilo. Loss hole onno keu pay kore. |
| **Accept** | Fix er cost loss er cheye beshi, tai management sign kore "ei risk ta amra nibo" bollo. |

### SLE, ALE — ekta hishab

Ekta server er value **10 lakh** (Asset Value). Fire lagle server er **40%** noshto hoy (Exposure Factor).
- **SLE** (Single Loss Expectancy) = ekbar fire hole loss = 10 lakh × 40% = **4 lakh**
- Fire **2 bochore ekbar** hoy → ARO (Annual Rate of Occurrence) = **0.5**
- **ALE** (Annual Loss Expectancy) = protti bochor gore loss = 4 lakh × 0.5 = **2 lakh**

Keno lage? Fire suppression system er cost bochore 3 lakh hole, seta 2 lakh loss thekanor jonno **worth na**. ALE diye control er cost justify kora hoy.

**CVE** = ekta public vulnerability er ID number, NID er moto. Example: CVE-2017-0144 = EternalBlue (WannaCry eta use korechilo).
**CVSS** = oi vulnerability koto serious, 0–10 score. 9+ = critical.

### Control types — duita dimension

Ekta control ke **duita prosno** diye classify kora hoy:
1. **Ki dhoroner?** (nature) — administrative / technical / physical
2. **Ki kaj kore?** (function) — preventive / detective / corrective …

Bank er vault room er story:
- Policy: "vault 2 jon officer chara khola jabe na" → **administrative** (kagoje lekha rule, training, background check)
- Vault er electronic access system, firewall, encryption → **technical** (software/hardware logic)
- Mota lohar door, guard, CCTV, fence → **physical**

Ebar function:
- Door e guard dariye → keu dhukte **parbe na** → **preventive**
- CCTV recording → churi hoye gele pore **dhora pore** → **detective**
- Churi r por backup theke data restore, patch install → **corrective**
- Door e lekha "CCTV camera in operation" → chor **bhoy pay** → **deterrent**
- Choto branch e officer mathro ekjon, tai maker-checker shombhob na → manager protti din report review kore → **compensating** (main control er bodole alternate)
- DR site e shift kore bank abar chalu kora → **recovery**

> Trap: ek-i jinish duita function korte pare. **CCTV** = detective (recording) + deterrent (dekha jay). **IDS** = detective (shudhu alert), **IPS** = preventive (block kore).

Ekta control e duita label-i thake: firewall = **technical + preventive**, security training = **administrative + preventive**, backup restore = **technical + corrective**.

---

## 3. Cryptography

### Symmetric — ek-i chabi

Rina ar Karim ekta lockbox use kore. **Duijon er kache same chabi.** Rina lock kore pathay, Karim same chabi diye khole.
- Khub **fast** → boro data (file, disk, video) encrypt korte use hoy.
- **Problem: chabi ta Karim er kache pathabe kivabe?** Courier e pathale majhe keu copy kore nite pare. Etake **key distribution problem** bole.
- 10 jon jodi protita pair alada chabi rakhe: 10 × 9 / 2 = **45** ta chabi. Manush barle chabi onek beshi bare: n(n−1)/2.

Example: DES, 3DES, **AES**, Blowfish, RC4, ChaCha20.

### Asymmetric — padlock ar chabi

Karim onek gulo **khola padlock** (public key) shobaike free te bilie dilo. Oi padlock er **chabi** (private key) shudhu Karim er kache.
Rina ekta box e message rekhe Karim er padlock diye **click** kore lock korlo. Ekhon Rina nijeo khulte parbe na — **shudhu Karim** parbe.
- Kono secret share korte holo na → key distribution problem solved.
- Kintu math heavy, tai **slow** → choto data er jonno (key exchange, signature).
- Protti jon er 2 ta key → n jon e **2n** key (10 jon = 20).

Example: **RSA**, **ECC**, **Diffie-Hellman**, ElGamal, DSA.

### Hybrid — duitar best (TLS, PGP)

Asymmetric diye boro file encrypt korle slow. Tai:
1. Ekta random **session key** banao (symmetric).
2. Oi session key ta receiver er **public key** diye lock kore pathao (asymmetric — data choto, tai fast enough).
3. Baki shob data **AES** diye session key te encrypt koro (fast).

Lockbox er chabi ta padlock-deoa envelope e pathano — eta-i hybrid.

### Encrypt vs sign — kon key?

- **Encrypt** (confidentiality): **receiver er public key** diye lock → shudhu receiver er private key khulbe.
- **Sign** (proof of sender): **sender er private key** diye sign → je keu sender er public key diye verify korte pare. Shudhu sender er kache private key, tai shudhu sender-i ei signature banate pare.

### Algorithm gulor story

- **DES** (1970s): key mathro **56 bit**. 1998 e ekta special machine 56 ghontay brute force kore bhenge felechilo. Tai broken.
- **3DES**: DES ke 3 bar chalao → key 168 bit, kintu meet-in-the-middle attack er karone effective security **112 bit**. Slow, ekhon deprecated.
- **AES** (2001 theke standard, original naam Rijndael): DES er replacement. Key 128/192/256 bit, kintu **block shob shomoy 128 bit**. Rounds 10/12/14.
- **Block vs stream cipher**: block cipher data ke 128-bit tukro kore encrypt kore (AES). Stream cipher byte by byte encrypt kore (**RC4** — WEP e use hoto, broken).
- **RSA**: duita boro prime gun kora shohoj, kintu gunfol theke abar prime duita ber kora (factoring) prai impossible. Eitar upor security.
- **ECC**: RSA er same security **onek choto key** e (256-bit ECC ≈ 3072-bit RSA) → mobile, smart card er jonno best.
- **Diffie-Hellman**: duijon public channel e kotha bole ekta **shared secret** e pouchay, secret ta kokhono pathay na. Kintu DH bole na **kar shathe** kotha bolcho. Tai hacker majhe boshe duijoner shathe alada DH kore → **MITM**. Fix: DH message gulo certificate diye sign kora.

### Block cipher mode

- **ECB**: same plaintext block → same ciphertext block. Ekta penguin er chobi ECB te encrypt korle encrypted chobitei penguin er shape dekha jay! Pattern leak → **avoid**.
- **CBC**: IV ar ager block er shathe mix kore → pattern lukay.
- **CTR**: block cipher ke stream cipher er moto chalay.
- **GCM**: CTR + authentication tag → encryption **ar** tamper detection eksathe (AEAD). TLS 1.2/1.3, WPA3 te use hoy.

### Classical ar onnano

- **Caesar**: protita letter 3 ghor shift (A→D). **Vigenère**: keyword diye alada alada shift (polyalphabetic).
- **Steganography**: message ke unreadable kore na, message er **existence-i lukay** (chobir pixel er bhitore). Encryption = "ki likha bujhba na", steganography = "kichu je likha ache-i jano na".
- **Kerckhoffs principle**: algorithm public thakuk, shudhu **key** secret. Lock er design shobai jane, tobu chabi chara khola jay na.

RSA mini hishab: notes.md e ache (p=3, q=11 → n=33, φ=20, e=3, d=7).

### Hashing — data er fingerprint

Hash function je kono size er data nie **fixed size** er ekta "fingerprint" dey.
- 1 KB file ba 1 GB movie — SHA-256 output shob shomoy **256 bit**.
- Input e 1 ta letter change korle output **puro alada** (avalanche effect).
- Output theke input e **fire jaoa jay na** (one-way). Kono key nei. Tai **hash ≠ encryption**.

Use: software download page e SHA-256 checksum deoa thake. Download er por nije hash kore milao — mille file **change hoy ni** (integrity). Hash data ke lukay na, tai confidentiality dey na.

**Collision** = duita alada file er same hash. MD5 ar SHA-1 e researchers collision baniye dekhiyeche → broken. SHA-256 ekhono safe.

### HMAC — hash + secret key

Bank ar ekta partner er kache ekta shared secret key ache. Message pathanor shomoy **message + key** er hash pathay.
- Hacker message change korle notun HMAC banate parbe na (key nei) → **integrity + authenticity**.
- Kintu key **duijon er kache**, tai partner pore bolte pare "eta bank baniyeche" → **non-repudiation nei**. Non-repudiation er jonno lage asymmetric digital signature.

### Password storage — database leak er story

Bank er user table leak hoye gelo. Password kivabe rakha chilo, tar upor depend kore koto damage:

1. **Plain text**: shob password shorasori dekha jay. Worst.
2. **Shudhu hash (MD5/SHA-256)**: hacker er kache **rainbow table** ache (age theke calculate kora "hash → password" er list). Ar GPU protti second e **billion** hash try korte pare. Ar "123456" password er shob user er hash same, tai ekta bhangle shob bhange.
3. **Salt + hash**: protti user er jonno ekta **random salt** password er shathe jog kore hash. Rainbow table kaj kore na (salt ta table e chilo na), ar same password er hash o alada hoy.
4. **Salt + slow hash (bcrypt, scrypt, Argon2, PBKDF2)**: ekta hash e ~100 ms lage. User er login e kono problem nei, kintu hacker billion/second theke koyek hajar/second e neme ashe. **Argon2** 2015 er Password Hashing Competition winner.
5. **Pepper**: ekta secret jeta **database e na**, alada jaygay (app config, HSM) rakha. Shudhu DB leak hole hacker er hate pepper nei.

### Digital signature — MD er email

MD email pathalen: "Ei account e 50 lakh transfer koro." Kivabe jano email ta MD-i pathiyeche ar majhe keu change kore ni?

**Sign (MD er side):** email er hash → hash ta **MD er private key** diye encrypt = **signature**. Email + signature pathano hoy.
**Verify (tomar side):** signature ke **MD er public key** diye decrypt → hash A. Email ta nije hash koro → hash B. A = B hole:
- Email change hoy ni → **integrity**
- MD-i pathiyeche → **authentication**
- MD pore deny korte parben na, karon private key shudhu tar kache → **non-repudiation**

Email er text kintu shobai porte pare → signature **confidentiality dey na**.

### Certificate ar PKI — public key er NID card

Notun problem: "ei public key ta je MD er-i", kivabe jano? Hacker nijer public key diye bolte pare "eta MD er key".

**Digital certificate (X.509)** = public key er NID card. Ete lekha: "ei public key ta **mybank.example** er", validity date, serial number — ar sheta sign kore ekta **CA** (Certificate Authority), passport office er moto trusted authority. Certificate e **private key thake na**.

- Browser/OS e age theke koyekta **Root CA** install kora thake. Tara self-signed.
- **Chain of trust**: Root CA → Intermediate CA → mybank.example er certificate. Browser chain dhore uporer dike verify kore.
- **RA** (Registration Authority) = je desk certificate deoar age tomar document verify kore. CA sign kore, RA identity check kore.
- Private key churi hole certificate **revoke** korte hoy. Check korar 2 upay: **CRL** = revoked certificate er list download (blacklist), **OCSP** = live jiggesh kora "ei certificate ta valid?"

### TLS — https://mybank.example khulle ki hoy

1. Server tar **certificate** pathay → browser CA chain dhore verify kore → server **authenticated** (sotti bank er server).
2. Duijon **(EC)DHE** key agreement kore → ekta **session key**.
3. Baki shob data **AES-GCM** diye encrypt + integrity protected.

**TLS 1.3** faster (1 round trip handshake), ar purono weak jinish (RSA key transport, RC4, SHA-1, CBC) bad diyeche. SSL 2/3, TLS 1.0/1.1 deprecated.

**Forward secrecy story:** hacker 1 bochor dhore bank er encrypted traffic record korlo. Tarpor server er private key churi korlo.
- Purono **RSA key transport** hole: protita session key oi private key diye encrypted chilo → hacker **shob purono traffic** decrypt kore felbe.
- **Ephemeral DH (DHE/ECDHE)** hole: protti session er key kaj shesh hole fele deoa hoy, private key shudhu sign korte use hoy → purono traffic **safe**. Eta-i forward secrecy.

### SFTP vs FTPS

Naam same lage, kintu:
- **SFTP** = **SSH** er bhitore file transfer, port 22, ekta connection. Eta FTP-i na.
- **FTPS** = purono **FTP** er upor **TLS** er coat. Port 21/990 + alada data channel.
- Plain FTP (21) password open text e pathay.

### Email security

- **TLS/STARTTLS** = chithi ta raastay protita segment e protected, kintu majher protita mail server chithi khule porte pare. **In transit** protection.
- **PGP / S/MIME** = chithi tai lock kora, shudhu receiver khulte pare → **end-to-end**. PGP = **web of trust** (bondhura ek-ojon er key vouch kore). S/MIME = CA er X.509 certificate.
- Spoofing (onno domain er naam e email) thamate:
  - **SPF** = domain bole "amar email shudhu ei server gulo theke ashbe".
  - **DKIM** = sending domain protita email e digital signature dey.
  - **DMARC** = SPF/DKIM fail korle ki korbe (reject/quarantine) + report.

---

## 4. Attacks

### Flood attacks — service bondho kora

- **DoS**: ekta computer theke ek service e eto request je real customer dhukte pare na.
- **DDoS**: hajar hajar infected computer (**botnet**) eksathe ek target e flood kore. Ekta IP block kore bachano jay na.
- **SYN flood**: TCP handshake hoy SYN → SYN-ACK → ACK. Hacker shudhu **SYN** pathay, server SYN-ACK diye ACK er jonno **wait** kore ar entry ta table e rekhe dey. Shesh ACK kokhono ashe na. Lakh lakh half-open connection e table bhore jay → real user dhukte pare na. Defence: **SYN cookies** (server kichu store kore na, info ta sequence number er bhitore encode kore).
- **Smurf**: hacker network er **broadcast** address e ping pathay, kintu source IP dey **victim** er. Network er shob computer victim ke reply kore → victim dube jay.
- **Ping of death**: 65,535 byte er cheye boro ping packet → purono system crash.

### Phishing family — manush ke thokano

- **Phishing**: hajar jon ke ek-i email: "Apnar account block, ekhane click korun" → fake site e password nay.
- **Spear phishing**: shudhu **Rina ke**, tar naam, branch ar manager er naam diye email → beshi believable.
- **Whaling**: same spear phishing, kintu target **MD/CEO** (boro "whale").
- **Vishing**: phone call: "Bank theke bolchi, OTP ta bolen."
- **Smishing**: SMS e same kaj.
- **Pharming**: tumi **thik URL type koro**, tobu fake site khole. Karon DNS poisoned ba computer er hosts file change kora. Phishing e fake link e click lage, pharming e lage na.

### MITM family — majhe boshe thaka

Hacker tomar ar bank er **majhe** boshe traffic dekhe ba change kore. Kivabe majhe boshe:
- **ARP spoofing**: LAN e shobaike bole "gateway er MAC address amar". Tokhon shobar internet traffic hacker er PC hoye jay.
- **Evil twin**: coffee shop e "Cafe_WiFi" naam er-i ekta fake Wi-Fi khole. Tumi connect korle shob traffic hacker er kache.
- **SSL stripping**: https ke chupi chupi http e namiye dey.

MITM er cousin:
- **Replay**: hacker ekta valid "1000 taka transfer" message record kore pore **abar pathay**. Defence: nonce, timestamp, OTP (ekbar-i use hoy).
- **Session hijacking**: tomar login session er cookie churi kore → password chara-i tumi hoye login.

### Web attacks

**XSS (Cross-Site Scripting):** hacker bank er forum e comment e `<script>` code dilo. Je keu page ta khule, **tar browser** e script ta chole ar tar cookie hacker ke pathiye dey. Browser bhabe script ta trusted bank site er, tai run kore.
- Types: **stored** (DB te save), **reflected** (URL e), **DOM-based** (browser er JS e).
- Defence: output encoding, CSP, HttpOnly cookie (JS cookie porte parbe na).

**CSRF (Cross-Site Request Forgery):** tumi ek tab e bank e logged in. Onno tab e ekta kharap site khulle. Okhane hidden form ache je bank e "transfer to hacker" request pathay. Browser **nijei bank er cookie lagiye** pathay → bank bhabe tumi korecho.
- Defence: **anti-CSRF token** (form e ekta random value, hacker jane na), **SameSite** cookie.

> XSS vs CSRF: XSS = hacker er **code tomar browser e chole** (user trusts site). CSRF = tomar browser theke **tomar ojante request jay**, kono code chole na (site trusts browser).

**SQL injection:** login code:
`SELECT * FROM users WHERE name='$u' AND pass='$p'`
Password box e lekha holo `' OR '1'='1` → query hoye gelo `... pass='' OR '1'='1'` → condition shob shomoy true → password chara login.
- Defence: **parameterized query / prepared statement** (input shob shomoy data hishebe jay, kokhono SQL code hoy na), DB account e least privilege, input validation.

**Command injection:** website e "ping test" feature. Input e `8.8.8.8; rm -rf /` dile shell duita command-i chalay.

**Buffer overflow:** program 10 byte er buffer rekheche, hacker 100 byte pathalo. Extra data stack e **return address** overwrite kore → function shesh hole program hacker er code e jump kore.
- **Bounds check**: size check kore.
- **Stack canary**: return address er age ekta secret value; change hole program abort.
- **DEP/NX**: stack e rakha data code hishebe run hobe na.
- **ASLR**: memory address random, tai hacker jane na kothay jump korbe.

**Directory traversal:** `download?file=../../etc/passwd` → folder er baire file pore.
**Clickjacking:** "Prize jeto" button er upor invisible iframe e bank er "Transfer" button → tumi asole Transfer e click koro. Defence: X-Frame-Options / CSP frame-ancestors.

### Onnano

- **DNS spoofing / cache poisoning**: DNS server ke fake answer khaoano → pharming er engine. Defence: **DNSSEC**.
- **IP spoofing**: packet e fake source IP.
- **APT**: mash/bochor dhore chupchap network e theke data churi, beshirbhag state-backed group. (Example type: SWIFT hack er moto boro bank heist.)
- **Watering hole**: sher pani khawar jaygay wait kore. Hacker bank employee ra je site e beshi jay (jemon ekta banking association portal), sheta infect kore.
- **Typosquatting**: `mybamk.example` er moto ek letter change kora domain.

### Password attacks — bank e 5 bar bhul hole account lock

- **Brute force**: **ekta account** e aaaa, aaab … shob combination. 5 bar e lock → kaj kore na. Search space = (character set)^(length): 4-digit PIN = 10⁴ = 10,000.
- **Dictionary**: wordlist theke common word: password, bangladesh123.
- **Hybrid**: word + variation: Password1!, Dhaka@2026.
- **Password spraying**: hacker **ekta common password** ("Winter@2026") **5000 account** e ekbar kore try kore. Kono account 5 bar e pouchay na → **lockout trigger hoy na**. Dhorar upay: ek IP theke onek account e ekta kore failed login.
- **Credential stuffing**: ekta shopping site er email+password leak hoyeche. Hacker **oi exact pair gulo** bank e try kore. Jara same password duijaygay use kore, tara dhora khay. Defence: MFA, breached-password check.
- **Rainbow table**: precomputed hash list → **salt** e kaj kore na.
- **Shoulder surfing**: pichone theke dekha. **Keylogger**: keystroke record.

> 1 password × onek user = **spraying** · leaked pair = **stuffing** · onek password × 1 user = **brute force**

### Social engineering — technology na, manush ke hack

- **Pretexting**: "Ami head office IT theke bolchi, apnar password reset lagbe" — banano story.
- **Baiting**: parking e "Salary 2026" label deoa infected USB fele rakha.
- **Tailgating / piggybacking**: card chara karo pichone pichone secure door diye dhuke pora.
- **Quid pro quo**: "Free help dicchi, apnar login ta din."
- **Dumpster diving**: dustbin e fela document theke info.
- Best defence: **security awareness training** (administrative control).

---

## 5. Malware

- **Virus**: flu er moto — ekta **host file** lage ar **user action** lage. Infected .exe tumi run korle onno file e chhoray.
- **Worm**: **nije nije** network e chhoray, kono click lage na. **WannaCry** (2017) Windows SMB bug (EternalBlue) diye PC theke PC te lafiye gechilo.
- **Trojan**: Troy er kather ghora. "Free PDF converter" install korle, bhitore lukano backdoor. **Nijeke copy kore na.**
- **RAT**: trojan je hacker ke tomar PC er **remote control** dey.
- **Rootkit**: OS er gobhire (kernel) lukay, antivirus o dekhte pay na. Pray OS **reinstall** lage. **Bootkit** = OS load howar **age** boot sector/UEFI te chole.
- **Ransomware**: shob file encrypt kore bitcoin chay. Defence: **offline/immutable backup** — backup online thakle seta o encrypt hoye jay.
- **Logic bomb**: rag kora admin code likhlo: "payroll theke amar naam bad gele database delete koro." **Condition/date** e trigger.
- **Backdoor**: normal login bypass korar gopon rasta.
- **Botnet / zombie**: infected PC gulo **C&C server** theke command nay → DDoS, spam.
- **Fileless**: disk e kono file nei, memory/PowerShell e chole → file scan kore dhora jay na.
- **Polymorphic / metamorphic**: protti infection e nijer code er chehara bodlay → signature antivirus miss kore.
- **Macro virus**: Word/Excel file e, "Enable content" chaple chole.
- **Spyware / adware / keylogger / scareware**: chupi chupi info churi / unwanted ad / keystroke record / fake "apnar PC infected" warning.

**Antivirus kivabe dhore:**
- **Signature-based**: police er "wanted" chobir list. Shudhu **jana** malware dhore, zero-day miss.
- **Heuristic / behaviour**: "eta shob file encrypt korche — suspicious!" Notun malware o dhore, kintu false alarm beshi.
- **Sandbox**: age ekta cage e chalie dekhe.
- **EDR**: endpoint e continuous monitoring + response.

---

## 6. Network security

### Firewall — building er guard

- **Packet filter (stateless)**: gate er guard shudhu envelope er **address** (IP, port) dekhe, protita alada, kichu mone rakhe na. Fast. Router ACL.
- **Stateful**: guard er hate register: ke baire gelo note kore, tar **reply** ke dhukte dey. Connection table rakhe.
- **Circuit-level**: check kore TCP handshake/session thik moto hoyeche kina, content na (SOCKS).
- **Proxy / application gateway**: guard envelope **khule chithi pore** (HTTP, FTP content), tarpor nije notun kore pathay. Bhitorer computer er identity lukay. Shobcheye slow.
- **NGFW**: modern all-in-one: stateful + app chena (same port 443 e Facebook vs YouTube alada kore) + IPS + user identity + TLS inspection.
- **WAF**: web app specialist — SQLi, XSS thekay.

Rule **upor theke niche**, **first match** e thame, shesh e lukano **deny all**.

### DMZ — bank er reception room

Bank er public web server ar bhitorer core banking database. Web server ke rakha hoy **DMZ** te — internet ar internal LAN er majher ekta alada zone.
- Internet → DMZ: allowed (customer website dekhte parbe).
- DMZ → internal LAN: restricted.
- Web server hack holeo hacker er shamne **arekta firewall**. Customer database **kokhono DMZ te na**.

**Bastion host** = internet facing, khub hardened server.

### IDS vs IPS

- **IDS** = CCTV + alarm. Traffic er **copy** dekhe (out of band), attack dekhle **alert** dey. Detective.
- **IPS** = door er guard. Traffic er **raastay** (inline) boshe, attack **block** kore. Preventive.
- IPS er risk: false positive hole **real customer block**. IDS er risk: shudhu alert dey, attack thamay na.
- **False positive** = attack chara alarm. **False negative** = attack holo, alarm holo na → **beshi dangerous**.
- Detection: **signature** (jana pattern, kom false alarm, zero-day miss) vs **anomaly** (normal theke alada behaviour, notun attack dhore, beshi false alarm).

**Honeypot**: "core-banking-backup" naam er ekta fake server, kono real kaj nei. Keu touch korlei **suspicious**. Hacker er technique shikhte kaje lage. Onek gulo milie **honeynet**.

**SIEM**: firewall, server, VPN shob jaygar log ek jaygay ene **correlate** kore: "VPN e 5 failed login + notun country theke success + boro download" → ekta alert. **SOC** = je team eta 24/7 dekhe.

### VPN — public raastay private pipe

- **Site-to-site**: branch router ↔ head office router, shob shomoy connected.
- **Remote access**: employee basha theke laptop diye office e.

**IPsec:**
- **AH** = transparent sealed envelope: tamper korle bojha jabe, kintu **bhitore porte pare** → integrity + authentication, **encryption nei**.
- **ESP** = opaque sealed envelope: encryption **+** integrity.
- **Transport mode**: shudhu payload protected, original IP header dekha jay → host-to-host.
- **Tunnel mode**: puro original packet ta notun packet er bhitore wrap → gateway-to-gateway (site-to-site).
- **IKE** = key exchange, UDP 500.

**SSL VPN**: browser diye port 443 e → remote user er jonno easy. **PPTP** purono, insecure. **L2TP** nijer encryption nei, tai IPsec er shathe. **WireGuard** modern, fast.

**Split tunnelling**: shudhu office er traffic tunnel e, baki internet shorasori → user er internet traffic office er firewall dekhte pay na (risk).

### Wi-Fi security — timeline story

1. **WEP** (1997): **RC4** + mathro **24-bit IV**. IV khub taratari repeat hoy → hacker packet collect kore **minute er moddhe** key ber kore (Aircrack-ng).
2. **WPA** (2003): taratari firmware patch — **TKIP**. Protti packet e key mix kore, kintu bhitore ekhono RC4. Interim fix.
3. **WPA2** (2004): **AES-CCMP**, standard. Problem: PSK mode e hacker **4-way handshake** capture kore (deauth kore user ke reconnect korate pare), tarpor **offline** e password guess kore. KRACK attack (2017).
4. **WPA3** (2018): **SAE** — protita guess er jonno AP er shathe live kotha bolte hoy → **offline dictionary impossible**. Forward secrecy o ache.

- **Personal (PSK)**: basha r moto, shobai ek password. **Enterprise (802.1X + RADIUS)**: office e protti jon er nijer login.
- **WPS PIN**: 8 digit, kintu duita half alada check hoy → mathro ~11,000 try e bhange. **Disable koro.**
- Hidden SSID ar MAC filtering: shohoje bypass kora jay, weak.
- **802.1X** e 3 role: **supplicant** (laptop), **authenticator** (switch/AP — gatekeeper), **authentication server** (RADIUS — decision nay).

### Tools — pen-test er phase dhore

Ethical hacker bank ke test korche:
1. **Reconnaissance**: Google, whois diye info.
2. **Scanning**: **Nmap** diye open port/service/OS, **Nessus/OpenVAS** diye vulnerability list.
3. **Gaining access**: **Metasploit** (exploit chalay), **Hydra** (online password guess), **sqlmap** (auto SQLi), **Burp Suite / ZAP** (web request intercept).
4. **Maintaining access**: backdoor/RAT.
5. **Covering tracks**: log muche fela. Tarpor **report**.

Pashapashi: **Wireshark** (GUI) / **tcpdump** (CLI) packet capture · **John the Ripper / Hashcat** churi kora hash **offline** crack · **Aircrack-ng** Wi-Fi crack · **Netcat** TCP/UDP er swiss army knife · **Kali Linux** shob tool soho OS.

- **Black box** = kichu jana nei, **white box** = shob jana, **grey box** = kichuta.
- **White hat** ethical, **black hat** criminal, **grey hat** majhamajhi.

---

## 7. Linux / admin security

### SSH key — password chara login

1. Rina laptop e `ssh-keygen` chalalo → **private key** `~/.ssh/id_ed25519` (laptop e-i thakbe, `chmod 600`) ar **public key** `id_ed25519.pub`.
2. Public key server er `~/.ssh/authorized_keys` e rakhlo (`ssh-copy-id user@server`).
3. Login er shomoy server ekta challenge dey, laptop private key diye prove kore. **Private key kokhono network e jay na.**
4. Prothom connect e server er fingerprint client er `~/.ssh/known_hosts` e save hoy. Pore fingerprint bodlale warning → MITM hote pare.

Hardening (`/etc/ssh/sshd_config`): `PermitRootLogin no`, `PasswordAuthentication no`. **fail2ban** koyekbar failed login dekhle IP ban kore.

- `/etc/passwd`: shob user er list, shobai porte pare (program er lage). Tai password hash ekhane na, `x` likha.
- `/etc/shadow`: asol password hash, **shudhu root** porte pare.
- `sudo`: shob shomoy root na hoye, lagle tokhon-i admin power → least privilege + log thake.

---

## 8. Banking & mobile security

**SIM swap story:** hacker fake NID diye operator theke tomar number er **duplicate SIM** tullo. Hotat tomar phone e "No service". Ekhon tomar OTP SMS hacker er phone e jay → taka transfer.
- Defence: **app-based OTP / push** (SMS na), **device binding** (account ekta specific phone e bandha), operator er extra verification.

Onnano mobile risk:
- **Smishing**: fake SMS link.
- **Malicious app / overlay attack**: kharap app bank app er upor fake login screen eke dey.
- **Rooted / jailbroken phone**: OS er sandbox bhanga, tai kharap app onno app er data porte pare → bank app root detect korle chole na.
- **Public Wi-Fi**: MITM.
- **Certificate pinning**: bank app shudhu bank er **nirdishto** certificate accept kore. Hacker phone e fake CA install korleo app MITM dhore fele.

**Card:**
- **Magnetic stripe** = static data, copy (**skim**) kore clone card banano jay.
- **EMV chip** = protita transaction e notun **dynamic cryptogram** → copy kora data porer bar kaj kore na.
- **Tokenization** = Google Pay ashol card number na, ekta **token** rakhe; token leak holeo onno kothao kaj kore na.
- **PCI DSS** = je card data rakhe tar jonno security rule.
- **3-D Secure** = online card payment e extra OTP/verification page.

**ATM attack:** **skimming** (card slot e fake reader + PIN er jonno pinhole camera), shoulder surfing, **cash trapping** (taka beronor mukhe device), **jackpotting** (malware diye ATM theke shob taka ber kora).

**ISO/IEC 27001** = ISMS standard, **ki ki thakte hobe** (certification hoy). **27002** = control gulo **kivabe** korbe tar guideline.

---

## 9. Blockchain & cryptocurrency

**Khata r story:** ekta hishaber khata, kintu **shobar kache ekta kore copy**. Protita page (**block**) er upore **ager page er hash** lekha.
- Keu page 5 change korle page 5 er hash bodlay → page 6 e lekha hash r shathe mile na → shobai dhore fele. Eta-i **immutability**.
- Fake korte hole page 5 er por shob page **abar banate** hobe, baki shobar cheye taratari.

**Proof of Work (mining):** notun page jog korte ekta number (**nonce**) khujte hoy jate hash er shuru te onek gulo zero thake. Onek computing lage → fake kora expensive. Je age pay se reward pay.

**Bitcoin:** **SHA-256**, PoW, ~**10 minute** e ekta block, max **21 million** coin, **Satoshi Nakamoto** (2008 paper, 2009 launch). Transaction sign hoy **ECDSA (secp256k1)** diye, address ashe public key theke.

**Proof of Stake:** computing er bodole nijer coin **stake (jamanot)** rakho; cheat korle stake harao. **Ethereum** 2022 e PoW theke PoS e gelo. Ethereum er special jinish **smart contract** (blockchain e chola program).

**PBFT**: jana-shona node ra vote kore — permissioned network e.
**Public (permissionless)**: je keu join korte pare (Bitcoin). **Private / consortium (permissioned)**: shudhu allowed member (**Hyperledger Fabric**, bank/enterprise).

**51% attack:** keu mot computing power er **50% er beshi** pele recent block abar likhte pare → ek-i coin duibar khoroch (**double spend**).

**Wallet:** **private key = malikana**. Key harale coin chirotore gelo. **Hot wallet** = online (convenient, risky), **cold wallet** = offline (safe).

**Merkle tree:** block er shob transaction jora jora kore hash, tarpor oi hash gulo abar jora kore … shesh e ekta **Merkle root**, ja block header e thake. Puro block download na korei proman kora jay ekta transaction block e ache.

---

Ebar [notes.md](notes.md) er table ar shesh er **Remember / traps** list ta abar poro, tarpor [mcq-01.md](mcq-01.md) – [mcq-04.md](mcq-04.md) dao.
