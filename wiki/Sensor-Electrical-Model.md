# Sensor electrical model

> **TL;DR** — A PVDF taxel is a **charge (or current) source in parallel with a capacitance $C_p$** (tens of pF) and a very large leakage resistance $R_p$. Everything between the sensor and the amplifier (cable, traces, connector) adds a capacitance $C_c$ in parallel. The electronics only ever sees $C_s = C_p + C_c$.

![Sensor model](images/sensor_model.svg)

## Two equivalent representations

- **Charge source** $q(t) = |d_{33}|\thinspace F(t)$ in parallel with $C_p$.
- **Current source** (Norton form) $i_s(t) = \dfrac{dq}{dt} = |d_{33}|\thinspace \dot F(t)$ in parallel with $C_p$ and $R_p$. Current flows **only while the force changes**.

## Components

| Element | What it is | Typical value |
|---|---|---|
| $C_p$ | parallel-plate capacitance of the film, $C_p = \varepsilon_0\varepsilon_r A/t_f$ | tens of pF. For example, $r_T$ = 1 mm, $t_f$ = 5 µm and $\varepsilon_r$ = 11 give ≈ 60 pF. |
| $R_p$ | leakage (loss) resistance of the film | GΩ and above |
| $C_c$ | cable + traces + connector, **in parallel** with $C_p$. The electronics cannot tell it apart from $C_p$. | ~100 pF/m for a cable |
| $C_s$ | total input capacitance $C_p + C_c$ | 50–550 pF |

> **Key point.** The sensor does **not** provide a steady DC voltage. A constant force produces a constant charge, which leaks away through any resistance connected across the sensor.

## From e-skin requirements to electrical quantities

With $|d_{33}|$ = 25 pC/N and $\kappa$ = 1 (upper bound):

| Requirement | Value | Electrical consequence |
|---|---|---|
| Detectable force | 0.01–10 N | 0.25–250 pC |
| Bandwidth | < 1 Hz – 1 kHz | $f_s \ge$ 2 kSPS per channel. Low cut-off ≤ 1 Hz. |
| Number of sensors | 32/64 | integrated multichannel front-end |
| Low power, small size | — | no discrete amplifier per channel |
| Real time | — | latency of a few samples |

The dynamic range is ≥ 1000:1 (60 dB) plus noise margin, and the signals are **bipolar**.

## See also

- [Voltage Readout](Voltage-Readout): what happens if you just measure the voltage.
- [Signal Chain and Requirements](Signal-Chain-and-Requirements)

<!-- nav:start -->

<sub>📍 PVDF Tactile Sensing · page 4 of 7</sub>

⬅️ **Previous:** [Screen-Printed E-Skin](Screen-Printed-E-Skin) &nbsp;·&nbsp; **Next:** [Contact Mechanics Model](Contact-Mechanics-Model) ➡️

<!-- nav:end -->

---
**Sources:** Lecture handout, Sec. 1.2–1.3
