# Cyber Security and Cryptography: reading guide

This folder covers security for bank and govt IT written exams. The priorities below come from four sources:
- the Bangladesh Bank past written papers: AD (ICT) 2025, Assistant Programmer 2023 and 2019 (see the [written plan](../../Study-Plan/06-BB-Written-Plan.md), section 2a);
- the prelim MCQs in `BB-AD-ICT-2026/98-Question-Bank/`;
- the coverage of the written question sets in the coaching PDFs;
- the 2026 notice, which names cybersecurity, secure programming, data security and fintech.

Every section in every note carries a priority mark:
- **★★★** asked before, or very likely: read first, learn to write it.
- **★★** likely: read once, know the table or the one-line answer.
- **★** only if time: skim.

**Short on time? Read only the ★★★ sections of each note, in the order below.**

## What Bangladesh Bank has actually asked

| Paper | Security question |
|---|---|
| AD (ICT) 2025 | Design a secure bank network with a DMZ and firewalls |
| Assistant Programmer 2023 | Man-in-the-middle attack on Diffie-Hellman; the CIA triad; which OSI layer does end-to-end encryption |
| Assistant Programmer 2019 | Malware protection; a firewall in a LAN diagram |
| Prelim MCQs (Dec 2026) | Digital signature (3 times: authentication, integrity, non-repudiation); WEP; firewall / reverse proxy |

The pattern: **applied questions in a bank setting** (design, scenario, "how would you protect ..."), plus one or two classic theory questions (CIA, Diffie-Hellman).

## Notes and reading order

| # | Note | Main ★★★ items | Time |
|---|---|---|---|
| 1 | [02-security-basics.md](notes/02-security-basics.md) | CIA triad, MFA and its weaknesses | 35 min |
| 2 | [01-secure-network-dmz.md](notes/01-secure-network-dmz.md) | DMZ and two-firewall design (already read) | 10 min revision |
| 3 | [06-network-defence.md](notes/06-network-defence.md) | Firewall types and a LAN diagram, IDS vs IPS, TLS/HTTPS, network segmentation | 45 min |
| 4 | [03-attacks.md](notes/03-attacks.md) | Malware, ransomware response, phishing, DoS/DDoS, MITM, SQL injection, XSS | 60 min |
| 5 | [04-cryptography.md](notes/04-cryptography.md) | Symmetric vs asymmetric, DES/AES, RSA numeric, Diffie-Hellman and its MITM attack, hashing, digital signature, PKI | 75 min |
| 6 | [05-classical-ciphers.md](notes/05-classical-ciphers.md) | Caesar, Vigenère, rail fence (quick marks) | 20 min |

Total for the ★★★ sections: about 4 hours, which fits the morning of the 7-hour day.

## Written practice

- [written/written-01.md](written/written-01.md): 16 exam-style questions (6 scenarios, 4 numeric) with model answers in collapsible blocks. The Q table shows where each concept was seen before (15 of 16 match past or listed question types).

## The ten most likely security questions

1. Design or explain a secure bank network (DMZ, firewalls, segmentation). → 01, 06
2. Diffie-Hellman with numbers, and how a MITM attacker breaks it; the fix. → 04
3. CIA triad with bank examples, and which attack hits which goal. → 02
4. A ransomware or malware scenario: what happened, and the response steps. → 03
5. Digital signature, certificate and PKI: how they work and what they guarantee. → 04
6. Symmetric vs asymmetric; DES vs 3DES vs AES. → 04
7. SQL injection / XSS / CSRF with an example and prevention. → 03
8. Phishing or a fake-call fraud on MFS customers; prevention. → 03
9. Firewall types, IDS vs IPS. → 06
10. RSA with small numbers, or a Caesar / Vigenère / rail fence calculation. → 04, 05

## Related

- [Payment systems](../17-Fintech/notes/01-payment-systems.md), section 9.5: the 2016 Bangladesh Bank SWIFT heist and its lessons.
- [Big data and data security](../17-Fintech/notes/03-big-data-data-security.md), sections 9–14: data at rest and in transit, masking and tokenization, backups, RTO/RPO, incident response, VAPT.
- Older revision notes and MCQs: `BB-AD-ICT-2026/02-Computer-Security/`.
