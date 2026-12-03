# Basic Electronics & Electrical — Notes

## What recent exams ask

- Ohm's law and power with direct numbers (voltage across a resistor → current and power).
- Series/parallel resistor networks: equivalent resistance, total current drawn from a source, voltage across one resistor.
- Kirchhoff's current and voltage laws (what each conserves, simple node sums).
- Passive vs active components; where a capacitor and an inductor store energy; what inductance depends on.
- RLC series circuit: reactance, impedance, resonance condition; power factor (resistive, inductive, capacitive loads).
- AC vs DC, RMS vs peak, frequency/period.
- Rectifiers (half-wave, full-wave, bridge), inverters and other converters.
- Diode biasing, Zener diode (reverse breakdown, voltage regulation), LED.
- BJT regions (cut-off, active, saturation) — switch vs amplifier; FET/MOSFET and CMOS basics; ideal op-amp.
- Semiconductor material (silicon), p-type and n-type doping.
- Protection devices (fuse, circuit breaker), UPS vs IPS.
- Transformers (step-up/step-down, turns ratio), three-phase basics, synchronous speed and slip of induction motors.
- SI units of electrical quantities.

---

## 1. Units

| Quantity | Symbol | Unit | Notes |
|---|---|---|---|
| Charge | Q | coulomb (C) | Q = I·t |
| Current | I | ampere (A) | 1 A = 1 C/s |
| Voltage / EMF | V | volt (V) | 1 V = 1 J/C |
| Resistance | R | ohm (Ω) | |
| Conductance | G | **siemens (S)** (old: mho) | G = 1/R |
| Capacitance | C | **farad (F)** | |
| Inductance | L | **henry (H)** | |
| Power (real) | P | watt (W) | |
| Apparent power | S | volt-ampere (VA) | transformers/UPS rated in VA / kVA |
| Reactive power | Q | VAR | |
| Energy | W | joule (J); kWh | 1 kWh = 1 "unit" on the electricity bill = 3.6 MJ |
| Frequency | f | hertz (Hz) | f = 1/T |
| Magnetic flux | Φ | weber (Wb) | |
| Flux density | B | tesla (T) | 1 T = 1 Wb/m² |
| Resistivity | ρ | Ω·m | R = ρl/A |

## 2. Ohm's law and power

- V = I·R. P = V·I = I²R = V²/R.
- Example: 30 V across 6 Ω → I = 5 A, P = 150 W.
- Energy = P × t. A 2 kW heater for 3 h = 6 kWh = 6 units.
- R = ρl/A: resistance rises with length, falls with cross-section area. Metals: R rises with temperature; semiconductors: R falls with temperature.
- Rated bulbs: R = V²/P (a 220 V, 100 W bulb has R = 484 Ω). Lower-wattage bulb has higher resistance.

## 3. Series and parallel

| | Series | Parallel |
|---|---|---|
| Resistors | R = R₁ + R₂ + … | 1/R = 1/R₁ + 1/R₂ + … |
| Capacitors | 1/C = 1/C₁ + 1/C₂ + … | C = C₁ + C₂ + … |
| Inductors (no coupling) | L = L₁ + L₂ + … | 1/L = 1/L₁ + 1/L₂ + … |
| Same quantity | current | voltage |
| Divides | voltage (V ∝ R) | current (I ∝ 1/R) |

- Two in parallel: R₁R₂/(R₁ + R₂). n equal resistors R in parallel: R/n.
- Parallel total is always smaller than the smallest branch.
- Example: 12 Ω, 12 Ω, 6 Ω in parallel → 1/12 + 1/12 + 2/12 = 4/12 → 3 Ω; on 36 V → 12 A.
- Voltage divider: V₁ = V·R₁/(R₁ + R₂). Current divider: I₁ = I·R₂/(R₁ + R₂).

## 4. Kirchhoff's laws

| Law | Statement | Conserves |
|---|---|---|
| KCL (current, junction) | Sum of currents entering a node = sum leaving | **charge** |
| KVL (voltage, loop) | Sum of voltages around a closed loop = 0 | **energy** |

