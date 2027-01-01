# Cryptography (bank IT written-exam focus)

This note explains how data is kept secret and trustworthy: symmetric and asymmetric encryption, DES and AES, RSA and Diffie-Hellman with full small-number examples, the man-in-the-middle attack on Diffie-Hellman (Assistant Programmer 2023 asked this), hash functions, digital signatures, certificates and PKI. All numbers in the examples were checked with a script.

> **Short on time? Read only the ★★★ sections.**
> ★★★ very likely or asked before · ★★ likely · ★ only if time

---

## 1. Basic terms ★★

### What happens

A bank sends "Pay Tk 50,000 to account 1234" from a branch to the head office over the Internet. Anyone on the path could read or change it. **Cryptography** turns the message into a form that only the intended receiver can read, and lets the receiver check that it was not changed and really came from the branch.

| Term | Meaning | Example |
|---|---|---|
| Plaintext | The original readable message | "Pay Tk 50,000" |
| Ciphertext | The scrambled, unreadable form | "x7#Qp9..." |
| Key | A secret value that controls the scrambling | A 128-bit number |
| Encryption | Plaintext + key → ciphertext | Done by the sender |
| Decryption | Ciphertext + key → plaintext | Done by the receiver |
| Cipher | The algorithm that encrypts and decrypts | AES, RSA |
| Cryptanalysis | Breaking a cipher without knowing the key | Brute force, frequency analysis |

**Kerckhoffs's principle:** the algorithm can be public; all the security must lie in the **key**. AES and RSA are published openly, and they are still secure because the keys are secret.

### Key points

- Cryptography supports confidentiality (encryption), integrity (hashing), authentication and non-repudiation (digital signatures).
- Security depends on the key, not on hiding the algorithm.

---

## 2. Symmetric vs asymmetric cryptography ★★★

### What happens

**Symmetric (secret-key) cryptography:** the **same key** encrypts and decrypts. The branch and the head office both hold key K. It is very fast, so it is used for bulk data: files, databases, the traffic of a whole session.

The problem is the **key-distribution problem**: how do the two sides agree on K in the first place, without an attacker seeing it? Sending K over the same network defeats the purpose. And with n people who all need private conversations, you need n(n − 1)/2 keys: 100 branches would need 4,950 keys.

**Asymmetric (public-key) cryptography:** each person has a **key pair**:
- a **public key**, which anyone may know;
- a **private key**, which only the owner holds.

What one key locks, only the other key unlocks.
- To send the head office a secret, encrypt with the **head office's public key**; only its private key can decrypt it.
- To prove who you are, sign with **your private key**; anyone can check with your public key (section 8).

This solves key distribution, because public keys can be shared openly. But it is roughly **100 to 1,000 times slower**, so it is used for small things: exchanging a symmetric key, and signatures.

**In practice both are used together (hybrid encryption):** asymmetric cryptography safely exchanges a random symmetric session key; the symmetric key then encrypts the actual data. HTTPS works this way.

### Key points

| Point | Symmetric | Asymmetric |
|---|---|---|
| Keys | One shared secret key | Public and private key pair |
| Speed | Fast | Slow |
| Key distribution | Hard (the main problem) | Easy: the public key is public |
| Keys for n users | n(n − 1)/2 | 2n (one pair each) |
| Provides | Confidentiality | Confidentiality, key exchange, digital signatures |
| Examples | DES, 3DES, AES, RC4, ChaCha20 | RSA, ECC, Diffie-Hellman, DSA |
| Typical use | Bulk data, disk and database encryption | Key exchange, signatures, certificates |

---

## 3. Block cipher vs stream cipher ★★

### What happens

- A **block cipher** splits the plaintext into fixed-size blocks (64 bits for DES, 128 bits for AES) and encrypts each block as a whole. The last block is **padded** if it is short.
- A **stream cipher** encrypts **one bit or byte at a time**, usually by XOR-ing the plaintext with a long pseudo-random **keystream** generated from the key.

