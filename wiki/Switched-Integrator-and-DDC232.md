# Switched integrator and the DDC232

> **TL;DR** — Integrate the sensor current over a window $t_{int}$, convert, then **reset** $C_f$ with a switch. There is no $R_f$, so there is no analog high-pass. Each sample is the charge collected **in that window** (∝ average dF/dt). To get force you **sum the samples in firmware**, after subtracting a baseline. The TI **DDC232** puts 32 such channels (dual integrators + ΔΣ ADC) in one chip.

![Switched integrator](images/switched_integrator.svg)

## Cycle

Three switches are involved: $S_{INT}$ (sensor → integrator), $S_{RESET}$ (clears $C_f$) and $S_{ADC}$ (integrator → ADC).

1. **Reset**: $C_f$ is charged to $V_{REF}$.
2. **Integrate** for $t_{int}$.
3. **Hold**.
4. **Convert** with the ΔΣ modulator.

$$\Delta V_k = -\frac{1}{C_f}\int_{t_{k-1}}^{t_k} i_s\thinspace dt = -\frac{\Delta Q_k}{C_f}$$

## DDC232 key facts (datasheet SBAS331D)

The DDC232 comes in two grades: the **DDC232C** (low power) and the **DDC232CK** (higher speed). The 16MV1 board uses the **DDC232CK**, and the values below are its typical values.

| Parameter | Value |
|---|---|
| Channels | 32, each with a **dual switched integrator** |
| Resolution | 20-bit word (19 bit no missing codes); 16 bit no missing codes with 16-bit words. **16-bit words are the format we use in the lab** (see [16MV1 Board](16MV1-Board#in-the-lab-16-bit-instead-of-20-bit-words)). |
| Full-scale range | 12.5–350 pC, 8 ranges, common to all channels |
| Negative full scale | only −0.4 % of the positive one (practically **unipolar**) |
| $t_{int}$ (continuous mode) | 160 µs … 1 s (DDC232C: from 320 µs) |
| Data rate | up to 6.2 kSPS |
| Noise | 5.3 ppm of FSR rms (7 ppm max), range 7, 50 pF at the input, $t_{int}$ = 166 µs. Depends on the input capacitance: see below. |
| Non-linearity | ±0.025 % of reading ±1 ppm FSR |
| Power | 290 mW per chip, ≈ 10 mW per channel (DDC232C: 7 mW) |
| Supplies | AVDD = 5 V ± 2 % (4.9–5.1 V), DVDD = 2.7–3.6 V |
| Zero-input code | 4096 (`0x01000`) at 20 bit, `0x0100` at 16 bit: a built-in offset of ≈ 0.4 % FS that makes room for the negative range (datasheet Table 12) |

| Range | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| $C_f$ [pF] | 3 | 12.5 | 25 | 37.5 | 50 | 62.5 | 75 | 87.5 |
| FSR [pC] | 12.5 | 50 | 100 | 150 | 200 | 250 | 300 | 350 |

FSR ≈ $C_f$ · 4 V.

**Noise vs input capacitance** (range 7, datasheet Table 2):

| Input capacitance | rms noise |
|---|---|
| nothing connected | 1.68 fC |
| 47 pF | 1.93 fC |
| 150 pF (≈ sensor + 1 m of cable) | 2.52 fC |
| 330 pF | 3.5 fC |

The noise in fC depends little on the range (it is set mostly by the input capacitance): with range 2 (100 pC) and 47 pF it is 0.98 fC, i.e. 9.8 ppm of FSR, not 5.3.

## Dual integrator ("ping-pong")

Each input has integrators **A and B**. On every edge of `CONV` (driven by the MCU) the input swaps: one integrates while the other is converted and reset. **No dead time**, as long as conversion is shorter than $t_{int}$. The 64 integrators share 16 ΔΣ modulators. For best noise, synchronise `CONV` with the rising edge of `CLK` (±10 ns).

![Ping-pong](images/ddc_ping_pong.svg)

## What a sample contains

$$y_k \propto \Delta Q_k = Q(t_k) - Q(t_{k-1}) = t_{int}\thinspace \bar i_{s,k}$$

Each sample is the **average current** in the window (∝ $\dot F$). To get the charge profile (∝ force), integrate digitally:

$$\hat Q(t_n) = \sum_{k\le n}\left(y_k - \hat y_0\right)$$

where $\hat y_0$ is the **baseline** (mean code at rest). Convert codes to coulombs with FSR/2²⁰ (FSR/2¹⁶ with the 16-bit words used in the lab).

**Worked example.** With $\dot F$ = 4 N/s and $t_{int}$ = 500 µs, each window collects 25 pC/N × 4 N/s × 500 µs = **50 fC**. A 0.5 s ramp is 1000 windows, which sums to **50 pC** = the charge of 2 N. Each sample is small (fC); the sum is large (pC).

![DDC indentation](images/indentation_ddc.svg)

Practical consequences:

- A **baseline error** δ becomes a linear drift $n\delta$. Estimate the baseline at rest, use a very slow digital high-pass, or reset the accumulator periodically.
- The noise of the sum grows as **√n**.
- The high-pass time constant becomes a **firmware choice**, not an analog constraint.

See the lab's real-time implementation in [Force_recontruction_algorithm](https://github.com/cosmiclab-unige/Force_recontruction_algorithm).

## Integration = sinc filter

Integrate-and-dump is a moving average:

$$|H(f)| = \left|\frac{\sin(\pi f t_{int})}{\pi f t_{int}}\right|$$

![Sinc](images/integrator_sinc.svg)

- Zeros at multiples of $f_s$ give **built-in (partial) anti-aliasing**. The side lobes are at −13 dB.
- The attenuation at $f_s/2$ is −3.9 dB. With $t_{int}$ = 500 µs, a 1 kHz component is attenuated by 36 %.
- $t_{int}$ = 20 ms would notch the 50 Hz mains, but it is too slow for the e-skin.

## Choosing t_int

$t_{int}$ is **not** a $\tau_f$: the sum is the same for any window length. It sets:

| Aspect | Effect |
|---|---|
| Bandwidth | $f_s = 1/t_{int}$. For 1 kHz, $t_{int}$ ≤ 500 µs. |
| Pedestal | $Q_{off} = I_{off}t_{int}$ must fit in the FSR (see [16MV1 Board](16MV1-Board)) |
| Reconstruction noise | $\sigma_n\sqrt{T/t_{int}}$. Over 1 s: 85 fC at 500 µs, 19 fC at 10 ms. |
| Drift | baseline error δ gives δ/$t_{int}$ per second |
| Data rate | 64 ch × 2 kSPS × 20 bit ≈ 2.6 Mbit/s (≈ 2.0 Mbit/s with the 16-bit words used in the lab) |

![t_int choice](images/tint_choice.svg)

**Rule:** $t_{int}$ should be short enough for the band and the pedestal, and no shorter.

## Why not skip the reset?

Without $R_f$ and without reset, the integrator accumulates offset, bias current and drift, and saturates. The digital sum plays the role of an integrator that never saturates.

<!-- nav:start -->

<sub>📍 Interface Electronics · page 5 of 10</sub>

⬅️ **Previous:** [Transimpedance Amplifier](Transimpedance-Amplifier) &nbsp;·&nbsp; **Next:** [ADC and Delta-Sigma](ADC-and-Delta-Sigma) ➡️

<!-- nav:end -->

---
**Sources:** Lecture handout, Sec. 4.1–4.6 · TI DDC232 datasheet SBAS331D
