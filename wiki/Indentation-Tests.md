# Indentation tests

> **TL;DR** — We press (and slide) an indenter on the sensorised skin while recording PVDF signals together with a 6-axis reference load cell. The current setup is a **3D printer used as a Cartesian indenter** (Klipper/Moonraker). An older setup uses a Cartesian robot with an STM32 G-code firmware. The two streams are synchronised by having the interface board clock the NI DAQ.

## Setups

| Setup | Motion | Reference force | PVDF readout | Repo |
|---|---|---|---|---|
| **Printer indenter** (current) | Sovol SV08 controlled over HTTP (Klipper/Moonraker), no firmware change | ATI 6-axis load cell + NI USB-6453 | gamma (DDC232, up to 64 ch) **or** Odino (ADS131M08, 8 ch) | 🔒 `sovol-printer-control` |
| **Cartesian robot** (older) | STM32F401 Nucleo, G-code over serial (115200 8N1) | ATI 6-axis load cell via NI-DAQmx | interface board | 🔒 `cartesian-robot-fw`, 🔒 `cartesian-loadcell-gui` |
| **Shaker** | B&K Minishaker | PCB 208C01 | charge amplifier | see [Sensor Characterization (d33)](Sensor-Characterization-d33) |

## Synchronisation

The PVDF interface MCU outputs a ~2 kHz **sample clock** to an NI DAQ PFI input. The DAQ is armed first, then the MCU is started. Rows of the two streams are matched by sample index.

> ⚠️ Analog simultaneity of the two streams is **not yet validated** (per the `sovol-printer-control` README).

## Typical trial

1. **Approach:** move down in Z until the load cell reads the target $|F_z|$ (within a tolerance band).
2. **Indent and hold** (for example 2 s), or **indent + slide** in X at 100–400 mm/s.
3. **Lift.**
4. Repeat for N trials. Trials are defined in JSON sequences (see `docs/TRIAL_PROGRAMS.md` in the printer repo).

The printer runs imposed-Z cycles, not closed-loop constant force.

## Output files (cartesian GUI)

```
data/experiments/Fz_1N_V_100mm-s_X_20mm/
  run_0001.json
  trial_0001_attempt_0001/
    ..._loadcell.csv   # ai0-5 V, Fx Fy Fz Tx Ty Tz, bias
    ..._piezo.csv      # MCU timestamp + per-channel values
    ..._metadata.json  # incl. piezo_integrity (gap / rollover checks)
```

## Interpreting the result

- Expected PVDF response to a trapezoidal indentation depends on the readout. See [Transimpedance Amplifier](Transimpedance-Amplifier#same-force-different-readings).
- If the output decreases during the hold, possible causes are viscoelastic relaxation of the cover or the material, an electronic high-pass ($R_fC_f$), or a baseline error in force reconstruction. Repeat with different readouts or time constants: an electronic effect scales with $\tau_f$, a material effect does not.

## Safety and practical notes

- The cartesian firmware has **no stop command**, and "Disconnect" in the GUI does *not* stop motion. Keep the power switch at hand.
- Printer: respect the configured work area and use the safe-homing macro in the repo `config/`.
- Both GUIs have a `--demo` / no-hardware mode. Try it first.

*TODO (lab):* indenter tips available, mounting of skin samples, typical force and speed ranges per experiment type.

<!-- nav:start -->

<sub>📍 Experimental Setups · page 1 of 2</sub>

⬅️ **Previous section (Embedded Machine Learning):** [Deployment on MCU and FPGA](Deployment-on-MCU-and-FPGA) &nbsp;·&nbsp; **Next:** [d33 Measurement Protocol](d33-Measurement-Protocol) ➡️

<!-- nav:end -->

---
**Sources:** sovol-printer-control, cartesian-loadcell-gui, cartesian-robot-fw READMEs · Lecture handout, Exercise 7. *Last surveyed 2026-12-01.*