- Thevenin: any linear network → one voltage source + series resistance. Norton: current source + parallel resistance.
- Maximum power transfer: load resistance = source (Thevenin) resistance.

## 5. Components

| Passive (cannot amplify, need no external power to work) | Active (can amplify / control power, need a supply) |
|---|---|
| Resistor, capacitor, inductor, transformer | Transistor (BJT, FET, MOSFET), op-amp, IC, SCR |

- Trap: books disagree on whether a diode is active or passive; exam keys treat transistors, op-amps and ICs as the clear active devices.

| | Capacitor | Inductor |
|---|---|---|
| Stores energy in | **electric field** | **magnetic field** |
| Energy | ½CV² | ½LI² |
| Depends on | C = εA/d (plate area ↑, gap ↓, dielectric ε ↑) | L = μN²A/l (turns², core permeability, area ↑, length ↓) |
| Opposes change in | voltage | current |
| At DC (steady state) | open circuit (blocks DC) | short circuit |
| Reactance | X_C = 1/(2πfC) — falls with f | X_L = 2πfL — rises with f |
| Current vs voltage (pure) | current **leads** by 90° | current **lags** by 90° |
| Time constant | τ = RC | τ = L/R |

- Doubling the turns of a coil → inductance ×4 (L ∝ N²).
- After one time constant, a charging capacitor reaches ≈ 63% of its final voltage; after 5τ it is effectively full.
- Memory aid "CIVIL": in a **C**apacitor **I** leads **V**; **V** leads **I** in an inductor (**L**).

## 6. AC fundamentals

| Quantity | Sine wave relation |
|---|---|
| RMS | V_rms = V_peak/√2 ≈ 0.707 V_peak |
| Average (half cycle) | 0.637 V_peak |
| Peak-to-peak | 2 V_peak |
| Form factor | RMS/average = 1.11 |
| Peak (crest) factor | peak/RMS = 1.414 |

- Bangladesh mains: 220 V RMS, 50 Hz single phase → peak ≈ 311 V, period = 20 ms.
- Meters read RMS. RMS value = DC value that gives the same heating.

| AC | DC |
|---|---|
| Direction reverses periodically | One direction |
| Voltage changed easily with a transformer | Needs a converter |
| Used for transmission and mains | Batteries, electronics, solar panels |

## 7. Series RLC, resonance and power factor

- Impedance Z = √(R² + (X_L − X_C)²). Phase angle tan φ = (X_L − X_C)/R.
- Example: R = 6 Ω, X_L = 12 Ω, X_C = 4 Ω → Z = √(36 + 64) = 10 Ω.
- X_L > X_C → inductive (current lags); X_C > X_L → capacitive (current leads).
- **Resonance**: X_L = X_C → f₀ = 1/(2π√(LC)). In a series RLC at resonance, Z = R (minimum), current is maximum, pf = 1. (Parallel RLC at resonance: impedance is maximum.)

| Power | Formula | Unit |
|---|---|---|
| Apparent S | V·I | VA |
| Real P | V·I·cos φ | W |
| Reactive Q | V·I·sin φ | VAR |
| Power factor | cos φ = P/S = R/Z | — |

| Load | Power factor |
|---|---|
| Purely resistive | **1** (unity) |
| Purely inductive | 0, lagging |
| Purely capacitive | 0, leading |
| Induction motors, fans | lagging (< 1) |

- Low power factor → more current for the same real power → more line loss. Fix by adding capacitor banks in parallel (power-factor correction).

## 8. Semiconductors

| | Silicon (Si) | Germanium (Ge) |
|---|---|---|
| Band gap | ≈ 1.1 eV | ≈ 0.67 eV |
| Diode knee voltage | ≈ 0.7 V | ≈ 0.3 V |
| Use | **most widely used** — stable, cheap, has native oxide (SiO₂) | early devices |

- Valence: Si and Ge have 4 valence electrons.
- Intrinsic = pure; extrinsic = doped.

