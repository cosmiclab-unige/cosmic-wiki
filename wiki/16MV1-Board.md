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

With **range 7** (350 pC), the pedestal sits at ≈ 45 % of full scale. The rest code is ≈ 0.45 × 2²⁰ ≈ **472 000**. A 50 fC ramp sample adds only ≈ 150 LSB on top. The signal can swing ±157 pC per window, i.e. $|\dot F|$ up to ~12 000 N/s.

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
- With 16-bit words the LSB (5.3 fC) would exceed the noise, and the total noise would be ≈ 30 % worse.

> **Rule of thumb:** choose an LSB a few times smaller than the analog noise. Beyond that, extra bits only cost data rate.

<!-- nav:start -->

<sub>📍 Interface Electronics · page 9 of 10</sub>

⬅️ **Previous:** [Interface Boards](Interface-Boards) &nbsp;·&nbsp; **Next:** [Acquiring Data](Acquiring-Data) ➡️

<!-- nav:end -->

---
**Sources:** Lecture handout, Sec. 4.6–4.10 · 16MV1 schematic v1.4 (internal)