| Point | Block cipher | Stream cipher |
|---|---|---|
| Unit | Fixed block (64 or 128 bits) | Bit or byte |
| Padding | Needed | Not needed |
| Speed, hardware | Slower, more complex | Faster, simple |
| Error spread | One wrong bit can spoil the whole block | Affects only that bit |
| Examples | DES, 3DES, AES | RC4 (now broken), ChaCha20, A5/1 (GSM) |
| Typical use | Files, databases, TLS | Real-time voice and video, mobile links |

Modes of operation decide how blocks are chained: **ECB** (each block alone; identical blocks give identical ciphertext, so it leaks patterns and should not be used), **CBC** (each block is mixed with the previous ciphertext), **CTR** and **GCM** (turn a block cipher into a stream; GCM also checks integrity and is used in TLS).

---

## 4. DES, 3DES and AES ★★★

### What happens

- **DES** (Data Encryption Standard, 1977): a 64-bit block cipher with a **56-bit key** and 16 rounds of a Feistel structure.
- **3DES** (Triple DES): runs DES three times, encrypt–decrypt–encrypt, with two or three keys. This raised the effective strength while reusing DES hardware, but it is three times slower and still has DES's small 64-bit block.
- **AES** (Advanced Encryption Standard, 2001, the Rijndael algorithm): a 128-bit block with a 128, 192 or 256-bit key. The current world standard, used in TLS, Wi-Fi WPA2/WPA3, disk encryption and bank databases.

| Point | DES | 3DES | AES |
|---|---|---|---|
| Block size | 64 bits | 64 bits | **128 bits** |
| Key size | **56 bits** (64 with parity bits) | 112 or 168 bits | **128, 192 or 256 bits** |
| Rounds | 16 | 48 (3 × 16) | 10, 12 or 14 |
| Structure | Feistel network | Three DES passes | Substitution-permutation network |
| Speed | Fast | Slow | Fast (hardware support in CPUs) |
| Status | **Broken** by brute force | Being retired (deprecated) | **Secure, current standard** |

### Why DES falls to brute force

A **brute-force** (exhaustive key search) attack simply tries every key. A 56-bit key has 2⁵⁶ ≈ 7.2 × 10¹⁶ possible values.

- At 10¹² (a trillion) keys per second, trying all of them takes 7.2 × 10¹⁶ / 10¹² ≈ 72,000 seconds, **about 20 hours**; on average the key is found in half that time.
- Special hardware broke DES in under a day as far back as 1998.

AES-128 has 2¹²⁸ ≈ 3.4 × 10³⁸ keys. At the same speed that is about **10¹⁹ years**, far longer than the age of the universe. Each extra key bit **doubles** the work, so 72 more bits means 2⁷² times more work.

### AES round steps (outline only) ★

Each AES round (except the last) applies four steps to a 4 × 4 grid of bytes (the **state**):
1. **SubBytes:** replace each byte using a fixed table (S-box) → confusion.
2. **ShiftRows:** shift row r left by r positions → spreads bytes across columns.
3. **MixColumns:** mix the four bytes of each column → diffusion.
4. **AddRoundKey:** XOR the state with a round key derived from the main key.

The last round skips MixColumns. 10 rounds for a 128-bit key, 12 for 192, 14 for 256.

### Key points

- DES: 56-bit key, 64-bit block, 16 rounds, broken. AES: 128-bit block, 128/192/256-bit key, secure.
- Brute-force effort = 2^(key length); key length is what defeats brute force.

---

## 5. RSA ★★★

### What happens

RSA (Rivest, Shamir, Adleman, 1977) is the best-known asymmetric algorithm. It rests on one fact: **multiplying two large primes is easy, but splitting the product back into those primes (factoring) is extremely hard.**

**Key generation:**
1. Choose two primes **p** and **q**.
2. Compute **n = p × q** (the modulus, part of both keys).
3. Compute **φ(n) = (p − 1)(q − 1)**.
4. Choose **e** with 1 < e < φ(n) and gcd(e, φ(n)) = 1.
5. Find **d** with **e × d ≡ 1 (mod φ(n))**, using the extended Euclidean algorithm.
6. **Public key = (e, n). Private key = (d, n).** Keep p, q and φ(n) secret too.

