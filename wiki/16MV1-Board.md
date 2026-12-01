# 16MV1 board (DDC232, 64 channels)

> **TL;DR** — 64-channel e-skin acquisition board: 2 × DDC232, an STM32H7 MCU, and an FT232H USB link. Since the DDC232 is unipolar, each input gets a constant **offset current** (≈ 315 nA through 13 MΩ) to read bipolar piezo signals. Subtract the resulting **pedestal** (baseline) before summing samples. With range 7 the noise is ≈ 2 fC per sample, which is ≈ 75 µN of force.

> ⚠️ Values here come from schematic v1.4 as used in the lecture. **Check them against the current schematic and firmware.** Design files, BOMs and firmware: [gamma-interface](https://github.com/cosmiclab-unige/gamma-interface) (current revision v1.5.1). See also [Interface Boards](Interface-Boards) and [Acquiring Data](Acquiring-Data).

## Block diagram

```mermaid
flowchart LR
  S["PVDF taxels<br/>FH12 flat cable"] --> D1["DDC232 #1<br/>32 ch"]
  S --> D2["DDC232 #2<br/>32 ch"]
  REF["REF3040 4.096 V"] --> RC["RC filter"] --> BUF["OPA2350 buffer"] --> D1 & D2
  BUF --> OFF["13 MΩ per input<br/>offset current"]
  OFF --> D1 & D2
  MCU["STM32H7<br/>CLK, CONV, range"] --> D1 & D2
  D1 & D2 -- DVALID / DCLK / DOUT --> MCU
  MCU --> USB["FT232H USB"] --> PC["Host PC"]
```

## Offset current: reading bipolar signals

The DDC232 accepts practically only one sign of charge. Each input is tied through **13 MΩ** to $V_{REF,CURR}$ (the OPA2350-buffered REF3040). Because the input is a virtual ground:

$$I_{off} = \frac{4.096\ \text{V}}{13\ \text{M}\Omega} \approx 315\ \text{nA},\qquad Q_{off} = I_{off}\thinspace t_{int} \approx 157\ \text{pC at } t_{int} = 500\ \mu\text{s}$$

![Offset injection](images/offset_16mv1.svg)

With **range 7** (350 pC), the pedestal sits at ≈ 45 % of full scale. A zero input gives code 4096 (`0x01000`, a built-in offset of ≈ 0.4 % FS for the negative range, datasheet Table 12), so the rest code is ≈ 4096 + 0.45 × 2²⁰ ≈ **476 000** at 20 bit (≈ 29 700 with the 16-bit words used in the lab). A 50 fC ramp sample adds only ≈ 150 LSB on top. The signal can swing ±157 pC per window, i.e. $|\dot F|$ up to ~12 000 N/s.

Notes:

- The resistor does **not** discharge the sensor (virtual ground). It only adds a known current.
- The offset depends on $V_{REF,CURR}$, the resistor tolerance and temperature. **Always estimate the baseline at rest.**
- The 13 MΩ resistor adds ≈ 36 fA/√Hz of thermal current noise.
- Pedestal constraint: $Q_{off}$ < FSR gives $t_{int}$ < 1.1 ms (range 7). In practice use about half of that.

## Voltage reference

The full scale is proportional to $V_{REF}$, so reference noise and drift become measurement error. The board follows the datasheet scheme: **REF3040 → RC filter → OPA2350 buffer**.

## Numerical budget (range 7, t_int = 500 µs)

| Quantity | Value |
|---|---|
| LSB (20 bit) | 350 pC / 2²⁰ ≈ 0.33 fC |
| DDC232 rms noise $\sigma_n$ | 5.3 ppm × 350 pC ≈ 1.9 fC |
| 13 MΩ thermal noise | ≈ 0.6 fC |
| Total per sample | ≈ 2 fC |
| Force resolution per sample (κ = 1) | ≈ 75 µN |
| Dynamic range (FSR/σ) | ≈ 105 dB |
| Minimum force 0.01 N (0.25 pC) | ≈ 130× the noise |

The bottleneck is **front-end noise, offset stability and input parasitic capacitance**, not quantization.

### The LSB is smaller than the noise. So what?

- The last 2–3 bits are noise. Effective resolution ≈ 17.5 bit rms; noise-free ≈ 14.8 bit.
- Quantization adds only LSB/√12 ≈ 0.1 fC.
- The noise acts as **dither**: averaging N samples improves resolution below 1 LSB.

> **Rule of thumb:** choose an LSB a few times smaller than the analog noise. Beyond that, extra bits only cost data rate.

## In the lab: 16-bit instead of 20-bit words

**We collect data with the DDC232 in 16-bit output mode.** It is selected by the `Format` bit of the configuration register (`Format` = 1: 20 bit; `Format` = 0: 16 bit).

The integrator, the ΔΣ modulator and the digital filter are unchanged. In the words of the datasheet (Table 12): *"when Format = 0, the lower 4 bits are truncated so that only 16 bits are used. Note that the LSB size is 16 times bigger."* So the analog noise $\sigma_n$, the full scale, the pedestal and the bandwidth do **not** change. Only the quantization step changes, and with it the quantization noise added on top of $\sigma_n$.

- Truncation (instead of rounding) shifts the output down by ½ LSB on average. This constant is removed together with the baseline $\hat y_0$.
- The built-in offset for negative inputs is the same in both formats (≈ 0.4 % FS): a zero input gives code `0x01000` at 20 bit and `0x0100` at 16 bit.

Range 7 (FSR = 350 pC), $\sigma_n$ = 1.9 fC (values also checked by Monte Carlo):

| Quantity | 20 bit | 16 bit |
|---|---|---|
| LSB = FSR / 2^N | 0.33 fC | 5.34 fC |
| Quantization noise LSB/√12 | 0.10 fC | 1.54 fC |
| Total noise $\sigma = \sqrt{\sigma_n^2 + \text{LSB}^2/12}$ | 1.90 fC | 2.45 fC (+29 %) |
| $\sigma_n$ in LSB | 5.7 | 0.36 |
| Force resolution per sample (κ = 1) | 75 µN | 98 µN |
| Effective resolution log₂(FSR/σ) | 17.5 bit | 17.1 bit |
| ENOB = log₂(FSR / (σ√12)) | 15.7 bit | 15.3 bit |
| Noise-free bits log₂(FSR / 6.6σ) | 14.8 bit | 14.4 bit |
| Minimum force 0.01 N (0.25 pC) | 750 LSB | 47 LSB |
| Ramp 4 N/s, 50 fC per window | 150 LSB | 9.4 LSB |
| Pedestal 157 pC (code at rest) | ≈ 476 000 | ≈ 29 700 |

![20-bit vs 16-bit output words](images/bits_16_vs_20.svg)

*Left: baseline-subtracted samples, sensor at rest and then a 4 N/s ramp (50 fC per window). At 16 bit the samples fall on a few levels 5.3 fC apart. Right: rms error of the average of M samples of a constant input. At 16 bit averaging stops at ≈ 0.1 fC.*

### Effective number of bits

Don't confuse the two figures of merit in the table:

- **Effective resolution** log₂(FSR/σ) is what TI uses in its datasheets.
- **ENOB** compares the measured noise with an ideal converter, whose noise is LSB/√12. An ideal N-bit ADC therefore has ENOB = N exactly.

They differ by the constant log₂√12 ≈ 1.8 bit, which is why the "effective resolution" (17.5 bit) can exceed 16 bit. In ENOB terms the DDC232 in 20-bit mode is a ≈ 15.7-bit converter: its last 4 bits are already analog noise. **Dropping them costs ≈ 0.4 bit, not 4 bit.**

### The noise is only a partial dither

The signals of interest are still many LSB: the minimum force is 47 LSB and the pedestal is about half of the 2¹⁶ codes. But a 4 N/s ramp gives only ≈ 9 LSB per window (150 at 20 bit). At rest, most samples give the same code, and only occasionally the one above or below.

At 16 bit $\sigma_n$ ≈ 0.36 LSB, so the quantization error is no longer uncorrelated with the input. The mean of many samples is pulled towards the nearest code. For Gaussian noise and rounding, the bias of the mean is approximately

$$b(x) \approx \frac{\text{LSB}}{\pi} e^{-2\pi^2\sigma_n^2/\text{LSB}^2} \sin\left(\frac{2\pi x}{\text{LSB}}\right)$$

with a maximum of ≈ 0.027 LSB ≈ 0.14 fC for $\sigma_n$ = 0.36 LSB. Only the first harmonic is kept, which is enough for $\sigma_n$ ≳ 0.3 LSB. Averaging M samples of a constant input therefore improves as $\sigma/\sqrt{M}$ only down to this floor, reached at M ≈ 300. At 20 bit the floor is $e^{-2\pi^2 \cdot 5.7^2}$ times smaller, so in practice it does not exist.

### Consequence for the rebuild by summation

The baseline $\hat y_0$ is estimated by averaging samples at rest, so it carries the bias $b$ of the rest level. If the level shifts slightly after an event (leakage drift, temperature), the bias changes too. The difference δ is summed at every window and becomes a drift δ/$t_{int}$ (see [Switched Integrator and DDC232](Switched-Integrator-and-DDC232#choosing-t_int)).

Worst case: δ ≈ 0.14 fC, so 0.14 fC / 500 µs ≈ 0.3 pC/s, or about 11 mN/s with 25 pC/N. That is the same as a 0.3 pA change in the offset current, so in practice it is usually hidden by the drift of the pedestal itself.

### Why use 16 bit, then?

- On the DDC232CK the 20-bit word has only 19 bits with no missing codes, while the 16-bit word has all 16. The last bit of the 20-bit word is not even guaranteed to be monotonic, and it is noise anyway.
- Each sample fits in one 16-bit word (`uint16`), with no 20-bit packing in the firmware.
- The DDC232 serial readout takes 20 % less time (the datasheet calls it *"useful in multichannel systems requiring only 16 bits of resolution"*), and the USB link carries 20 % fewer bits: 64 × 2 kSPS × 16 bit ≈ 2.0 Mbit/s instead of 2.6 Mbit/s.
- $\sigma_n$ = 1.9 fC is the datasheet value with 50 pF at the input. With the real sensor, the cable and the 13 MΩ resistor, the analog noise is larger and the quantization penalty smaller: with 150 pF at the input (sensor + 1 m of cable) the datasheet gives 2.52 fC and the penalty drops to +17 %; with 330 pF, 3.5 fC and +9 %.

> **Bottom line:** 16-bit words put the DDC232 at the edge of the rule of thumb (LSB ≈ 2.8 $\sigma_n$): about 30 % more noise per sample and 0.4 effective bits fewer. That is fine for force profiles. It starts to matter for very small or very slow events rebuilt by long sums, where the partial dither leaves a bias that the sum turns into drift.

<!-- nav:start -->

<sub>📍 Interface Electronics · page 9 of 10</sub>

⬅️ **Previous:** [Interface Boards](Interface-Boards) &nbsp;·&nbsp; **Next:** [Acquiring Data](Acquiring-Data) ➡️

<!-- nav:end -->

---
**Sources:** Lecture handout, Sec. 4.6–4.10 and "In the lab: 16-bit instead of 20-bit words" · 16MV1 schematic v1.4 (internal)
