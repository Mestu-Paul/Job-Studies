# Data Communication — Notes

## What recent exams ask

- Transmission modes: simplex / half-duplex / full-duplex, with everyday examples (phone call, walkie-talkie, TV broadcast).
- Guided vs unguided media: twisted pair, coaxial (CCTV, cable TV), optical fibre; radio, microwave, infrared, satellite.
- Why twisting and shielding reduce interference; why fibre is immune to EMI.
- Fibre attenuation calculations in dB (output power after N km at x dB/km); dB ↔ dBm conversions.
- Analog vs digital signals, frequency/period, bandwidth of a composite signal.
- Channel capacity: Nyquist (noiseless) and Shannon (noisy) calculations; bit rate vs baud rate.
- Digitisation: sampling theorem, PCM bit rate, quantization levels and noise.
- Line coding (NRZ, Manchester), modulation (AM/FM/PM, ASK/FSK/PSK/QAM), multiplexing (FDM, TDM, WDM, CDM).
- Switching (circuit, packet, message).
- Error control: parity, checksum, CRC, Hamming distance, Hamming code redundant bits.
- Wireless: mobile generations (2G GSM → 5G), Wi-Fi, Bluetooth, NFC.
- Character codes: ASCII values, bits needed to encode a piece of text.

---

## 1. Transmission modes

| Mode | Direction | Example |
|---|---|---|
| Simplex | One way only | TV/radio broadcast, keyboard → CPU, monitor output |
| Half-duplex | Both ways, one at a time | Walkie-talkie, CB radio, classic hub Ethernet |
| Full-duplex | Both ways simultaneously | Telephone / mobile call, video call, switched Ethernet |

Remember: "push to talk" = half-duplex. A phone call = full-duplex.

## 2. Transmission media

### Guided (wired)

| Medium | Key facts | Typical use |
|---|---|---|
| UTP (unshielded twisted pair) | Pairs twisted to cancel crosstalk/EMI; RJ-45 connector; 100 m Ethernet segment | LAN (Cat5e, Cat6, Cat6a) |
| STP (shielded twisted pair) | Twisting + metal foil/braid shield blocks external EMI | Noisy industrial areas |
| Coaxial | Central conductor, insulator, braided shield, jacket; BNC / F connector; 75 Ω (TV, CCTV), 50 Ω (old Ethernet, radio) | Cable TV (RG-6), analog CCTV (RG-59), 10Base2 (RG-58) |
| Optical fibre | Light by **total internal reflection**; core index **higher** than cladding; immune to EMI; lowest attenuation; hard to tap | Backbones, long haul, undersea |

| Twisted-pair category | Bandwidth | Typical speed |
|---|---|---|
| Cat5e | 100 MHz | 1 Gbps |
| Cat6 | 250 MHz | 1 Gbps (10 Gbps up to ~55 m) |
| Cat6a | 500 MHz | 10 Gbps up to 100 m |

| Fibre type | Core | Notes |
|---|---|---|
| Multimode step-index | 50–100 µm | Highest modal dispersion, shortest reach |
| Multimode graded-index | 50 / 62.5 µm | Less dispersion than step-index |
| Single-mode | ~8–10 µm | One mode, laser source, longest distance, highest bandwidth |

Fibre windows: 850 nm, 1310 nm, 1550 nm (lowest loss, ≈ 0.2 dB/km).

- **Twisting** → cancels induced noise and **crosstalk** between pairs.
- **Shielding** → a metal barrier that blocks external EMI (and stops the cable radiating).

### Unguided (wireless)

| Type | Range (Forouzan) | Propagation | Use |
|---|---|---|---|
| Radio waves | 3 kHz – 1 GHz | Omnidirectional, penetrates walls | AM/FM radio, TV, paging |
| Microwaves | 1 – 300 GHz | Unidirectional, line of sight | Point-to-point links, cellular, satellite |
| Infrared | 300 GHz – 400 THz | Short range, cannot pass walls | TV remote, IrDA |

Satellite: geostationary orbit ≈ **35,786 km** above the equator; one-way (up + down) delay ≈ 0.25 s; 3 GEO satellites can cover almost the whole globe.

## 3. Signals

| Term | Formula / fact |
|---|---|
| Period | T = 1/f (50 Hz → 0.02 s) |
| Wavelength | λ = c / f (propagation speed / frequency) |
| Bandwidth (composite signal) | f_max − f_min (in Hz) |
| Analog | Infinite values in a range (voice, sine wave) |
| Digital | Finite set of discrete values (e.g. 0/1) |
| Periodic digital signal | Has infinite bandwidth in theory; transmitted approximately |