**Encrypt:** C = M^e mod n. **Decrypt:** M = C^d mod n. (M must be smaller than n.)

### Worked example

**Step 1–3.** p = 13, q = 19.
- n = 13 × 19 = **247**
- φ(n) = 12 × 18 = **216**

**Step 4.** Choose e = **5**. gcd(5, 216) = 1 (216 = 2³ × 3³ has no factor 5), so e is valid.

**Step 5. Find d with 5d ≡ 1 (mod 216) by the extended Euclidean algorithm.**

| Division | Quotient | Remainder |
|---|---|---|
| 216 = 43 × 5 + 1 | 43 | 1 |
| 5 = 5 × 1 + 0 | 5 | 0 |

Work back from the remainder 1: 1 = 216 − 43 × 5. So 5 × (−43) ≡ 1 (mod 216), and d = −43 + 216 = **173**.
Check: 5 × 173 = 865 = 4 × 216 + 1 ✓

**Keys:** public (e, n) = **(5, 247)**; private (d, n) = **(173, 247)**.

**Encrypt M = 42:** C = 42⁵ mod 247. Build up the power by squaring:

| Power | Calculation | Value mod 247 |
|---|---|---|
| 42² | 1764 mod 247 | **35** |
| 42⁴ | 35² = 1225 mod 247 | **237** |
| 42⁵ | 237 × 42 = 9954 mod 247 | **74** |

Ciphertext **C = 74**.

**Decrypt C = 74:** M = 74¹⁷³ mod 247. Write 173 in binary: 173 = 128 + 32 + 8 + 4 + 1. Square repeatedly, then multiply the powers that are needed (**square-and-multiply**):

| Power of 74 | Value mod 247 |
|---|---|
| 74¹ | 74 |
| 74² | 42 |
| 74⁴ | 35 |
| 74⁸ | 237 |
| 74¹⁶ | 100 |
| 74³² | 120 |
| 74⁶⁴ | 74 |
| 74¹²⁸ | 42 |

Multiply the ones for 1, 4, 8, 32 and 128, reducing mod 247 each time:

| Multiply by | Running product mod 247 |
|---|---|
| 74¹ = 74 | 74 |
| 74⁴ = 35 | 74 × 35 = 2590 → **120** |
| 74⁸ = 237 | 120 × 237 = 28440 → **35** |
| 74³² = 120 | 35 × 120 = 4200 → **1** |
| 74¹²⁸ = 42 | 1 × 42 → **42** |

**M = 42**, the original message.

### Why factoring protects RSA

An attacker knows the public key (5, 247). If they could factor 247 into 13 × 19, they could compute φ(n) = 216 and then d = 173, exactly as above. With n = 247 this is trivial. Real RSA uses an n of **2048 or 3072 bits** (over 600 decimal digits); no known method can factor a number that size in any practical time. So RSA is "vulnerable to brute force (factoring)" only if the key is too short, which is why 512-bit and 1024-bit RSA keys are no longer accepted.

### Key points

- n = pq, φ = (p − 1)(q − 1), e coprime to φ, d = e⁻¹ mod φ.
- Public (e, n), private (d, n). C = M^e mod n, M = C^d mod n.
- Security = difficulty of factoring n. Use 2048 bits or more.
- Used for key exchange, digital signatures and certificates, not for bulk data.

---

## 6. Diffie-Hellman key exchange ★★★

### What happens

Diffie-Hellman (1976) lets two people **agree on a shared secret key over a public channel** without ever sending the key. An eavesdropper sees every message but still cannot work out the key. It solves the key-distribution problem of section 2. It does **not** encrypt data by itself; the agreed key is then used with a symmetric cipher such as AES.

**Public values (anyone may know them):** a large prime **p** and a base **g** (a primitive root of p).

