# Data Communication — MCQ Set 02: Digitisation, coding, modulation, multiplexing, error control & wireless

> 30 questions · ~15 minutes · write your answers on the line at the bottom, then open the key.

**1.** The multiplexing technique that gives each source a fixed time slot in every frame is:
- a) FDM
- b) WDM
- c) TDM
- d) CDM

**2.** Wavelength Division Multiplexing (WDM) is used mainly on:
- a) Optical fibre
- b) Twisted-pair cable
- c) Coaxial cable
- d) Infrared links

**3.** In which multiplexing technique do all users transmit at the same time over the same frequency band, separated by unique codes?
- a) FDM
- b) Synchronous TDM
- c) WDM
- d) CDM

**4.** In FSK, which property of the carrier is changed to represent data?
- a) Amplitude
- b) Frequency
- c) Phase
- d) Both amplitude and phase

**5.** QAM represents data by changing the carrier's:
- a) Amplitude and frequency
- b) Frequency and phase
- c) Amplitude and phase
- d) Phase only

**6.** Bluetooth operates in which unlicensed band?
- a) 900 MHz
- b) 5.8 GHz
- c) 60 GHz
- d) 2.4 GHz

**7.** NFC, used for tap-to-pay cards and phones, typically works over a distance of about:
- a) 4–10 cm
- b) 10 m
- c) 100 m
- d) 1 km

**8.** Which pairing of mobile generation and technology is correct?
- a) 1G – LTE
- b) 2G – GSM
- c) 3G – AMPS
- d) 4G – GPRS

**9.** Standard ASCII is a code of how many bits, representing 128 characters?
- a) 7
- b) 8
- c) 16
- d) 32

**10.** The ASCII value of the capital letter 'A' in decimal is:
- a) 97
- b) 48
- c) 65
- d) 32

**11.** The traditional PSTN telephone network sets up a dedicated path before the call begins. This is:
- a) Packet switching
- b) Message switching
- c) Datagram switching
- d) Circuit switching

**12.** Wi-Fi wireless LANs are based on which IEEE standard family?
- a) 802.3
- b) 802.11
- c) 802.15.4
- d) 802.16

**13.** The main advantage of Manchester encoding over NRZ is:
- a) Self-synchronisation through a transition in the middle of every bit
- b) It needs less bandwidth
- c) It corrects errors
- d) It sends two bits per signal element

**14.** A single even-parity bit can detect:
- a) All burst errors
- b) Any two-bit error
- c) The exact position of a single-bit error
- d) Any odd number of bit errors

**15.** A code must be able to correct up to 2 bit errors in each codeword. Its minimum Hamming distance must be at least:
- a) 2
- b) 3
- c) 4
- d) 5

**16.** In PCM, quantization noise can be reduced by:
- a) Increasing the number of bits per sample
- b) Lowering the sampling rate
- c) Using NRZ line coding
- d) Reducing the channel bandwidth

**17.** Which statement about packet switching (datagram) is true?
- a) A dedicated path is reserved for the whole session
- b) Packets may take different routes and are stored and forwarded at each node
- c) Packets carry no header information
- d) Bandwidth is reserved even when no one is sending

**18.** Many AM and FM radio stations share the air by using different carrier frequencies. This is an example of:
- a) TDM
- b) CDM
- c) FDM
- d) Statistical TDM

**19.** Which digital modulation technique is most affected by noise?
- a) ASK
- b) FSK
- c) BPSK
- d) QPSK

**20.** The Internet checksum is calculated using:
- a) Polynomial division
- b) Hamming code
- c) One's complement addition
- d) Column parity

**21.** CRC (cyclic redundancy check) is based on:
- a) One's complement addition
- b) Binary (modulo-2) polynomial division
- c) Counting the number of 1s
- d) Huffman coding

**22.** Which feature is associated with 5G networks?
- a) Analog voice only
- b) Circuit-switched data only
- c) Maximum data rate of 2 Mbps
- d) Very low latency and use of millimetre-wave bands

**23.** A voice signal has its highest frequency at 4 kHz. The minimum sampling rate to digitise it without aliasing is:
- a) 4 kHz
- b) 8 kHz
- c) 2 kHz
- d) 16 kHz

