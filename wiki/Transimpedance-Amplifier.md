# Transimpedance amplifier (TIA)

> **TL;DR** — Replace $C_f$ with a resistor $R$: $V_o = -R\thinspace i_s \propto dF/dt$. This is good for dynamic events (slip, vibration, texture, contact onset) and bad for force profiles. A TIA and a charge amplifier are **the same circuit** ($R_f \parallel C_f$). Which one you have depends on where $f_c = 1/(2\pi R_fC_f)$ sits relative to your signal band.

![Transimpedance amplifier](images/transimpedance.svg)

## Principle

$$V_o = -R\thinspace i_s = -R\thinspace |d_{33}|\thinspace \frac{dF}{dt}$$

During a constant-speed loading ramp the output is a **step**. During a hold the output is **zero**, even though the sensor is pressed. For example, $\dot F$ = 4 N/s gives $i_s$ = 100 pA, which with $R$ = 1 GΩ gives 100 mV.

## One circuit, two behaviours

With feedback $Z_f = R_f \parallel 1/(sC_f) = R_f/(1+s\tau_f)$ and $V_o = -Z_f I_s$, $I_s = sQ$:

$$V_o = \underbrace{-\frac{Q}{C_f}\cdot\frac{s\tau_f}{1+s\tau_f}}_{\text{charge, high-passed}} = \underbrace{-R_f\thinspace I_s\cdot\frac{1}{1+s\tau_f}}_{\text{current, low-passed}}$$

- **Signal above $f_c$**: the capacitor dominates, $V_o \approx -Q/C_f$, and the circuit is a **charge amplifier**.
- **Signal below $f_c$**: the resistor dominates, $V_o \approx -R_f\thinspace i_s$, and the circuit is a **TIA**.

![Feedback impedance](images/feedback_impedance.svg)

Changing $R_f$ moves $f_c$ and keeps the charge gain $1/C_f$. Changing $C_f$ moves $f_c$ **and** changes the charge gain.

## A real TIA always has some C_f

A pure-resistor TIA driven by a capacitive source is **unstable**. The noise gain $1 + sR_fC_s$ rises until it meets the op-amp open-loop gain with ≈180° phase, which causes ringing or oscillation. A small $C_f$ (often just the 0.1–1 pF parasitic of $R_f$) flattens the noise gain at $1 + C_s/C_f$ and stabilises the circuit.

> With $R_f$ = 1 GΩ and $C_f$ = 1 pF, $f_c$ = 160 Hz. The "TIA" is a TIA only **below 160 Hz** and a charge amplifier above. This is often overlooked with very large resistors.

## Same force, different readings

A trapezoidal indentation (4 N/s up to 2 N, 1 s hold, ramp down) read with different $R_f$ and $C_f$:

![Indentation readouts](images/indentation_readouts.svg)

- **Middle panel** (same $C_f$ = 100 pF): $R_f$ = 100 GΩ ($\tau_f$ = 10 s) follows the force with a small drift. $R_f$ = 1 GΩ ($\tau_f$ = 0.1 s) only sees the changes.
- **Bottom panel** (same $R_f$ = 1 GΩ, $C_f$ → 0): the output tends to the TIA response, rectangles ∝ dF/dt.

> **Before interpreting a lab measurement, always ask: which readout am I looking at?** Distortions and delays can come from the electronics, not only from the material.

## In the lab

Finger acquisition board with a TIA front-end: see [Interface Boards](Interface-Boards).

<!-- nav:start -->

<sub>📍 Interface Electronics · page 4 of 10</sub>

⬅️ **Previous:** [Charge Amplifier](Charge-Amplifier) &nbsp;·&nbsp; **Next:** [Switched Integrator and DDC232](Switched-Integrator-and-DDC232) ➡️

<!-- nav:end -->

---
**Sources:** Lecture handout, Sec. 3.4–3.6
