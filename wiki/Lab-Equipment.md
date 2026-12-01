# Lab equipment

> Inventory of the main instruments and platforms, and the pages or repos that explain how to use them. *TODO (lab): add location, booking rules and the contact role for each item.*

## Measurement and characterisation

| Item | Model | Used for | See |
|---|---|---|---|
| Mini shaker + power amplifier | Brüel & Kjær 4810 + 2706 | sinusoidal force, d33 | [Sensor Characterization (d33)](Sensor-Characterization-d33) |
| Force transducer + conditioner | PCB Piezotronics 208C01 + 482C54 | dynamic force reference | idem |
| Laser displacement sensor | Waycon LAS TM10 | preload | idem |
| 6-axis F/T load cell | ATI (Mini40 on the LabVIEW bench) | reference force in indentation | [Indentation Tests](Indentation-Tests) |
| DAQ | NI USB-6453 and other NI DAQs | load cell, sync with interface board | [Indentation Tests](Indentation-Tests) |
| Printer indenter | Sovol SV08 (Klipper/Moonraker) | indentation and sliding | 🔒 `sovol-printer-control` |
| Cartesian robot | STM32F401 G-code controller | indentation and sliding (older) | 🔒 `cartesian-robot-fw`, 🔒 `cartesian-loadcell-gui` |
| Vibrotactile stimulator | WASP | stimulation and contact-detection experiments | 🔒 `Labview` |

## Interface electronics

See [Interface Boards](Interface-Boards): gamma/16MV1 (DDC232, 64 ch), Odino (ADS131M08, 8 ch), and the Modular Interface (in design).

## Robotic and prosthetic platforms

| Platform | Notes | Repo |
|---|---|---|
| **Hannes** prosthetic hand | two sensorised finger caps. BT and CAN control (Python, C++), Unity VR test environment. | 🔒 `Hannes_Hand_Setup` |
| AR10 robotic hand | — | — |
| Michelangelo hand | palm and little-finger e-skin patches ([Screen-Printed E-Skin](Screen-Printed-E-Skin)) | — |
| TIAGo gripper | 32-channel datasets | [Datasets](Datasets) |
| Baxter gripper | hardness classification | [Lab Publications](Lab-Publications) |
| Finger cap for human users | — | — |
| Sensorised gloves | FSR + IMU, multi-IMU (ROS nodes) | 🔒 `icecs-2024-multisensory-glove`, 🔒 `IMU_glove_Design`, 🔒 `IMU_ROS` |

## Embedded ML targets

STM32H7, GAP9, MAX78000 and Xilinx Zynq UltraScale+ (ZCU106). See [Deployment on MCU and FPGA](Deployment-on-MCU-and-FPGA).

## Software

| Tool | Used for |
|---|---|
| STM32CubeIDE / CubeMX | interface and robot firmware |
| KiCad (new), Altium (legacy boards) | PCB design |
| LabVIEW 2023 + NI-VISA / DAQmx | bench acquisition and shaker control |
| Python (numpy, pandas, PySide6, nidaqmx, pyserial) | acquisition GUIs, analysis, ML |
| Rust (egui) | live viewers and demo UIs |
| ROS Noetic (Docker) | glove and neuromorphic nodes |

<!-- nav:start -->

<sub>📍 Getting Started · page 2 of 4</sub>

⬅️ **Previous:** [Onboarding Checklist](Onboarding-Checklist) &nbsp;·&nbsp; **Next:** [Glossary and Notation](Glossary-and-Notation) ➡️

<!-- nav:end -->

---
**Sources:** org profile, repo READMEs, Fares et al. 2020. *Last surveyed 2026-12-01.*
