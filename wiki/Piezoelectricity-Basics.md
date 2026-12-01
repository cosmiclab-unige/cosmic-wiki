# Piezoelectricity basics

> **TL;DR** — A poled PVDF film compressed along its thickness produces a charge proportional to the normal stress, $Q = A\thinspace d_{33}\thinspace \bar T_3$. Ideally $Q = |d_{33}|\thinspace F$ (about 25 pC/N for our sensors). A piezoelectric sensor measures **changes** of force, not static force.

## Axes and poling

During fabrication the film is **poled**: a strong electric field aligns its molecular dipoles normal to the film surface. By convention this direction is **axis 3**. Electrodes are deposited on the two faces of the film, perpendicular to axis 3. Each sensing element (**taxel**, from *tactile element*) is a circular electrode with radius $r_T$ and area $A = \pi r_T^2$.

## Constitutive relation (thickness mode)

When the film is compressed along axis 3 (**thickness mode**):

$$D_3 = d_{33}\thinspace T_3$$

| Symbol | Meaning | Unit |
|---|---|---|
| $T_3$ | normal stress along axis 3. Negative in compression. | Pa = N/m² |
| $D_3$ | electric displacement, i.e. the charge per unit area on the electrodes | C/m² |
| $d_{33}$ | piezoelectric charge coefficient. The first index is the direction of the electric quantity, the second the direction of the stress. **Negative for PVDF.** | pC/N |

In general $D_3 = d_{31}T_1 + d_{32}T_2 + d_{33}T_3$. On our e-skin, FEM shows that the in-plane stresses $T_1$ and $T_2$ are at least an order of magnitude smaller than $T_3$ under normal indentation, so only the $d_{33}$ term is kept ([Fares et al. 2020](Paper-Notes-Fares-2020)).

## From stress to charge

Integrating $D_3$ over the electrode gives the charge:

$$Q = \pi r_T^2\thinspace d_{33}\thinspace \bar T_3$$

where $\bar T_3$ is the normal stress **averaged over the taxel**. If the whole compressive force $F \gt 0$ reaches the electrode uniformly, then $\bar T_3 = -F/A$ and

$$Q = -d_{33}F = |d_{33}|\thinspace F \quad\text{(ideal case)}.$$

On the real skin a protective elastomer layer spreads the force, so only a fraction $\kappa \le 1$ of it reaches the taxel. See [Contact Mechanics Model](Contact-Mechanics-Model).

## Things to keep in mind

- **A static force is not measured.** A constant force produces a constant charge, which leaks away through any resistance connected to the sensor. Any readout circuit eventually loses it. To measure static loads you need a resistive or capacitive sensor.
- **The signal is bipolar.** The current $i_s = dq/dt$ is positive while loading and negative while unloading.
- **PVDF is also pyroelectric.** A temperature change, such as touch by a warm finger, generates charge. These slow signals reach the output if the readout's low cut-off frequency is very low.
- **$d_{33}$ is not a constant.** On our sensors it decreases with preload and varies from sensor to sensor. See [Sensor Characterization (d33)](Sensor-Characterization-d33).

## See also

- [PVDF Materials](PVDF-Materials)
- [Sensor Electrical Model](Sensor-Electrical-Model)

<!-- nav:start -->

<sub>📍 PVDF Tactile Sensing · page 1 of 7</sub>

⬅️ **Previous section (Getting Started):** [Reading List](Reading-List) &nbsp;·&nbsp; **Next:** [PVDF Materials](PVDF-Materials) ➡️

<!-- nav:end -->

---
**Sources:** Interface-electronics lecture handout, Sec. 1.1 ([lezione-elettronica-interfaccia-piezo](https://github.com/cosmiclab-unige/lezione-elettronica-interfaccia-piezo)) · [Fares et al., Sensors 2020](https://doi.org/10.3390/s20041160)
