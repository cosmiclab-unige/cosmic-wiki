# PVDF materials

> **TL;DR** — Our sensors use **PVDF** (polyvinylidene fluoride) or its copolymer **P(VDF-TrFE)** (with trifluoroethylene). These are flexible, thin piezoelectric polymers. Their $d_{33}$ is negative and on our printed sensors lies in the tens of pC/N. They are also pyroelectric.

## PVDF vs P(VDF-TrFE)

| | PVDF | P(VDF-TrFE) |
|---|---|---|
| Form | commercial films (stretched and poled) | solution or ink. It can be **screen-printed** and cured. |
| Piezoelectric phase | β-phase, obtained by mechanical stretching plus poling | the β-phase forms directly after a short thermal curing step (≈110 °C on our process) |
| Use in the lab | commercial-film sensors | screen-printed e-skin patches ([Screen-Printed E-Skin](Screen-Printed-E-Skin)) |

*The PVDF column summarises general knowledge. Add references and lab-specific suppliers here.*

## Properties that matter for the electronics

| Property | Typical value / note | Consequence |
|---|---|---|
| $d_{33}$ | **negative**. About −20 to −35 pC/N averaged over our printed palm sensors (preload-dependent). We use **25 pC/N** as a round number. | ~25 pC per newton → pC-level signals |
| Relative permittivity $\varepsilon_r$ | ≈ 10–12 | with mm² taxels and µm films → **tens of pF** |
| Film thickness $t_f$ | a few µm (printed). Take the real value from the sensor characterisation. | sets $C_p = \varepsilon_0\varepsilon_r A / t_f$ |
| Leakage resistance $R_p$ | GΩ and above | the charge from a static force eventually leaks away |
| Pyroelectricity | charge from temperature changes | slow spurious signals. See [Charge Amplifier](Charge-Amplifier). |

## Poling

The film becomes piezoelectric only after **poling**. For the printed patches this is **hysteresis poling**: an alternating field of 2–10 Hz at **100 MV/m**, about twice the coercive field. Poling is also a failure point. Shorts between the top and bottom electrodes can burn tracks during poling (see [Screen-Printed E-Skin](Screen-Printed-E-Skin#known-fabrication-issues)).

## See also

- [Piezoelectricity Basics](Piezoelectricity-Basics)
- [Sensor Characterization (d33)](Sensor-Characterization-d33)

<!-- nav:start -->

<sub>📍 PVDF Tactile Sensing · page 2 of 7</sub>

⬅️ **Previous:** [Piezoelectricity Basics](Piezoelectricity-Basics) &nbsp;·&nbsp; **Next:** [Screen-Printed E-Skin](Screen-Printed-E-Skin) ➡️

<!-- nav:end -->

---
**Sources:** [Fares et al., Sensors 2020](https://doi.org/10.3390/s20041160) · Lecture handout, Sec. 1