1. Alice picks a secret **a** and sends **A = g^a mod p**.
2. Bob picks a secret **b** and sends **B = g^b mod p**.
3. Alice computes **K = B^a mod p**. Bob computes **K = A^b mod p**.

Both equal g^(ab) mod p, so they share the same K. An eavesdropper sees p, g, A and B, but getting a from A (the **discrete logarithm problem**) is infeasible for large p.

### Worked example

Public: **p = 29, g = 2**. Alice's secret **a = 7**; Bob's secret **b = 11**.

| Step | Alice | Public channel | Bob |
|---|---|---|---|
| 1 | A = 2⁷ mod 29 = 128 mod 29 = **12** | A = 12 → | |
| 2 | | ← B = 18 | B = 2¹¹ mod 29 = 2048 mod 29 = **18** |
| 3 | K = 18⁷ mod 29 = **17** | | K = 12¹¹ mod 29 = **17** |

Shared key **K = 17**. The values 7, 11 and 17 never crossed the network.

---

## 7. Man-in-the-middle (MITM) attack on Diffie-Hellman ★★★

### What happens

Basic Diffie-Hellman has no **authentication**: Alice receives "a number from Bob", but nothing proves it really came from Bob. An attacker, Mallory, who sits on the path (for example on a fake Wi-Fi hotspot or a compromised router) can **intercept and replace** the public values, and run a separate key exchange with each side.

**Worked example** (same p = 29, g = 2, a = 7, b = 11). Mallory picks two secrets of her own: **m₁ = 10** (for Alice) and **m₂ = 13** (for Bob).

| Step | What happens | Numbers |
|---|---|---|
| 1 | Alice sends A = 12 to Bob. Mallory **intercepts** it. | A = 12 |
| 2 | Mallory sends Bob her own value, pretending to be Alice | M₂ = 2¹³ mod 29 = **14** |
| 3 | Bob sends B = 18 to Alice. Mallory intercepts it. | B = 18 |
| 4 | Mallory sends Alice her own value, pretending to be Bob | M₁ = 2¹⁰ mod 29 = **9** |
| 5 | Alice computes her "key with Bob" from 9 | 9⁷ mod 29 = **28** |
| 6 | Mallory computes the same key from Alice's A | 12¹⁰ mod 29 = **28** |
| 7 | Bob computes his "key with Alice" from 14 | 14¹¹ mod 29 = **8** |
| 8 | Mallory computes the same key from Bob's B | 18¹³ mod 29 = **8** |

Result:
- Alice and Mallory share key **28**; Bob and Mallory share key **8**. Alice and Bob do **not** share a key at all.
- Alice encrypts with 28. Mallory decrypts, **reads or changes** the message (for example, changes the account number in a payment), re-encrypts with 8 and forwards it to Bob.
- Neither side notices anything wrong.

```
Alice ──(K = 28)── Mallory ──(K = 8)── Bob
        reads, changes, re-encrypts
```

**Why it works:** Diffie-Hellman proves that you share a key with **someone**, not **who** that someone is.

**The fix: authenticated Diffie-Hellman.**
- Each side **digitally signs** its public value (A or B) with its private key, and the other side verifies the signature with a public key that comes from a **certificate** issued by a trusted CA (sections 8 and 9). Mallory cannot forge Bob's signature on 14, so the replacement is detected.
- This is exactly what TLS (HTTPS) does: the server's certificate authenticates its key-exchange values.
- Other measures: pre-shared public keys, comparing a key fingerprint over a separate channel, and station-to-station (STS) protocol.

### Key points

- DH gives a shared key but no authentication → open to MITM.
- The attacker runs two separate exchanges and relays the traffic.
- Fix: sign the DH values and verify them with certificates (authenticated DH, as in TLS).

---

## 8. Hash functions ★★★

### What happens

A **cryptographic hash function** takes input of any length and produces a **fixed-length digest** (a "fingerprint"). Change one character of the input and the digest changes completely. For example, the first 16 hex digits of the SHA-256 digests of two payment messages that differ in one amount:

