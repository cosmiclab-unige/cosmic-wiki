# Contact mechanics model

> **TL;DR** — With an elastomer cover on top of the taxel, only a fraction $\kappa \le 1$ of the applied force reaches the sensor: $Q = -d_{33}\thinspace \kappa\thinspace F$. $\kappa$ depends on the taxel radius, the cover thickness and the contact radius, which grows with force. To extract $d_{33}$ from a measurement you must invert this model.

## The model

The model by Seminara et al., used in [Fares et al. 2020](Paper-Notes-Fares-2020), treats a rigid spherical indenter of radius $R$ pressing on an elastic layer of thickness $h$ that is bonded to a rigid substrate:

$$Q = -d_{33}\thinspace \kappa\thinspace F,\qquad \kappa = \frac{3}{2}\left(\frac{r_T}{h}\right)^2 \sigma\negthinspace \left(\frac{a}{h},\frac{r_T}{h}\right)$$

| Symbol | Meaning |
|---|---|
| $r_T$ | taxel (electrode) radius |
| $h$ | thickness of the protective elastomer |
| $a$ | radius of the contact imprint (grows with force) |
| $\sigma$ | dimensionless stress-concentration factor: the average stress on the taxel normalised to $3F/(2\pi h^2)$. It is computed numerically (FEM, COMSOL) as a function of $a/h$ and $r_T/h$. |

The contact radius comes from Hertz theory:

$$a^3 = \frac{3\thinspace F\thinspace R}{4\thinspace E^{\ast}},\qquad E^{\ast} = \frac{E}{1-\nu^2}$$

*(Equation reconstructed from the paper's Eq. 3. Check it against the PDF if you use it quantitatively.)*

## Typical parameters (2020 validation)

| Parameter | Value |
|---|---|
| Indenter | rigid sphere, $R$ = 4 mm |
| Cover | $E$ = 16 MPa, $\nu$ = 0.5 (incompressible), $h$ = 2.5 mm |
| Taxel | $r_T$ = 1 mm (palm), 0.5 mm (finger) |

## Assumptions to remember

- **Pure compression.** In-plane stresses $T_1$, $T_2$ are ≥ 10× smaller than $T_3$ (checked by FEM), so $d_{31}$ and $d_{32}$ are neglected.
- **Coupling.** In the validation the cover was held at its edge with double-sided tape and simply laid on the substrate. That is fine for normal indentation, but not representative of shear. A bonded cover and a model including the adhesive layers are listed as future work.
- **Preload matters.** The charge per newton depends on the static preload, both through $a$ and because the measured $d_{33}$ itself decreases with preload.

<!-- nav:start -->

<sub>📍 PVDF Tactile Sensing · page 5 of 7</sub>

⬅️ **Previous:** [Sensor Electrical Model](Sensor-Electrical-Model) &nbsp;·&nbsp; **Next:** [Sensor Characterization (d33)](Sensor-Characterization-d33) ➡️

<!-- nav:end -->

---
**Sources:** [Fares et al., Sensors 2020](https://doi.org/10.3390/s20041160), Sec. 2.3 · Lecture handout, Sec. 1.1