### Impairments

| Impairment | Cause |
|---|---|
| Attenuation | Loss of energy over distance → fix with amplifier/repeater |
| Distortion | Frequency components travel at different speeds and arrive out of phase |
| Noise | Thermal, induced, crosstalk, impulse |

## 4. Decibels

- dB = 10 log₁₀(P₂ / P₁) (power). For voltage: 20 log₁₀(V₂ / V₁).
- dBm = 10 log₁₀(P / 1 mW). 0 dBm = 1 mW, 10 dBm = 10 mW, 20 dBm = 100 mW, 30 dBm = 1 W.
- +3 dB ≈ ×2, −3 dB ≈ ÷2 (half power), +10 dB = ×10, −10 dB = ÷10, −20 dB = ÷100.
- Gains and losses in cascade are **added** in dB.
- Fibre: total loss (dB) = attenuation (dB/km) × length (km). P_out = P_in × 10^(−loss/10).
  - Example: 5 mW in, 0.25 dB/km, 40 km → 10 dB loss → 0.5 mW out.

## 5. Bit rate, baud rate, capacity

| Item | Formula |
|---|---|
| Bits per signal element | r = log₂ L (L = number of levels) |
| Bit rate | N = baud × r |
| Baud (signal rate) | Signal elements (symbols) per second |
| Nyquist (noiseless) | C = 2 × B × log₂ L |
| Shannon (noisy) | C = B × log₂(1 + SNR) — SNR as a ratio, not dB |
| SNR in dB | SNR_dB = 10 log₁₀ SNR (30 dB → 1000) |

- Shannon gives the upper limit; Nyquist tells you how many levels you need to approach it.
- Doubling L does **not** double Nyquist capacity: it adds one bit per symbol.
- Trap: convert SNR from dB before using Shannon.
- Example: B = 2 MHz, SNR = 255 → 2 × log₂256 = 16 Mbps.

## 6. Digitisation (PCM)

| Step | Notes |
|---|---|
| Sampling | Nyquist theorem: f_s ≥ 2 × f_max |
| Quantization | L = 2ⁿ levels for n bits/sample; error = difference between actual and quantized value |
| Encoding | Bit rate = f_s × n |

- Telephone voice: f_max 4 kHz → 8000 samples/s × 8 bits = **64 kbps** (DS0).
- More bits per sample → more levels → less quantization noise (SNR_dB ≈ 6.02n + 1.76).
- Delta modulation: 1 bit per sample (up/down).

## 7. Line coding

| Scheme | Rule | Notes |
|---|---|---|
| Unipolar NRZ | 1 = +V, 0 = 0 V | DC component, no sync |
| NRZ-L | Level depends on bit | Long runs → loss of sync |
| NRZ-I | Invert on 1, no change on 0 | Long 0 runs still a problem |
| RZ | Returns to zero mid-bit | 3 levels, more bandwidth |
| Manchester | Transition in the middle of every bit | Self-clocking, no DC; baud = 2 × bit rate; used in 10 Mbps Ethernet |
| Differential Manchester | Mid-bit transition always; transition at start = 0 | Token Ring |
| AMI (bipolar) | 0 = 0 V, 1s alternate +V/−V | No DC |
| Block coding | 4B/5B, 8B/10B | Adds redundancy for sync |

Trap: Manchester polarity differs by source. IEEE 802.3: 0 = high→low, 1 = low→high (G. E. Thomas uses the opposite). Exams usually ask only "self-synchronising, mid-bit transition".

## 8. Modulation

| Analog data on analog carrier | Changes |
|---|---|
| AM | Amplitude (bandwidth = 2B) |
| FM | Frequency (bandwidth ≈ 2(1+β)B, Carson) |
| PM | Phase |

| Digital data on analog carrier | Changes | Bits/symbol |
|---|---|---|
| ASK | Amplitude | Most noise-sensitive |
| FSK | Frequency | |
| BPSK / QPSK / 8-PSK | Phase | 1 / 2 / 3 |
| 16-QAM / 64-QAM / 256-QAM | Amplitude + phase | 4 / 6 / 8 |

Remember: bit rate = baud × log₂(constellation points). 16-QAM at 1000 baud = 4000 bps.

## 9. Multiplexing