**24.** A PCM system samples at 8000 samples/s with 8 bits per sample. The bit rate is:
- a) 8 kbps
- b) 32 kbps
- c) 64 kbps
- d) 128 kbps

**25.** A modem uses 16-QAM at 2400 baud. Its bit rate is:
- a) 2400 bps
- b) 4800 bps
- c) 38400 bps
- d) 9600 bps

**26.** How many redundant (parity) bits does a Hamming code need to protect 7 data bits for single-bit error correction?
- a) 3
- b) 4
- c) 5
- d) 7

**27.** What is the Hamming distance between the codewords 10101 and 11110?
- a) 3
- b) 2
- c) 4
- d) 5

**28.** How many bits are needed to send the word `BANGLADESH` using 8-bit ASCII (no parity, no other overhead)?
- a) 10
- b) 70
- c) 80
- d) 160

**29.** Four sources, each sending at 100 kbps, are combined using synchronous TDM with no framing overhead. The output link rate must be:
- a) 100 kbps
- b) 25 kbps
- c) 200 kbps
- d) 400 kbps

**30.** A composite signal contains components at 1 kHz, 2 kHz, 3 kHz and 5 kHz. Its bandwidth is:
- a) 1 kHz
- b) 4 kHz
- c) 5 kHz
- d) 11 kHz

---

**My answers:**

---

## Answer key

<details>
<summary>Open only after answering</summary>

| Q | Ans | Why |
|---|---|---|
| 1 | c | TDM divides the link into time slots; FDM divides by frequency |
| 2 | a | WDM is FDM with light wavelengths on fibre |
| 3 | d | CDM/CDMA separates users by orthogonal codes, not time or frequency |
| 4 | b | FSK = frequency shift keying; ASK changes amplitude, PSK changes phase |
| 5 | c | QAM = combined amplitude and phase changes |
| 6 | d | Bluetooth uses the 2.4 GHz ISM band |
| 7 | a | NFC works at about 4 cm (up to ~10 cm) at 13.56 MHz |
| 8 | b | 1G = AMPS (analog), 2G = GSM, 2.5G = GPRS, 4G = LTE |
| 9 | a | ASCII is 7-bit (2⁷ = 128); extended ASCII is 8-bit |
| 10 | c | 'A' = 65; 'a' = 97, '0' = 48, space = 32 |
| 11 | d | Circuit switching: setup → data transfer → teardown over a dedicated path |
| 12 | b | 802.11 = Wi-Fi; 802.3 Ethernet, 802.15.4 Zigbee, 802.16 WiMAX |
| 13 | a | Mid-bit transition lets the receiver recover the clock; costs double the baud |
| 14 | d | One parity bit catches an odd number of flips; an even number cancels out |
| 15 | d | Correct t errors needs d_min ≥ 2t + 1 = 2(2) + 1 = 5 |
| 16 | a | More bits → more levels → smaller step size → less quantization error |
| 17 | b | Datagrams are routed independently, store-and-forward, may arrive out of order |
| 18 | c | Each station has its own frequency band = FDM |
| 19 | a | ASK puts data in amplitude, which noise corrupts most easily |
| 20 | c | Internet checksum = 16-bit one's complement sum, then complemented |
| 21 | b | CRC divides data (with r zeros appended) by a generator polynomial using XOR |
| 22 | d | 5G NR targets very low latency and adds mmWave spectrum |
| 23 | b | Nyquist: f_s ≥ 2 × f_max = 2 × 4 = 8 kHz |
| 24 | c | 8000 × 8 = 64,000 bps = 64 kbps |
| 25 | d | 16-QAM → log₂16 = 4 bits/symbol → 2400 × 4 = 9600 bps |
| 26 | b | 2ʳ ≥ m + r + 1: r = 3 gives 8 ≥ 11 (no); r = 4 gives 16 ≥ 12 (yes) → 4 |
| 27 | a | 10101 XOR 11110 = 01011 → three 1s → distance 3 |
| 28 | c | B-A-N-G-L-A-D-E-S-H = 10 characters × 8 bits = 80 bits |
| 29 | d | Synchronous TDM link rate = 4 × 100 kbps = 400 kbps |
| 30 | b | Bandwidth = f_max − f_min = 5 − 1 = 4 kHz |

</details>