| Type | Dopant | Valence of dopant | Majority carrier |
|---|---|---|---|
| n-type | phosphorus, arsenic, antimony | 5 (pentavalent, donor) | electrons |
| p-type | boron, gallium, indium, aluminium | 3 (trivalent, acceptor) | holes |

- A semiconductor is electrically neutral after doping.
- Resistance of a semiconductor falls as temperature rises (negative temperature coefficient).

## 9. Diodes

| Device | Operating mode | Use |
|---|---|---|
| PN diode | conducts in **forward bias** (p to +), blocks in reverse | rectification |
| **Zener diode** | **reverse breakdown** (heavily doped, sharp breakdown) | **voltage regulator**, reference |
| LED | forward bias; electrons recombine → light | indicators, displays |
| Photodiode | reverse bias; light → current | sensors, optical receivers |
| Varactor | reverse bias; capacitance changes with voltage | tuning |
| Schottky | metal–semiconductor, low drop (~0.2–0.3 V), fast | high-speed switching, SMPS |

- Zener regulator: Zener in **reverse bias, parallel with the load**, plus a series resistor.

## 10. Converters and rectifiers

| Converter | Does |
|---|---|
| **Rectifier** | **AC → DC** |
| **Inverter** | **DC → AC** |
| Chopper / DC-DC converter (buck, boost) | DC → DC of another level |
| Cycloconverter | AC → AC at another frequency |
| Transformer | AC → AC at another voltage (same frequency) |

| Rectifier | Diodes | Ripple frequency (50 Hz input) | Max efficiency |
|---|---|---|---|
| Half-wave | 1 | 50 Hz | 40.6% |
| Full-wave centre-tap | 2 (needs centre-tapped transformer) | 100 Hz | 81.2% |
| Full-wave bridge | 4 (no centre tap) | 100 Hz | 81.2% |

- A capacitor filter across the output smooths the pulsating DC; a regulator (Zener / 78xx IC) then holds it constant.
- Power supply chain: transformer → rectifier → filter → regulator.

## 11. Transistors

**BJT** (bipolar, current-controlled): terminals emitter, base, collector; types NPN and PNP.

| Region | BE junction | CB junction | Use |
|---|---|---|---|
| Cut-off | reverse | reverse | switch **OFF** |
| Active | **forward** | **reverse** | **amplifier** |
| Saturation | forward | forward | switch **ON** |

- I_E = I_B + I_C. β = I_C/I_B (current gain, typically 50–300). α = I_C/I_E (slightly < 1). β = α/(1 − α).
- Common-emitter: most used amplifier; gives voltage and current gain, 180° phase shift.
- Common-collector = emitter follower (voltage gain ≈ 1, buffer).

| BJT | FET / MOSFET |
|---|---|
| Current-controlled (base current) | Voltage-controlled (gate voltage) |
| Bipolar (electrons + holes) | Unipolar (one carrier type) |
| Lower input impedance | Very high input impedance (MOSFET highest — insulated gate) |
| | Terminals: gate, source, drain |

- MOSFET types: enhancement (normally OFF) and depletion (normally ON); n-channel and p-channel.
- **CMOS** = complementary pair of nMOS + pMOS; very low static power (current flows mainly while switching) → used in almost all modern CPUs and memory. CMOS inverter: pMOS on top, nMOS at the bottom.
- An IC packs many transistors on one silicon chip; scales: SSI < MSI < LSI < VLSI < ULSI.

## 12. Op-amp

| Ideal op-amp property | Value |
|---|---|
| Open-loop gain | infinite |
| Input impedance | infinite |
| Output impedance | zero |
| Bandwidth | infinite |
| CMRR | infinite |

| Configuration | Gain |
|---|---|
| Inverting | −R_f/R_in |
| Non-inverting | 1 + R_f/R_in |
| Voltage follower (buffer) | 1 |