| Message | SHA-256 (first 16 hex digits) |
|---|---|
| "Tk 5000 to A/C 1234" | a878d396b7a7927b... |
| "Tk 9000 to A/C 1234" | c314f76e6c075f98... |

**Properties a cryptographic hash must have:**
1. **Deterministic:** the same input always gives the same digest.
2. **Fixed output length**, whatever the input size.
3. **One-way (pre-image resistance):** from the digest you cannot find the input.
4. **Second pre-image resistance:** given one input, you cannot find another with the same digest.
5. **Collision resistance:** you cannot find any two inputs with the same digest.
6. **Avalanche effect:** a tiny change in input changes about half the output bits.

| Algorithm | Digest size | Status |
|---|---|---|
| MD5 | 128 bits | Broken (collisions found); only for non-security checksums |
| SHA-1 | 160 bits | Broken (collision shown in 2017); retired |
| SHA-256 (SHA-2 family) | 256 bits | Secure, widely used (TLS, Bitcoin, signatures) |
| SHA-3 | 224–512 bits | Secure, newer design |

### Hashing vs encryption

| Point | Hashing | Encryption |
|---|---|---|
| Direction | One-way: cannot be reversed | Two-way: decrypt with the key |
| Key | No key (HMAC adds one) | Needs a key |
| Output length | Fixed | About the same as the input |
| Purpose | **Integrity**: detect changes; store passwords | **Confidentiality**: hide the content |
| Examples | SHA-256, MD5 | AES, RSA |

### Storing passwords with a salt

A bank must never store customer passwords in plaintext, and not even as plain hashes, because attackers keep huge precomputed tables of hashes of common passwords (**rainbow tables**), and two users with the same password would have the same hash.

The correct method:
1. Generate a random **salt** (for example 16 bytes) for each user.
2. Store **salt** and **hash(salt + password)**, using a deliberately **slow** password hash such as **bcrypt, scrypt, Argon2 or PBKDF2**.
3. At login, take the stored salt, hash (salt + typed password) and compare.

The salt makes every hash unique, so rainbow tables are useless; the slowness makes each guess expensive for an attacker.

### Key points

- Hash = fixed-length, one-way fingerprint → integrity.
- MD5 128, SHA-1 160, SHA-256 256 bits. MD5 and SHA-1 are broken.
- Passwords: salt + slow hash (bcrypt/Argon2), never plaintext.

---

## 9. Digital signature ★★★

### What happens

A handwritten signature shows who approved a paper. A **digital signature** does the same for electronic data, and also proves the data was not changed after signing.

**Signing (by the sender, for example a branch sending a payment file):**
1. Compute the **hash** of the message.
2. **Encrypt the hash with the sender's private key.** This encrypted hash is the signature.
3. Send the message together with the signature.

**Verifying (by the receiver, for example the head office):**
1. Decrypt the signature with the **sender's public key** → hash H1.
2. Hash the received message itself → hash H2.
3. If **H1 = H2**, the signature is valid: the message is unchanged and came from the holder of the private key.

```
SENDER                                          RECEIVER
message ──► hash ──► H ──► encrypt with        message ──► hash ──► H2
                           SENDER'S PRIVATE key               │
                                  │                           │ compare
                                  ▼                           │
                              signature ──► decrypt with ──► H1
                                            SENDER'S PUBLIC key
            H1 = H2 → valid (authentic and unchanged)
```

The hash is signed instead of the whole message because it is short, and RSA is slow on large data.

**What a digital signature gives (the answer to a common MCQ and short question):**

| Service | Why |
|---|---|
| **Authentication** | Only the sender has the private key, so only the sender could have made the signature |
| **Integrity** | Any change to the message changes its hash, so H1 ≠ H2 |
| **Non-repudiation** | The sender cannot later deny signing, because no one else holds the private key |

It does **not** give confidentiality: the message itself travels in plaintext unless it is also encrypted.

Algorithms: RSA signatures, DSA, ECDSA.

