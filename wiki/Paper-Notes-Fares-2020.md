# Paper notes: Fares et al. 2020

**H. Fares, Y. Abbass, M. Valle, L. Seminara**, "Validation of Screen-Printed Electronic Skin Based on Piezoelectric Polymer Sensors," *Sensors* 20(4):1160, 2020. [doi:10.3390/s20041160](https://doi.org/10.3390/s20041160) (open access)

> **One-line summary** — The paper validates a screen-printed P(VDF-TrFE) e-skin process on 12 patches (104 taxels) by measuring $d_{33}$ with a shaker and a contact-mechanics model. It finds $d_{33}$ ≈ −34 → −21 pC/N as preload goes from 1 to 3 N, and traces most defects to substrate shrinkage and tight electrode spacing.

## Why read it

- It is the reference for **how our printed sensors are made** and **how we measure $d_{33}$**.
- Its $d_{33}$ values are the numbers we use to size the electronics (≈ 25 pC/N).

## Structure

1. Introduction
2. Materials and methods: e-skin design and technology (2.1), experimental setup (2.2), reference skin structure and model (2.3)
3. Results: morphology issues (3.1), frequency-range selection (3.2.1), systematic validation of palm and finger sensors (3.2.2)
4. Discussion
5. Conclusions and future work

## Key content (with wiki pages)

| Topic | Takeaway | Wiki page |
|---|---|---|
| Fabrication | PET 175 µm, P(VDF-TrFE) cured at 110 °C, silver top electrodes, UV lacquer, hysteresis poling 100 MV/m | [Screen-Printed E-Skin](Screen-Printed-E-Skin) |
| Layouts | 5 patch types (A–E), 2 mm palm taxels, 1 mm finger taxels, for the Michelangelo hand | idem |
| Defects | burned tracks during poling, shorts due to substrate shrinkage, position-dependent yield | idem |
| Setup | B&K shaker, PCB force sensor, charge amplifier, laser for preload, LabVIEW swept sine | [Sensor Characterization (d33)](Sensor-Characterization-d33) |
| Model | $Q = -d_{33}\kappa F$. $\kappa$ from Hertz contact and FEM stress factor. Pure compression checked by FEM. | [Contact Mechanics Model](Contact-Mechanics-Model) |
| Frequency band | resonances at 300–750 Hz and ≈ 950 Hz, so average over 50–250 Hz | [Sensor Characterization (d33)](Sensor-Characterization-d33) |
| Results | palm (67 sensors): −34.0 ± 2.3, −29.5 ± 1.5, −20.7 ± 1.0 pC/N at 1/2/3 N. $d_{33}$ decreases with preload (ANOVA, p < 0.05). | idem |

## Limitations and future work (from the paper)

- Tape-at-the-edge coupling of the cover is fine for validation only. Real (shear) loads need a bonded cover and a model with the adhesive layers.
- Indenter alignment by hand; laser positioning is proposed.
- Only 8 finger sensors, so the finger results are preliminary.
- A drop in $d_{33}$ over time could be a marker of ageing or fatigue.
- Use smaller fabrication substrates to reduce shrinkage-related defects.

## Open questions for the lab

- *TODO:* film thickness and $C_p$ of the current sensor generation.
- *TODO:* has the process changed since 2020 (substrate size, electrode material, cover)?

<!-- nav:start -->

<sub>📍 Publications · page 2 of 2</sub>

⬅️ **Previous:** [Lab Publications](Lab-Publications)

<!-- nav:end -->
