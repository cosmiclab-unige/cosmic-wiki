# Glossary and notation

Subscript "3" refers to the poling axis of the film, normal to its surface.

## Terms

| Term | Meaning |
|---|---|
| **Taxel** | tactile element: one sensing electrode |
| **E-skin** | electronic (artificial) skin: an array of taxels on a flexible substrate with a protective cover |
| **Poling** | applying a strong field to align the dipoles and make the film piezoelectric |
| **Preload** | static force applied before the dynamic stimulus |
| **Virtual ground** | op-amp inverting input held at ≈ 0 V by feedback |
| **Charge amplifier** | integrator with $C_f$ (+ $R_f$): output ∝ charge |
| **TIA** | transimpedance amplifier: output ∝ current |
| **Switched integrator** | integrator reset by a switch at every sampling window |
| **Pedestal / baseline** | constant code produced by the offset current at rest. It must be subtracted. |
| **FSR** | full-scale range (in charge for the DDC232) |
| **LSB** | least significant bit: the smallest output step |
| **ENOB** | effective number of bits |
| **OSR** | oversampling ratio |
| **FRF** | frequency response function (here charge/force) |
| **FFC** | flat flexible cable |
| **EML** | embedded machine learning |
| **NAS** | neural architecture search |

## Symbols

### Sensor

| Symbol | Meaning | Unit |
|---|---|---|
| $D_3$ | electric displacement along axis 3 | C/m² |
| $T_3$, $\bar T_3$ | normal stress, and its average over the taxel | Pa |
| $d_{33}$ | piezoelectric charge coefficient (negative for PVDF) | pC/N |
| $F$, $\dot F$ | compressive force and its time derivative | N, N/s |
| $\kappa$ | fraction of the force transferred to the taxel (≤ 1) | — |
| $r_T$, $A$ | taxel radius and area $\pi r_T^2$ | m, m² |
| $h$, $a$, $\sigma$ | elastomer thickness, contact radius, FEM stress-concentration factor | m, m, — |
| $Q$, $q(t)$, $i_s$ | charge, and sensor current $dq/dt$ | C, A |
| $C_p$, $R_p$ | sensor capacitance and leakage resistance | F, Ω |
| $C_c$ | cable + trace + connector capacitance | F |
| $C_s$ | total input capacitance $C_p + C_c$ | F |
| $\varepsilon_r$, $t_f$ | relative permittivity, film thickness | —, m |

### Readout

| Symbol | Meaning |
|---|---|
| $V_o$ | amplifier output voltage |
| $R_{in}$ | instrument input resistance |
| $C_f$, $R_f$, $\tau_f = R_fC_f$ | feedback capacitance, resistance and time constant |
| $f_L$, $f_H$, $f_c$ | lower and upper −3 dB frequencies, feedback corner |
| $GBW$, $\beta$ | op-amp gain-bandwidth product, feedback factor |
| $e_n$, $q_n$ | op-amp voltage-noise density, equivalent input noise charge |

### Switched integrator / DDC232

| Symbol | Meaning |
|---|---|
| $t_{int}$, $f_s = 1/t_{int}$ | integration time, sampling rate |
| $\Delta Q_k$, $y_k$ | charge in window $k$, output code |
| $\hat y_0$, $\hat Q(t_n)$ | estimated baseline, charge rebuilt by summation |
| $V_{REF}$ | reference voltage (4.096 V) |
| $I_{off}$, $Q_{off}$ | offset current, and its charge per window |
| $\sigma_n$ | rms noise charge per sample |

<!-- nav:start -->

<sub>📍 Getting Started · page 3 of 4</sub>

⬅️ **Previous:** [Lab Equipment](Lab-Equipment) &nbsp;·&nbsp; **Next:** [Reading List](Reading-List) ➡️

<!-- nav:end -->

---
**Sources:** Lecture handout, Notation
