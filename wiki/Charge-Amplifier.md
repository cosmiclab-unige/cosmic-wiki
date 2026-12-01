# Charge amplifier

> **TL;DR** — An op-amp integrator with the sensor on the virtual ground: $V_o = -Q/C_f$. The gain depends only on $C_f$, not on the cable. A resistor $R_f$ is needed for DC stability, which creates a high-pass at $f_L = 1/(2\pi R_fC_f)$. Choose $C_f$ for gain and full scale, then $R_f$ for the band (for the e-skin, $\tau_f$ ≈ 0.2–2 s). Every pF at the input adds noise.

![Charge amplifier](images/charge_amp.svg)

## Principle

The op-amp keeps its inverting input at ≈ 0 V (**virtual ground**). The voltage across $C_s = C_p + C_c$ stays ≈ 0, so these capacitances do not charge, and **all the sensor current flows into $C_f$**:

$$V_o = -\frac{1}{C_f}\int i_s\thinspace dt = -\frac{Q}{C_f}$$

For example, $C_f$ = 100 pF gives 10 mV/pC, so 2 N (≈ 50 pC) gives |V_o| ≈ 0.5 V, independent of the cable.

## The feedback resistor and the low cut-off

The op-amp bias current (pA–nA) would be integrated forever and saturate the output. A resistor $R_f$ in parallel with $C_f$ gives it a DC path:

$$\frac{V_o}{Q}(s) = -\frac{1}{C_f}\cdot\frac{s\tau_f}{1+s\tau_f},\qquad \tau_f = R_fC_f,\qquad f_L = \frac{1}{2\pi R_fC_f}$$

| $C_f$ | $R_f$ for $f_L$ = 1 Hz | $R_f$ for $f_L$ = 0.1 Hz |
|---|---|---|
| 10 pF | 16 GΩ | 160 GΩ |
| 100 pF | 1.6 GΩ | 16 GΩ |
| 1 nF | 160 MΩ | 1.6 GΩ |

When a force is held for a time $T$, the output decays by $1-e^{-T/\tau_f}$:

| Hold time | $\tau_f$ = 1 s | 10 s | 100 s |
|---|---|---|---|
| 0.1 s | 10 % | 1 % | 0.1 % |
| 1 s | 63 % | 10 % | 1 % |

![Charge amplifier Bode](images/charge_amp_bode.svg)

### Why not make τ_f huge?

1. **Huge resistors.** With $C_f$ = 100 pF, $\tau_f$ = 100 s needs 1 TΩ. PCB surface leakage (humidity, flux residues) becomes comparable, so you need guard rings, special parts and cleaning.
2. **Output offset** $I_bR_f$. For example, 10 pA × 100 GΩ = 1 V, and $I_b$ doubles every ~10 °C.
3. **Slow recovery** after power-on or saturation (several $\tau_f$).
4. **Unwanted slow signals pass**: pyroelectric charge, 1/f noise and drift. These can saturate the amplifier.
5. **The static force is still not measured.** Piezo sensors measure changes.

A larger $R_f$ is *not* worse for noise: its current noise $\sqrt{4k_BT/R_f}$ decreases. **Rule:** choose $\tau_f$ just long enough for the required band. To follow slow forces without these problems, remove $R_f$ and reset the capacitor with a switch: see [Switched Integrator and DDC232](Switched-Integrator-and-DDC232).

## Upper cut-off and noise gain

The feedback factor is $\beta = C_f/(C_f+C_s)$, and

$$f_H \approx \beta\cdot GBW = \frac{GBW}{1 + C_s/C_f}$$

For example, GBW = 10 MHz, $C_s$ = 250 pF, $C_f$ = 100 pF gives $f_H$ ≈ 2.9 MHz. That is far above our band.

### Noise: why parasitic capacitance matters

The op-amp voltage noise $e_n$ is amplified by the noise gain $1/\beta = 1 + C_s/C_f$. Referred to the input as a charge:

$$q_n \approx e_n\thinspace (C_s + C_f)$$

> **Every picofarad at the input increases the noise.** Keep traces short, put the front-end close to the sensor, and choose connectors with care. This is the reason for the finger-mounted boards (see [Interface Boards](Interface-Boards)). The DDC232 datasheet makes it concrete (range 7): 1.68 fC rms with nothing connected, 1.93 fC with 47 pF, 2.52 fC with 150 pF, 3.5 fC with 330 pF.

### Choosing C_f

- Small $C_f$ gives more gain but a smaller full scale $Q_{max} = C_f\thinspace V_{swing}$.
- Large $C_f$ gives more range, but small signals are lost in noise.

Integrated front-ends let you **select $C_f$** (the "range").

## Sampling a charge amplifier

$V_o(t)$ is a continuous voltage. Digitise it with an ordinary ADC (for example a SAR) preceded by an anti-aliasing filter. The samples lie on the continuous curve, *including* the $R_fC_f$ decay.

## See also

- [Transimpedance Amplifier](Transimpedance-Amplifier): the same circuit with a different corner frequency.
- [Choosing a Readout](Choosing-a-Readout)

<!-- nav:start -->

<sub>📍 Interface Electronics · page 3 of 10</sub>

⬅️ **Previous:** [Voltage Readout](Voltage-Readout) &nbsp;·&nbsp; **Next:** [Transimpedance Amplifier](Transimpedance-Amplifier) ➡️

<!-- nav:end -->

---
**Sources:** Lecture handout, Sec. 3.1–3.3
