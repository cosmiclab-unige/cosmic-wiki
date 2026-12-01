# Screen-printed e-skin

> **TL;DR** — Our e-skin patches are P(VDF-TrFE) taxels screen-printed on a flexible PET foil. The stack is bottom electrode, piezo layer, top electrode, silver interconnects, and a UV lacquer. A soft elastomer cover goes on top. Most defects come from electrode spacing and substrate shrinkage during the thermal steps.

## Layer stack

From bottom to top ([Fares et al. 2020](Paper-Notes-Fares-2020), Sec. 2.1):

1. **Substrate**: Melinex® ST 725 PET foil (DuPont Teijin Films), 175 µm, transparent and flexible, DIN A4/A3 sheet.
2. **Bottom electrodes**: circular, one per taxel.
3. **P(VDF-TrFE)** screen-printed, followed by a short **curing step at 110 °C**, which forms the piezoelectric β-phase.
4. **Top electrodes**: PEDOT:PSS, silver or carbon were evaluated. **Silver** was chosen as the best compromise between resolution, conductivity and electrode performance.
5. **Silver interconnects** (tracks to the connector).
6. **UV-curable lacquer** for protection.
7. **Poling**: hysteresis poling, 2–10 Hz, 100 MV/m.
8. **Cutting**: laser (Trotec Speedy 300).

For use and for testing, an **elastomer protective cover** (PDMS-type, $E$ ≈ 16 MPa, $\nu$ = 0.5, thickness $h$ = 2.5 mm) is placed over the patch. It spreads the force, see [Contact Mechanics Model](Contact-Mechanics-Model).

Printing used a Thieme LAB 1000 screen printer.

## Patch layouts (2020 batch)

| Layout | Target | Taxels | Taxel Ø | Pitch / area |
|---|---|---|---|---|
| A | generic | 4 × 2 = 8 | 2 mm | 1 cm pitch, 2.1 × 1.1 cm² |
| B | generic | 8 | 2 mm | 1.1 cm pitch, 2.1 × 1.1 cm² |
| C | Michelangelo hand, palm | 12 | 2 mm | — |
| D | generic | 2 × (4 × 2) = 16 | 2 mm | 0.9 cm pitch, 0.9 × 2.7 cm² |
| E | Michelangelo hand, little finger | 4 | 1 mm | 1.1 cm square |

## Known fabrication issues

Inspected with a flatbed scanner (Epson Perfection V800) and optical microscopes:

| Defect | Cause | Impact |
|---|---|---|
| Top-electrode defects | solvents in the ink | mostly cosmetic. Sensors still worked. |
| Burned / interrupted tracks | top–bottom electrode shorts (too small spacing) burn during **high-voltage poling** | dead taxels |
| Short circuits | small gaps plus **shrinkage of the A3 substrate** during the thermal steps | position-dependent yield: patches in the sheet's central "sweet spot" had more working sensors |

**Lesson:** use smaller fabrication substrates, or keep critical patches in the sweet spot. Some of the sensor-to-sensor spread in $d_{33}$ is attributed to local differences in layer thickness, sensor radius and poling.

## Integration notes

- Cables, traces and connectors add capacitance in parallel with the sensor. This matters for noise, see [Charge Amplifier](Charge-Amplifier#noise-why-parasitic-capacitance-matters).
- Elastomer pouring and encapsulation: see [Elastomer Encapsulation](Elastomer-Encapsulation).
- Flat-cable adapters from the patch to the interface board: 🔒 `flat-connectors-pcbs` (see [Interface Boards](Interface-Boards)).

<!-- nav:start -->

<sub>📍 PVDF Tactile Sensing · page 3 of 7</sub>

⬅️ **Previous:** [PVDF Materials](PVDF-Materials) &nbsp;·&nbsp; **Next:** [Sensor Electrical Model](Sensor-Electrical-Model) ➡️

<!-- nav:end -->

---
**Sources:** [Fares et al., Sensors 2020](https://doi.org/10.3390/s20041160), Sec. 2.1, 3.1, 4
