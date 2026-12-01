# Interface boards

> **TL;DR** — The workhorse is the **16MV1 ("gamma") board**: 64 channels from 2 × DDC232, an STM32H742 and USB. Its design files and firmware are in [gamma-interface](https://github.com/cosmiclab-unige/gamma-interface). The next generation is the **Modular Interface**, a stack of boards on a shared bus with TIAs close to the sensor. It is in design. Finger-mounted boards bring the front-end next to the taxels to cut input capacitance.

🔒 = private repo (org members only).

## Generations

| Gen | Board | Front-end | MCU / link | Status | Where |
|---|---|---|---|---|---|
| G0 | "ElettronicaDiControllo" v1.1 (Altium) | — | — | legacy | `gamma-interface/Old_versions/v1.1` |
| G1 | **14MV1** v1.2 | 2 × DDC232 (64 ch), REF3040 + OPA2350 | no MCU on the BOM. FT232RL USB-UART + BLE module. | legacy (≈2020) | `gamma-interface/Old_versions/v1.2` |
| G2 | **16MV1** v1.3 → v1.4.x → **v1.5.1** ("gamma") | 2 × DDC232 (64 ch), offset-current injection | **STM32H742**, FT232H USB, USB-C | **in use** | [gamma-interface](https://github.com/cosmiclab-unige/gamma-interface) |
| side | MAX78000 interface board | — | MAX78000 (MCU with CNN accelerator) | design files not on GitHub | 🔒 `interface-pvdf-max78000-pcb` |
| side | "Odino" | ADS131M08 (8 differential ch, per-channel gain) | NUCLEO-H753ZI | used with the printer indenter | see [Indentation Tests](Indentation-Tests) |
| G3 | **Modular Interface** | TIA finger PCB → acquisition shield (ADC TBD) | STM32H7 shelf + baseboard (USB-C, LiPo) | **in design** | 🔒 [modular-interface](https://github.com/cosmiclab-unige/modular-interface) |
| finger | DDC finger cap | DDC118 (8 ch) | — | in design | 🔒 `fingercap-ddc-pcb` |
| finger | TIA finger board | TIA | — | in design | 🔒 `pcb-finger-tia-pvdf` |

> *Older names* "alpha" and "beta" also appear in lab material. *TODO: map alpha/beta/gamma onto 14MV1/16MV1 versions.*

## 16MV1 / gamma (current)

- **Front-end:** 2 × DDC232CK, 64 channels, range set by configuration word. Theory: [Switched Integrator and DDC232](Switched-Integrator-and-DDC232). Board-level analysis (offset current, noise budget): [16MV1 Board](16MV1-Board).
- **Reference:** REF3040 (4.096 V) → RC filter → OPA2350 buffer.
- **MCU:** STM32H742VGT6 at 480 MHz. Timers generate DDC `CLK` and `CONV`. SPI reads the data on `DVALID`.
- **Connectors:** 4 × Hirose FH12 18-pin FFC (16 channels each). FFC adapter boards are in 🔒 `flat-connectors-pcbs`.
- **Link to PC:** UART at **3 Mbaud** through FT232H → USB-C.
- **Schematics:** `gamma-interface/Schematics/16MV1 v1.5.1 Schematics.PDF`, plus older versions and BOMs in `Old_versions/`.
- STM32 programming pinout: `OT Bioelettronica STM32 programming interface.docx` in the same repo.

Acquisition firmware and host software: see [Acquiring Data](Acquiring-Data).

## Modular Interface (next generation)

From the 🔒 [modular-interface](https://github.com/cosmiclab-unige/modular-interface) README:

- Same-size boards ("shelves") stack in any order on **one bus**: SPI, I²C, UART, USB and power rails.
- **Baseboard:** USB-C (power + data via FTDI or the MCU's native USB), LiPo charger / power-path, positive and negative analog rails. Work happens on branch `dev/Celeste` of 🔒 `modular-interface-baseboard`.
- **MCU shelf:** STM32H7 (🔒 `modular-interface-mcu-stm32h7`, firmware in 🔒 `modular-interface-fw-stm32h7` + 🔒 `modular-interface-fw-common`).
- **Shields** share SPI, clock and sync. Each has its own CS/IRQ (set by jumpers) and an ID EEPROM. Template: 🔒 `modular-interface-template`.
- **First application:** a PVDF finger. **TIAs < 10 cm from the sensors**, with passive filtering only, so that no regulator heats the pyroelectric PVDF. The ADC sits on the acquisition shield.
- Clone with `git clone --recurse-submodules`.
- Status: first iteration. The stack connector and ADC are not chosen yet. Progress is tracked on the org project board "Modular Interface development".

## Why finger-mounted front-ends?

The input-referred noise grows with the total input capacitance, $q_n \approx e_n(C_s + C_f)$ (see [Charge Amplifier](Charge-Amplifier#noise-why-parasitic-capacitance-matters)). Long FFC cables from the fingertip to a remote board add capacitance and pick-up. Putting the DDC or TIA on the finger keeps $C_s$ close to $C_p$.

## Other hardware repos

- 🔒 `Multiplexer-design`: an **I²C** multiplexer (TCA9548A) board used for multi-IMU setups. It is *not* an analog front-end mux.
- 🔒 `interface-electronics-pcb`: README only.

<!-- nav:start -->

<sub>📍 Interface Electronics · page 8 of 10</sub>

⬅️ **Previous:** [Choosing a Readout](Choosing-a-Readout) &nbsp;·&nbsp; **Next:** [16MV1 Board](16MV1-Board) ➡️

<!-- nav:end -->

---
**Sources:** gamma-interface (BOMs, schematics, firmware), modular-interface README, org members profile. *Last surveyed 2026-12-01.*
