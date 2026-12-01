# Deployment on MCU and FPGA

> 🚧 **Stub.** *TODO (lab):* how-to guides per target, with measured latency, memory and energy.

## Targets and toolchains seen in our repos

| Target | Toolchain | Example repo |
|---|---|---|
| STM32H7 | STM32CubeIDE / HAL, hand-written C inference | [Force_recontruction_algorithm](https://github.com/cosmiclab-unige/Force_recontruction_algorithm), [hardness classification](https://github.com/cosmiclab-unige/Embedded-real-time-objects-hardness-classification-for-robotic-grippers) |
| STM32 (NAS-constrained, e.g. 2 MB Flash / 512 KB RAM) | PyTorch → ONNX (+ onnxruntime quantisation) | [hardware-aware-nas-imu](https://github.com/cosmiclab-unige/hardware-aware-nas-imu) |
| GAP9 (GreenWaves) | GAP SDK, NNTool, AutoTiler, GVSOC simulator | 🔒 `iscas2025-gap9` |
| Xilinx Zynq UltraScale+ ZCU106 | hls4ml + Vivado HLS 2018.2–2020.1 (Vitis HLS did not work) | [sie2024-FPGA-CRNN](https://github.com/cosmiclab-unige/sie2024-FPGA-CRNN) |
| FPGA (real-time texture demo) | Rust UI, serial link at 3 Mbaud | 🔒 `iscas2026-demo-ui` |
| MAX78000 | — | 🔒 `interface-pvdf-max78000-pcb` (board) |

<!-- nav:start -->

<sub>📍 Embedded Machine Learning · page 5 of 5</sub>

⬅️ **Previous:** [Models and Training](Models-and-Training) &nbsp;·&nbsp; **Next section (Experimental Setups):** [Indentation Tests](Indentation-Tests) ➡️

<!-- nav:end -->
