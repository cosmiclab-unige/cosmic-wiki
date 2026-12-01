# d33 measurement protocol

> Step-by-step version of the shaker test described in [Sensor Characterization (d33)](Sensor-Characterization-d33). It is based on the 2020 validation campaign. **Lab members: please update it with the current procedure, files and instruments.**

## Before you start

- [ ] Patch with its elastomer cover (2.5 mm, E ≈ 16 MPa in 2020) fixed at the edge on a rigid substrate.
- [ ] Shaker (B&K 4810) + power amplifier (B&K 2706) + force transducer (PCB 208C01 → conditioner PCB 482C54).
- [ ] Spherical indenter (R = 4 mm) aligned over the taxel centre.
- [ ] Charge amplifier connected to the taxel under test. Note $C_f$ and $R_f$, and check that $f_L$ is well below 50 Hz.
- [ ] Laser displacement sensor + displacement→force calibration curve for the preload.
- [ ] LabVIEW swept-sine VI and NI DAQ ready. *TODO: link the VI in the Labview repo.*

## Procedure

1. Bring the indenter into contact and set the **preload** (≈ 2 N for quick screening; 1, 2, 3 N for a full characterisation).
2. Run a **swept sine**, 0.5 Hz – 1 kHz, $F_{dyn}$ ≈ 0.09 N.
3. Compute the FRF $Q(f)/F(f)$.
4. Check for **resonances**. Discard the 300–750 Hz region and the region near 950 Hz if they are present.
5. Average the real part of the FRF over **50–250 Hz**.
6. Compute $\kappa$ from the [contact model](Contact-Mechanics-Model) and get $d_{33} = -(Q/F)/\kappa$.
7. Repeat for every taxel. In 2020, 15–20 sensors took a few minutes at a single preload.

## Sanity checks

- Is $d_{33}$ negative, and in the tens of pC/N?
- Does it decrease with preload?
- Are outliers clustered at a sheet position (fabrication defect) rather than random?

<!-- nav:start -->

<sub>📍 Experimental Setups · page 2 of 2</sub>

⬅️ **Previous:** [Indentation Tests](Indentation-Tests) &nbsp;·&nbsp; **Next section (Publications):** [Lab Publications](Lab-Publications) ➡️

<!-- nav:end -->

---
**Sources:** [Fares et al., Sensors 2020](https://doi.org/10.3390/s20041160)