---

## 10. Digital certificate, CA and PKI ★★★

### What happens

A signature is verified with the sender's public key. But how does the receiver know that a public key really belongs to "Sonali Bank" and not to an attacker pretending to be it? That is the job of a **digital certificate**.

A **digital certificate** (standard format **X.509**) is an electronic document that **binds a public key to an identity**, signed by a trusted **Certificate Authority (CA)**. It contains:
- the owner's name (for example the bank's domain name);
- the owner's **public key**;
- the issuing CA's name;
- validity dates (from, to) and a serial number;
- the **CA's digital signature** over all of the above.

**Role of the CA:**
1. Checks the applicant's identity (domain ownership, company documents).
2. Issues the certificate and signs it with the CA's private key.
3. **Revokes** certificates that are compromised or no longer valid, and publishes the revocation status (CRL, or online via OCSP).

**Chain of trust:** browsers and operating systems ship with a list of trusted **root CAs**. A root CA signs an **intermediate CA**, and the intermediate signs the bank's certificate. The browser checks each signature up the chain until it reaches a root it already trusts.

```
Root CA (pre-installed, trusted)
   └── signs ──► Intermediate CA certificate
                    └── signs ──► www.examplebank.com certificate (bank's public key)
```

**PKI (Public Key Infrastructure)** is the whole system that makes this work: CAs, **registration authorities** (RAs, which verify identities for the CA), certificates, the policies, the revocation lists and the directories. In Bangladesh, the **Controller of Certifying Authorities (CCA)** licenses the CAs that issue certificates under the ICT Act.

**How a customer checks a banking website:** the address starts with **https://**, the browser shows the padlock with no warning, the certificate is issued to the bank's exact domain, and it is within its validity dates.

### Digital signature vs digital certificate

| Point | Digital signature | Digital certificate |
|---|---|---|
| What it is | A value computed over a message with the sender's private key | A document binding a public key to an identity |
| Created by | The sender | A Certificate Authority |
| Proves | This message came from the key holder and is unchanged | This public key belongs to this person or organisation |
| Used for | Signing documents, payment files, emails, code | Giving out trustworthy public keys (HTTPS, email, signing) |
| Relation | Verified using the public key **from** a certificate | Itself protected by the **CA's** digital signature |

### Key points

- Certificate = identity + public key + CA signature (X.509).
- CA verifies, issues, revokes. Chain: root → intermediate → site.
- PKI = CAs + RAs + certificates + revocation + policies.

---

## 11. How it all combines in TLS (HTTPS) ★★