- Example: inverting, R_f = 50 kΩ, R_in = 5 kΩ, V_in = 0.3 V → V_out = −10 × 0.3 = −3 V.
- Uses: amplifier, comparator, adder (summing), integrator, differentiator.
- Virtual ground: in an inverting amplifier, the inverting input sits at ≈ 0 V.

## 13. Protection and power backup

| Device | Protects by |
|---|---|
| Fuse | wire melts on overcurrent; **in series with the phase (live) wire**; must be replaced |
| MCB (miniature circuit breaker) | trips on overload/short circuit; can be reset |
| RCCB / ELCB / RCD | trips on earth-leakage current; protects people from shock |
| Surge protector (MOV) | clamps voltage spikes |
| Earthing | gives fault current a safe path to ground |
| AVR / stabiliser | keeps voltage steady during sags/swells |

| UPS | IPS |
|---|---|
| Battery + inverter; online type has **zero transfer time** (load always runs from inverter) | Inverter backup with a noticeable switchover delay |
| For computers, servers, network gear, ATMs | For lights and fans |
| Usually smaller backup time, rated in VA | Longer backup, larger loads |

- UPS types: offline/standby (short transfer time), line-interactive (with AVR), online double-conversion (AC → DC → AC, best protection).

## 14. Transformer

- Works on **mutual induction** (Faraday's law) → works only on **AC**, not on steady DC.
- V_s/V_p = N_s/N_p = I_p/I_s (ideal). Power in ≈ power out; frequency unchanged.
- Step-up: N_s > N_p (voltage up, current down). Step-down: N_s < N_p.
- Example: 220 V, N_p = 2200, N_s = 110 → V_s = 220 × 110/2200 = 11 V.
- Rated in **kVA** (losses depend on V and I, not on power factor).
- Losses: copper (I²R in windings) and iron/core (hysteresis + eddy current). **Laminated** core reduces eddy-current loss; silicon steel reduces hysteresis loss. No moving parts → efficiency 95–99%.
- Power is transmitted at high voltage to cut I²R line loss.

## 15. Three-phase systems and motors

- Three voltages of equal magnitude, **120° apart**. Phase sequence R-Y-B.

| Connection | Line voltage | Line current |
|---|---|---|
| Star (Y) | V_L = √3 V_ph | I_L = I_ph |
| Delta (Δ) | V_L = V_ph | I_L = √3 I_ph |

- Power: P = √3 V_L I_L cos φ.
- Example: star with 220 V phase → line ≈ 381 V.
- Advantages over single-phase: constant power delivery, less conductor for the same power, self-starting motors.

**Machines**
- Synchronous speed N_s = 120f/P (rpm), P = number of poles. At 50 Hz: 2-pole 3000, 4-pole 1500, 6-pole 1000, 8-pole 750 rpm.
- Slip s = (N_s − N)/N_s. Typical full-load slip 2–5%.
- Example: 4-pole, 50 Hz motor at 1440 rpm → N_s = 1500, s = 60/1500 = 4%.
- An induction motor **never runs at synchronous speed**: with no relative motion, no EMF is induced in the rotor, so there is no torque.
- Induction motor = most common industrial motor (squirrel cage). Synchronous motor runs exactly at N_s, not self-starting.
- Generator: mechanical → electrical (Faraday's law; Fleming's right-hand rule). Motor: electrical → mechanical (Fleming's left-hand rule).
- DC motor: series motor has high starting torque (traction, cranes) and must not be started without load.

## Quick traps

- Capacitor → electric field; inductor → magnetic field.
- KCL = charge conservation; KVL = energy conservation.
- Zener works in **reverse** bias; LED works in **forward** bias.
- Rectifier is AC → DC; inverter is DC → AC.
- Transistor as switch: cut-off (OFF) and saturation (ON); as amplifier: active region.
- Purely resistive pf = 1; pure L or C pf = 0.
- Series resonance → minimum impedance; parallel resonance → maximum impedance.
- Capacitors in series add like resistors in parallel.
- Transformer does not change frequency and does not work on DC.
- 220 V is the RMS value; the peak is ≈ 311 V.
- Conductance unit is siemens; mho is the old name.