| Type | Idea | Use |
|---|---|---|
| FDM | Each channel gets its own frequency band (guard bands) | Radio/TV broadcast, old telephone trunks |
| WDM | FDM with light wavelengths | Optical fibre |
| Synchronous TDM | Each source gets a fixed **time slot** every frame (slot wasted if idle) | T1/E1 |
| Statistical TDM | Slots given on demand; needs address in slot | Packet links |
| CDM / CDMA | All transmit at the same time on the same band; separated by orthogonal codes | 3G (WCDMA), IS-95 |
| OFDM / OFDMA | Many orthogonal subcarriers | Wi-Fi, 4G LTE, 5G |

Synchronous TDM link rate = n × each source rate (plus framing overhead).

## 10. Switching

| Type | Notes |
|---|---|
| Circuit switching | Dedicated path set up first (setup → transfer → teardown); PSTN telephone |
| Packet switching (datagram) | Packets routed independently, may arrive out of order; Internet (IP) |
| Packet switching (virtual circuit) | Path set up, packets follow it; ATM, Frame Relay |
| Message switching | Whole message stored and forwarded |

## 11. Error detection and correction

| Method | Facts |
|---|---|
| Single parity | Even parity: total number of 1s (data + parity) even. Detects any **odd** number of bit errors, misses even counts |
| 2-D parity | Row + column parity; detects more, can locate a single error |
| Checksum (Internet) | 16-bit **one's complement** sum, then complemented |
| CRC | **Modulo-2 (XOR) polynomial division**; generator of degree r → append r zeros; detects all burst errors of length ≤ r |
| Hamming distance | Number of differing bit positions (XOR, count 1s) |
| Detect s errors | d_min ≥ s + 1 |
| Correct t errors | d_min ≥ 2t + 1 |
| Hamming code | Redundant bits r: 2ʳ ≥ m + r + 1; parity bits at positions 1, 2, 4, 8 … |

- 4 data bits → r = 3 (7,4); 7 data bits → r = 4 (11,7); 8 data bits → r = 4 (12,8).
- ARQ = detect and retransmit; FEC = correct at receiver without retransmission.

## 12. Wireless and mobile

| Generation | Technology | Notes |
|---|---|---|
| 1G | AMPS | Analog voice |
| 2G | **GSM** (FDMA + TDMA), IS-95 CDMA | Digital voice, SMS |
| 2.5G / 2.75G | GPRS / EDGE | Packet data |
| 3G | UMTS (WCDMA), CDMA2000, HSPA | Mobile broadband, CDMA based |
| 4G | **LTE**, LTE-Advanced | All-IP, OFDMA |
| 5G | NR | mmWave bands, very low latency, massive IoT |

| Technology | Standard | Band / range |
|---|---|---|
| Wi-Fi | IEEE 802.11 (a/b/g/n/ac/ax) | 2.4 GHz and 5 GHz (Wi-Fi 6E adds 6 GHz) |
| Bluetooth | IEEE 802.15.1 (original) | 2.4 GHz ISM, ~10 m; piconet = 1 master + up to 7 active slaves |
| Zigbee | IEEE 802.15.4 | Low power IoT |
| WiMAX | IEEE 802.16 | Metropolitan area |
| NFC | ISO/IEC 14443 / 18092 | 13.56 MHz, about 4 cm (≤ 10 cm) — contactless cards, mobile payments |
| Ethernet (wired, for contrast) | IEEE 802.3 | |

## 13. Character codes

| Code | Bits | Notes |
|---|---|---|
| ASCII | 7 (128 chars) | Extended ASCII = 8 bits (256) |
| EBCDIC | 8 | IBM mainframes |
| Unicode / UTF-8 | 1–4 bytes per char (UTF-8) | UTF-16: 2 or 4 bytes |

| Char | Decimal | Hex |
|---|---|---|
| Space | 32 | 20 |
| '0' | 48 | 30 |
| 'A' | 65 | 41 |
| 'a' | 97 | 61 |

- Lowercase = uppercase + 32 (bit 5 set).
- Bits to send text = number of characters × bits per character (count spaces too).

## Quick traps

- Phone call = full-duplex, not half.
- Attenuation in dB adds linearly with distance; power falls by a factor of 10 every 10 dB.
- Shannon uses SNR as a ratio; convert from dB first.
- Minimum (Nyquist) sampling rate = 2 × the highest frequency in the signal.
- Manchester needs twice the baud of NRZ for the same bit rate.
- Single parity cannot detect an even number of flipped bits.
- WDM is used on fibre; CDM separates users by code, not time or frequency.
