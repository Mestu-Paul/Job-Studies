# Computer Security — MCQ Set 02: Cryptography, hashing, digital signatures, PKI & TLS

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** What is the block size of AES?
- a) 64 bits
- b) 128 bits
- c) 192 bits
- d) 256 bits

**2.** The effective key length of DES is:
- a) 56 bits
- b) 64 bits
- c) 112 bits
- d) 128 bits

**3.** Which of the following is an asymmetric (public-key) algorithm?
- a) AES
- b) 3DES
- c) Blowfish
- d) RSA

**4.** A group of 20 users wants every pair to communicate privately. How many individual keys are needed in total with symmetric cryptography (one secret key per pair) and with asymmetric cryptography (one key pair per user, counting each public and private key separately), respectively?
- a) 40 and 190
- b) 190 and 40
- c) 380 and 20
- d) 380 and 40

**5.** Alice wants to send a message that only Bob can read, using public-key encryption. Alice encrypts the message with:
- a) Alice's private key
- b) Alice's public key
- c) Bob's public key
- d) Bob's private key

**6.** Bob receives a message digitally signed by Alice. To verify the signature, Bob uses:
- a) Alice's public key
- b) Alice's private key
- c) Bob's private key
- d) Bob's public key

**7.** Plain (unauthenticated) Diffie-Hellman key exchange is vulnerable to which attack?
- a) Rainbow table attack
- b) Man-in-the-middle attack
- c) SQL injection
- d) Hash collision attack

**8.** A download page shows the file's SHA-256 checksum in hexadecimal. How many hex characters long is it?
- a) 32
- b) 40
- c) 64
- d) 128

**9.** The output size of MD5 is:
- a) 160 bits
- b) 256 bits
- c) 128 bits
- d) 512 bits

**10.** The main purpose of adding a unique random salt to each password before hashing is to:
- a) Make hashing faster
- b) Defeat precomputed rainbow tables and make identical passwords produce different hashes
- c) Allow the hash to be decrypted when the user forgets the password
- d) Encrypt the password with AES

**11.** Which is the best choice for storing user passwords in a banking application's database?
- a) MD5 hash
- b) A single round of SHA-256
- c) AES-256 encryption with the key stored on the same server
- d) Argon2 or bcrypt with a per-user salt

**12.** Which item is NOT contained in an X.509 digital certificate?
- a) Subject's public key
- b) Issuer (CA) signature
- c) Validity period
- d) Subject's private key

**13.** In a PKI, which entity verifies the identity of a certificate applicant before the CA issues the certificate?
- a) CRL
- b) OCSP responder
- c) Registration Authority (RA)
- d) Root certificate store

**14.** Which protocol lets a browser check in real time whether a particular certificate has been revoked?
- a) CSR
- b) OCSP
- c) PKCS#12
- d) SNMP

**15.** HTTPS is:
- a) HTTP over SSH on port 22
- b) HTTP over IPsec on port 500
- c) HTTP with Base64 encoding on port 80
- d) HTTP over TLS on port 443

**16.** Which standard provides end-to-end email encryption and signing using X.509 certificates issued by a Certificate Authority?
- a) PGP
- b) S/MIME
- c) STARTTLS
- d) SPF

**17.** Which block cipher mode leaks patterns because identical plaintext blocks always produce identical ciphertext blocks?
- a) CBC
- b) CTR
- c) GCM
- d) ECB

**18.** In RSA, p = 5, q = 11 and the public exponent e = 3. What is the private exponent d?
- a) 13
- b) 27
- c) 17
- d) 23

**19.** In RSA with n = 33 and e = 3, what is the ciphertext for plaintext m = 4?
- a) 31
- b) 12
- c) 64
- d) 4

**20.** Using a Caesar cipher with a shift of 3, the plaintext "BANK" becomes:
- a) EDQN
- b) DCPM
- c) YXKH
- d) EDPN

**21.** The security of RSA is based on the difficulty of:
- a) Factoring the product of two large primes
- b) Computing discrete logarithms in a finite field
- c) Finding hash collisions
- d) Reversing a substitution table

**22.** Why is ECC often preferred over RSA on smart cards and mobile devices?
- a) ECC is a symmetric algorithm and therefore faster
- b) ECC does not need a private key
- c) ECC gives equivalent security with much smaller keys
- d) ECC cannot be used for digital signatures

