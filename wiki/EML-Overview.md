# Embedded machine learning: overview

> 🚧 **Stub.** This section will explain how we go from tactile signals to on-device inference. Contributions welcome, see [Contributing](Contributing).

## Scope (to be written)

- Tasks: force reconstruction, contact detection, texture, hardness, object and slip recognition.
- Model families: neural (1D-CNN, CRNN/LSTM), SVM / shallow networks, spiking and neuromorphic.
- Targets: MCUs (STM32H7, GAP9, MAX78000) and FPGAs (Zynq UltraScale+).
- Constraints: latency, memory (Flash/RAM), energy per inference.

## Pipeline

```mermaid
flowchart LR
  A["Acquisition<br/>gamma / Odino"] --> B["Preprocessing<br/>baseline, summation, filtering"]
  B --> C["Windowing<br/>features"] --> D["Model training<br/>PyTorch / Keras"]
  D --> E["Quantisation<br/>export"] --> F["Deployment<br/>MCU / FPGA"]
```

## Pages

- [Datasets](Datasets)
- [Signal Processing and Features](Signal-Processing-and-Features)
- [Models and Training](Models-and-Training)
- [Deployment on MCU and FPGA](Deployment-on-MCU-and-FPGA)
- Papers and code: [Lab Publications](Lab-Publications)

<!-- nav:start -->

<sub>📍 Embedded Machine Learning · page 1 of 5</sub>

⬅️ **Previous section (Interface Electronics):** [Acquiring Data](Acquiring-Data) &nbsp;·&nbsp; **Next:** [Datasets](Datasets) ➡️

<!-- nav:end -->
