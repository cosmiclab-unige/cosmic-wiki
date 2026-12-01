# ADC and delta-sigma (ΔΣ) conversion

> **TL;DR** — An ADC samples in time and quantizes in amplitude. A ΔΣ ADC uses a 1-bit quantizer in a feedback loop clocked much faster than needed. **Oversampling + noise shaping + a decimation filter** turn a 1-bit bitstream into 16–24-bit words. In the DDC232 the ΔΣ converts the **integrator voltage**, not the current directly.

## What an ADC does

- **Sampling** at $f_s$. Nyquist requires $f_s \gt 2f_{max}$. Otherwise you get aliasing, so add an anti-aliasing filter.
- **Quantization** on $2^N$ levels, LSB = FS/2ᴺ. The quantization noise is $\sigma_q^2 = \text{LSB}^2/12$.

$$SNR_{ideal} = 6.02\thinspace N + 1.76\ \text{dB},\qquad \text{ENOB} = \frac{SINAD - 1.76}{6.02}$$

| Architecture | Resolution | Speed | Idea |
|---|---|---|---|
| SAR | 10–18 bit | kSPS–MSPS | binary search with an internal DAC |
| ΔΣ | 16–24 bit | Hz–kSPS (up to MSPS) | oversampling + noise shaping + digital filter |
| Pipeline | 10–16 bit | MSPS–100s MSPS | stages in cascade |
| Flash | 6–8 bit | GSPS | $2^N-1$ comparators in parallel |

## Oversampling alone

With $f_s = OSR \cdot 2f_B$, only $1/OSR$ of the quantization noise falls in band. That is +3 dB (½ bit) per doubling, which is too expensive on its own.

## First-order ΔΣ modulator

![ΔΣ blocks](images/sigma_delta_blocks.svg)

Normalised to $V_{REF}$:

$$u[n] = u[n-1] + x[n] - y[n-1],\qquad y[n] = \operatorname{sign}(u[n])$$

The loop keeps $u$ bounded, so **the average of the bitstream equals the input**. The fraction of +1s is $p_1 = (1 + x/V_{REF})/2$. For example, $x$ = 0.5 gives the pattern +1 +1 +1 −1 …

![ΔΣ circuit](images/sigma_delta_circuit.svg)

## Noise shaping

$$Y(z) = X(z) + (1 - z^{-1})E(z),\qquad |NTF(f)| = 2\left|\sin\frac{\pi f}{f_{mod}}\right|$$

The quantization noise is pushed to high frequencies:

$$\sigma_{q,\text{in-band}}^2 \approx \sigma_q^2\thinspace \frac{\pi^2}{3\thinspace OSR^3}$$

That is +9 dB per OSR doubling for first order, and +15 dB for second order.

![ΔΣ simulation](images/sigma_delta_sim.svg)

## Decimation

A digital low-pass removes the shaped noise and reduces the rate by OSR. In practice this is sincᴷ (CIC) filters followed by FIR filters. Averaging many ±1 values creates the extra bits.

## Inside the DDC232

The switched integrator does current → charge → voltage, and the ΔΣ does voltage → number. There are 16 modulators shared by 64 integrators. Data are read over `DCLK`/`DOUT`/`DVALID`, and several devices can be daisy-chained.

## Further reading

R. Schreier, G. C. Temes, *Understanding Delta-Sigma Data Converters*, IEEE Press / Wiley, 2005.

<!-- nav:start -->

<sub>📍 Interface Electronics · page 6 of 10</sub>

⬅️ **Previous:** [Switched Integrator and DDC232](Switched-Integrator-and-DDC232) &nbsp;·&nbsp; **Next:** [Choosing a Readout](Choosing-a-Readout) ➡️

<!-- nav:end -->

---
**Sources:** Lecture handout, Sec. 6