**23.** TLS uses asymmetric cryptography during the handshake but a symmetric cipher such as AES for the actual data because:
- a) Symmetric encryption is much faster for bulk data
- b) Asymmetric algorithms cannot encrypt anything
- c) Symmetric encryption provides non-repudiation
- d) HTTP requires symmetric keys

**24.** Perfect forward secrecy in TLS is achieved by:
- a) Using RSA key transport
- b) Using a longer certificate validity period
- c) Using MD5 for message integrity
- d) Using ephemeral Diffie-Hellman (DHE/ECDHE) for key exchange

**25.** Which of the following is a stream cipher?
- a) AES
- b) DES
- c) RC4
- d) Blowfish

**26.** Hiding a secret message inside the pixel data of an ordinary-looking image is called:
- a) Cryptanalysis
- b) Hashing
- c) Steganography
- d) Tokenization

**27.** HMAC-SHA256 attached to a message provides:
- a) Confidentiality only
- b) Non-repudiation
- c) Availability
- d) Integrity and authenticity, but not non-repudiation

**28.** A web server's configuration shows:

```
SSLProtocol  SSLv3  TLSv1.0  TLSv1.2  TLSv1.3
```

Which protocol versions should be disabled?
- a) SSLv3 and TLSv1.0
- b) TLSv1.2 and TLSv1.3
- c) Only TLSv1.3
- d) None; all four are considered secure

**29.** A root CA certificate stored in a browser's trust store is:
- a) Signed by an intermediate CA
- b) Self-signed
- c) Signed by the website owner
- d) Unsigned

**30.** Changing a single bit of input to SHA-256 changes roughly half of the output bits. This property is called the:
- a) Collision property
- b) Pre-image property
- c) Avalanche effect
- d) Salting effect

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | b | AES block is always 128 bits; only the key varies (128/192/256) |
| 2 | a | 64-bit key, 8 bits are parity → 56 effective |
| 3 | d | RSA is public-key; the others are symmetric block ciphers |
| 4 | b | Symmetric: n(n−1)/2 = 20×19/2 = 190; asymmetric: 20 key pairs = 2n = 40 keys. 380 = n(n−1) double-counts each pair |
| 5 | c | Encrypt with the receiver's public key; only Bob's private key decrypts |
| 6 | a | Signed with Alice's private key → verified with Alice's public key |
| 7 | b | DH agrees a key but authenticates no one; an attacker can run two separate exchanges. Fix: sign/certify the DH values |
| 8 | c | 256 bits ÷ 4 bits per hex digit = 64 |
| 9 | c | MD5 = 128 bits; SHA-1 = 160; SHA-256 = 256 |
| 10 | b | Unique salt makes precomputed tables useless and hides identical passwords |
| 11 | d | Slow, salted, adaptive password hashing; fast hashes are GPU-crackable and encryption is reversible |
| 12 | d | The private key never leaves its owner; a certificate holds only the public key |
| 13 | c | RA does identity verification; the CA signs |
| 14 | b | OCSP = Online Certificate Status Protocol; CRL is a downloaded list (not offered) |
| 15 | d | HTTPS = HTTP + TLS, default port 443 |
| 16 | b | S/MIME uses CA-issued X.509 certificates; PGP uses a web of trust; STARTTLS protects only hop by hop |
| 17 | d | ECB encrypts each block independently → identical blocks give identical output |
| 18 | b | n = 55, φ = 4×10 = 40; need 3d ≡ 1 (mod 40) → d = 27 (3×27 = 81 = 2×40 + 1) |
| 19 | a | c = 4³ mod 33 = 64 mod 33 = 31 |
| 20 | a | B→E, A→D, N→Q, K→N |
| 21 | a | RSA = integer factorisation; DH/DSA = discrete log |
| 22 | c | 256-bit ECC ≈ 3072-bit RSA security → less CPU, memory, power |
| 23 | a | Asymmetric is ~1000× slower; used only to agree/authenticate the session key |
| 24 | d | Ephemeral keys are discarded after the session, so a later server-key theft can't decrypt recorded traffic |
| 25 | c | RC4 is a stream cipher (used in WEP); the rest are block ciphers |
| 26 | c | Steganography hides the existence of the message |
| 27 | d | Shared key → either party could have made the tag, so no non-repudiation; no encryption either |
| 28 | a | SSLv3 (POODLE) and TLS 1.0/1.1 are deprecated; keep TLS 1.2 and 1.3 |
| 29 | b | Root CA is the trust anchor and signs its own certificate |
| 30 | c | Avalanche effect: small input change → large unpredictable output change |

</details>