When a customer opens internet banking:
1. The server sends its **certificate**; the browser checks it against the chain of trust (section 10).
2. Browser and server run an **authenticated key exchange** (Diffie-Hellman, signed by the server's private key), which blocks the MITM attack of section 7.
3. Both sides derive a **symmetric session key** and encrypt all traffic with **AES-GCM** (fast, with integrity).
4. **Hashes / MACs** protect each record against tampering.

So one HTTPS connection uses all four tools: certificates, asymmetric crypto, symmetric crypto and hashing. The handshake in detail, VPNs, SSH and firewalls are in `06-network-defence.md`.

---

## 12. How to write the answer in the exam

1. **Definition** in one or two lines.
2. **A diagram or table**: the symmetric vs asymmetric table, the signature flow, the MITM table.
3. **Numbers** when asked (RSA, Diffie-Hellman): write the formula, then each step on its own line, then **check** the result (decrypt back, or both sides get the same key).
4. **A bank example**: payment files, internet banking, password storage.
5. **Closing line** on the weakness or the fix: "Therefore DH must be authenticated with certificates."

---

## Revision sheet

- Symmetric = one shared key, fast, key-distribution problem. Asymmetric = key pair, slow, solves distribution. Real systems: hybrid.
- Block (64/128-bit blocks, padding) vs stream (bit/byte, keystream XOR).
- DES 56-bit key, 64-bit block, 16 rounds, broken (2⁵⁶). 3DES 112/168-bit, slow. AES 128-bit block, 128/192/256-bit key, 10/12/14 rounds.
- RSA: n = pq, φ = (p−1)(q−1), ed ≡ 1 mod φ; C = M^e mod n, M = C^d mod n; security = factoring.
- DH: A = g^a, B = g^b, K = g^(ab) mod p; security = discrete log; **no authentication → MITM**; fix = sign with certificates.
- Hash: fixed length, one-way, collision-resistant; MD5 128, SHA-1 160, SHA-256 256. Passwords: salt + bcrypt/Argon2.
- Signature: hash → encrypt with **sender's private key**; verify with **sender's public key**. Gives authentication, integrity, non-repudiation (not confidentiality).
- Certificate: identity + public key + CA signature; chain of trust; PKI = CA + RA + CRL/OCSP + policies.

## Practice problems

1. RSA with p = 5, q = 11, e = 3: find n, φ(n) and d. Encrypt M = 9 and decrypt the result.
2. Diffie-Hellman with p = 23, g = 5, Alice's secret a = 6, Bob's secret b = 15: find A, B and the shared key.
3. In problem 2, explain in a table how an attacker could sit between Alice and Bob. What single change to the protocol stops this?
4. A bank stores SHA-256 hashes of customer passwords without a salt. Give two attacks this allows and the correct storage method.
5. A branch sends a signed payment file. An attacker changes one amount in transit. Explain step by step how the head office detects it.
6. Differentiate a digital signature and a digital certificate in five points.
7. Why is DES considered insecure today while AES-128 is not? Support your answer with the number of keys.

<details>
<summary>Answers</summary>

**1.** n = 55, φ = 4 × 10 = 40. gcd(3, 40) = 1. 40 = 13 × 3 + 1 → 1 = 40 − 13 × 3 → d = −13 + 40 = **27**; check 3 × 27 = 81 = 2 × 40 + 1 ✓.
Encrypt: 9³ = 729 = 13 × 55 + 14 → **C = 14**. Decrypt: 14²⁷ mod 55 = **9** ✓ (square-and-multiply: 27 = 16 + 8 + 2 + 1).

**2.** A = 5⁶ mod 23 = 15625 mod 23 = **8**. B = 5¹⁵ mod 23 = **19**. Alice: K = 19⁶ mod 23 = **2**. Bob: K = 8¹⁵ mod 23 = **2**. Shared key **2**.

**3.** The attacker intercepts A = 8 and B = 19 and replaces each with g^m for her own secrets, then shares one key with Alice and another with Bob, decrypting and re-encrypting everything in between (same table shape as section 7). The fix: **authenticate** the exchanged values: each side signs its value with its private key, and the other verifies it with a public key from a CA-issued certificate.

**4.** Attacks: (a) **rainbow-table / precomputed dictionary** lookup reverses common passwords instantly; (b) users with the **same password have the same hash**, so cracking one cracks all; also SHA-256 is fast, so brute-force guessing is cheap. Correct method: a unique random **salt** per user, and a slow password hash (**bcrypt, scrypt, Argon2 or PBKDF2**); store salt + hash.

**5.** The branch hashed the original file and encrypted the hash with its private key (the signature). The head office decrypts the signature with the branch's public key → H1 (hash of the original). It hashes the file it received → H2 (hash of the changed file). Because one amount changed, H2 ≠ H1, so the signature fails and the file is rejected. The attacker cannot make a new valid signature without the branch's private key.

**6.** See the table in section 10: what it is, who creates it, what it proves, what it is used for, and how each relates to the other.

**7.** DES has a 56-bit key: 2⁵⁶ ≈ 7.2 × 10¹⁶ keys, which modern hardware can search in hours. AES-128 has 2¹²⁸ ≈ 3.4 × 10³⁸ keys: 2⁷² ≈ 4.7 × 10²¹ times more, which would take about 10¹⁹ years at a trillion keys per second. DES's 64-bit block is also small for large data volumes.

</details>
