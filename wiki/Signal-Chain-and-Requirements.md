# Signal chain and requirements

> **TL;DR** — The e-skin chain is: force → elastomer → PVDF taxel → charge → interface electronics → digital samples → processing / embedded ML. The interface electronics must turn **pC charges on tens-of-pF sources** into numbers. It must not lose the charge to cables, it must handle bipolar signals, and it must scale to tens of channels.

```mermaid
flowchart LR
  F["Contact force"] --> E["Elastomer cover"] --> S["PVDF taxel<br/>Q ≈ |d33|·κ·F"]
  S --> AFE["Analog front-end<br/>charge amp / TIA / switched integrator"]
  AFE --> ADC["ADC"] --> MCU["MCU / FPGA<br/>acquisition firmware"]
  MCU --> P["Processing<br/>force reconstruction, features"]
  P --> ML["Embedded ML<br/>classification, slip, texture..."]
  MCU --> PC["Host PC<br/>logging, datasets"]
```

## Requirements

| Requirement | Value | Electrical consequence |
|---|---|---|
| Detectable force | 0.01–10 N | 0.25–250 pC (with 25 pC/N) |
| Bandwidth | < 1 Hz – 1 kHz | ≥ 2 kSPS per channel. Low cut-off ≤ 1 Hz. |
| Channels | 32/64 per patch | integrated multichannel front-end |
| Low power, small size | wearable / robot-mounted | no discrete amplifier per channel |
| Real time | closed-loop use | latency of a few samples |
| Dynamic range | ≥ 1000:1 (60 dB) + margin | ≥ 12–14 effective bits |
| Polarity | loading +, unloading − | bipolar input or an offset ("pedestal") |

## The readout options at a glance

All of the circuits below keep the sensor at **virtual ground**, so the cable capacitance does not steal charge. What changes is the feedback element:

| Readout | Measures | Page |
|---|---|---|
| Voltage across the sensor | $Q/(C_p+C_c)$, high-passed at tens to hundreds of Hz | [Voltage Readout](Voltage-Readout) (don't) |
| Charge amplifier | $Q/C_f$ ∝ force above $f_L$ | [Charge Amplifier](Charge-Amplifier) |
| Transimpedance | $R\thinspace i_s$ ∝ dF/dt | [Transimpedance Amplifier](Transimpedance-Amplifier) |
| Switched integrator | ΔQ per window. Force by summing. | [Switched Integrator and DDC232](Switched-Integrator-and-DDC232) |

How to pick one: [Choosing a Readout](Choosing-a-Readout). The boards we actually build: [Interface Boards](Interface-Boards).

<!-- nav:start -->

<sub>📍 Interface Electronics · page 1 of 10</sub>

⬅️ **Previous section (PVDF Tactile Sensing):** [Elastomer Encapsulation](Elastomer-Encapsulation) &nbsp;·&nbsp; **Next:** [Voltage Readout](Voltage-Readout) ➡️

<!-- nav:end -->

---
**Sources:** Lecture handout, Sec. 1.3
