# Voltage readout (and why not to use it)

> **TL;DR** — Connecting a piezo sensor straight to an oscilloscope or a high-impedance ADC gives (1) a sensitivity that depends on the cable and (2) a high-pass with $f_L$ of tens to hundreds of Hz. Static and slow forces disappear. Use a virtual-ground readout instead.

## Problem 1: the cable steals charge

$C_c$ is in parallel with $C_p$, so the charge is shared:

$$V = \frac{Q}{C_p + C_c}$$

For 1 N (25 pC) and $C_p$ = 50 pF you read 0.5 V without a cable, but only **0.17 V** with 1 m of 100 pF/m cable.

## Problem 2: the instrument discharges the sensor

With an instrument input resistance $R_{in}$ (1 MΩ direct, 10 MΩ with a ×10 probe):

$$\frac{V(s)}{Q(s)} = \frac{1}{C_p + C_c}\cdot\frac{s\tau}{1+s\tau},\qquad \tau = R_{in}(C_p+C_c)$$

- The **level** depends on the cable.
- The $s\tau/(1+s\tau)$ factor is a **high-pass** with $f_L = 1/(2\pi\tau)$.

With $R_{in}$ = 10 MΩ, $\tau$ ranges from 0.5 ms (50 pF) to 5.5 ms (550 pF), i.e. $f_L$ ≈ **300 Hz down to 30 Hz**. With a 1 MΩ input it is 10× worse.

![Voltage readout](images/voltage_readout.svg)

> The high-pass is there **even with the scope in DC coupling**. It is not created by the instrument, but by the fact that the source is a charged capacitance.

Getting $f_L$ = 1 Hz with 150 pF would need $R_{in}$ ≈ 1 GΩ, with all the related noise, bias-current and cable-dependence problems.

## What to do instead

Use a [Charge Amplifier](Charge-Amplifier). The same step read by a charge amplifier ($C_f$ = 100 pF) gives 250 mV for every cable and does not decay in milliseconds:

![Voltage vs charge](images/voltage_vs_charge.svg)

<!-- nav:start -->

<sub>📍 Interface Electronics · page 2 of 10</sub>

⬅️ **Previous:** [Signal Chain and Requirements](Signal-Chain-and-Requirements) &nbsp;·&nbsp; **Next:** [Charge Amplifier](Charge-Amplifier) ➡️

<!-- nav:end -->

---
**Sources:** Lecture handout, Sec. 2
