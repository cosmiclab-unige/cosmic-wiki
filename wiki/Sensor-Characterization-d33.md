# Sensor characterization: measuring d33

> **TL;DR** — We measure $d_{33}$ by pressing the taxel with a shaker: a static **preload** plus a small sinusoidal force. We record charge and force, compute the charge/force frequency response, average it over a non-resonant band (50–250 Hz), and invert the [contact model](Contact-Mechanics-Model). On the 2020 palm patches $d_{33}$ ≈ −34 / −30 / −21 pC/N at 1 / 2 / 3 N preload.

## Setup

```mermaid
flowchart LR
  GUI["LabVIEW GUI<br/>swept sine"] --> DAQ["NI DAQ"] --> PA["Power amplifier<br/>B&K 2706"] --> SH["Minishaker<br/>B&K 4810"]
  SH --> FT["Force transducer<br/>PCB 208C01"] --> IND["Spherical indenter<br/>R = 4 mm"] --> SK["E-skin patch<br/>+ elastomer cover"]
  FT --> COND["Signal conditioner<br/>PCB 482C54"] --> DAQ
  SK --> CA["Charge amplifier"] --> DAQ
  LASER["Laser displacement<br/>Waycon LAS TM10"] -. preload .-> SK
```

| Item | Model / value |
|---|---|
| Shaker | Brüel & Kjær Minishaker Type 4810, driven by a B&K Type 2706 power amplifier |
| Force transducer | PCB Piezotronics 208C01, with a PCB 482C54 signal conditioner |
| Sensor readout | charge amplifier (Pinna & Valle 2013) |
| Preload measurement | laser displacement sensor (Waycon LAS TM10) plus a displacement→force calibration curve |
| Drive and acquisition | NI LabVIEW GUI and NI DAQ board |
| Indenter | rigid sphere, R = 4 mm |
| Preload | 1, 2, 3 N (0.6 N was unstable and was rejected) |
| Dynamic force | 0.09 N sinusoid, swept 0.5 Hz – 1 kHz |

## Procedure in short

1. Apply the preload, set via the laser displacement and the calibration curve.
2. Sweep the sinusoidal force and record force and charge.
3. Compute the **FRF** (frequency response function): the ratio of the Fourier transforms of charge and force.
4. Identify resonances. In 2020 there was setup resonance at **300–750 Hz** (it moves up with preload) and the shaker resonated at ≈ **950 Hz**. Average the FRF over the flat, non-resonant band **50–250 Hz**. The imaginary part was ≈10× smaller and was neglected.
5. Convert charge/force into $d_{33}$ with the [contact model](Contact-Mechanics-Model) ($\kappa$ from FEM and Hertz).

The step-by-step lab version is in [d33 Measurement Protocol](d33-Measurement-Protocol).

## Results (Fares et al. 2020)

Average $d_{33}$ of the palm sensors (67 of 96 kept; ± standard error):

| Preload | 1 N | 2 N | 3 N |
|---|---|---|---|
| $d_{33}$ [pC/N] | −34.0 ± 2.3 | −29.5 ± 1.5 | −20.7 ± 1.0 |

- **$d_{33}$ decreases with preload.** The 1 N and 3 N means differ significantly (one-way ANOVA, Tukey–Kramer, p < 0.05). This is consistent with the literature.
- Large sensor-to-sensor spread, linked to position on the printed sheet (see [Screen-Printed E-Skin](Screen-Printed-E-Skin#known-fabrication-issues)).
- Finger patches (1 mm taxels, 8 sensors) followed the same trend, but there were too few to draw conclusions.
- Suggested fast screening protocol: ≈ 2 N preload, 50–250 Hz, a few minutes for 15–20 sensors.

> For back-of-the-envelope electronics design we use $|d_{33}|$ ≈ **25 pC/N** with $\kappa$ = 1, which gives an **upper bound** on the charge.

## Pitfalls

- **Which readout are you looking at?** Delays and distortions between force and output can come from the electronics (for example the $R_fC_f$ high-pass), not only from the material. See [Choosing a Readout](Choosing-a-Readout).
- Misalignment of the indenter and taxel changes $\kappa$. Laser positioning was proposed as future work.
- A decrease of $d_{33}$ over time could be used to track ageing or fatigue of the film.

<!-- nav:start -->

<sub>📍 PVDF Tactile Sensing · page 6 of 7</sub>

⬅️ **Previous:** [Contact Mechanics Model](Contact-Mechanics-Model) &nbsp;·&nbsp; **Next:** [Elastomer Encapsulation](Elastomer-Encapsulation) ➡️

<!-- nav:end -->

---
**Sources:** [Fares et al., Sensors 2020](https://doi.org/10.3390/s20041160), Sec. 2.2, 3.2, 4 (table values cross-checked with the lecture handout, Table 1)
