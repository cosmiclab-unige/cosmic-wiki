# Choosing a readout

> **TL;DR** — dF/dt (events, vibration, slip) → **TIA**. Force profile with few channels or analog output → **charge amplifier + ADC**. Force profile with many channels and digital output → **switched integrator (DDC232)**. None of them measures static force.

| Feedback | Circuit | Output | Measures |
|---|---|---|---|
| $R$ | [TIA](Transimpedance-Amplifier) | $V_o = -R\thinspace i_s$ | current, i.e. dF/dt |
| $C_f$ (+ $R_f$ for bias) | [Charge amplifier](Charge-Amplifier) | $V_o = -Q/C_f$ | charge, i.e. F above $f_L$ |
| $C_f$ + reset switch | [Switched integrator](Switched-Integrator-and-DDC232) | ΔQ per window | charge per window. F by summing. |

| Readout | Depends on $C_c$? | Low limit | Typical use |
|---|---|---|---|
| Voltage | yes | $1/(2\pi R_{in}C_s)$ | not recommended |
| Charge | no (noise only) | $1/(2\pi R_fC_f)$ | force profile |
| Transimpedance | no (noise, stability) | — | dynamic events |
| Switched integrator | no (noise only) | none (reset) | multichannel |

## TIA: when the changes matter, not the level

Slip detection, vibration, surface texture, the instant of contact and release. At rest the output is zero, so there is no baseline drift and no pedestal. If force is needed, integrate digitally (low-frequency errors accumulate). You need a GΩ resistor and a small $C_f$ for stability.

## Charge amplifier + ADC: force profile, few channels

Bench measurements and sensor characterisation (the [d33 setup](Sensor-Characterization-d33) uses one). Each sample is already ∝ force: no summation, no √N noise growth, bipolar output. The costs are the analog $R_fC_f$ high-pass (and the problems of a large $R_f$), an anti-aliasing filter per channel, and poor scaling to many channels.

## Switched integrator (DDC232): many channels, digital output

Artificial skin with tens or hundreds of taxels (for example the 64-channel [16MV1 Board](16MV1-Board)). There is no analog high-pass, the range is programmable, the dynamic range is ≈ 105 dB, the sinc gives built-in anti-aliasing, and you get 32 channels per chip at ≈ 10 mW per channel (DDC232CK). The costs are a unipolar input (hence a pedestal), force reconstruction by summing (drift, √N noise), fixed windows, and the need for an MCU.

| | Charge amp + ADC | Switched integrator (DDC232) |
|---|---|---|
| Sample | $Q(t)$, high-passed by $R_fC_f$ | ΔQ of the window, to be summed |
| Low-frequency limit | $f_L$ fixed in hardware | none, chosen in firmware |
| Typical problem | decay, offset $I_bR_f$ | baseline drift, √N noise |
| Bipolar signals | yes | pedestal needed |
| Anti-aliasing | external filter | built-in sinc (partial) |
| Scaling to 64 channels | poor | good |

> A static force cannot be measured by any of these readouts. Use a resistive or capacitive sensor for static loads.

<!-- nav:start -->

<sub>📍 Interface Electronics · page 7 of 10</sub>

⬅️ **Previous:** [ADC and Delta-Sigma](ADC-and-Delta-Sigma) &nbsp;·&nbsp; **Next:** [Interface Boards](Interface-Boards) ➡️

<!-- nav:end -->

---
**Sources:** Lecture handout, Sec. 3.7 and 5
