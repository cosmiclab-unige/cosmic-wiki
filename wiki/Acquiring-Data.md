# Acquiring data

> **TL;DR** — The 16MV1/gamma board streams binary packets over USB-serial at 3 Mbaud. Start it with `start` (all 64 channels) or `start,1-16,32-48` (a subset), and stop it with `stop`. Read the stream with the C++ reader in `gamma-interface`, a LabVIEW VI, or your own script.

## Firmware (STM32H742)

Location: [`gamma-interface/Firmware/Read_user_defined_channels/`](https://github.com/cosmiclab-unige/gamma-interface). It is an STM32CubeIDE project (FW_H7 V1.12.1, HAL). Flash it with an ST-LINK.

| Function | Peripheral |
|---|---|
| DDC `CLK` | TIM1 PWM (PE14) |
| DDC `CONV` | TIM3 PWM (PC7) |
| Timestamp | TIM5, 1 µs |
| DDC configuration | SPI3 (config word `0xEC0`) |
| DDC data | SPI1 RX + DMA, triggered by the `DVALID` interrupt (PD12) |
| Host link | USART1, 3 Mbaud, DMA |

At boot the firmware checks the DDC test pattern and sends `OK\r\n`.

### Commands (ASCII over the serial port)

| Command | Effect |
|---|---|
| `start` | stream all 64 channels |
| `start,1-16,32-48` | stream only the listed channels or ranges |
| `stop` | stop streaming |

### Packet format

```
3C 3E 00 | n_channels (uint8) | timestamp_us (uint32) | sample[0..n-1] (int16, byte-swapped)
```

> **Samples are 16-bit words**: the DDC232 runs in 16-bit output mode in the lab. See [16MV1 Board](16MV1-Board#in-the-lab-16-bit-instead-of-20-bit-words) for what this costs in noise and resolution (≈ 0.4 effective bits).

> ⚠️ To check on your board: the actual frame rate (the public org profile says **2 kSa/s, 16 bit**), and the DDC range and integration time encoded in the config word. At 3 Mbaud a full 64-channel packet caps the rate at ≈ 2.2 kHz. Frames are skipped while the UART is busy.

## Host software

**C++ reader (Linux)** in `gamma-interface/Firmware/C++ code reading PVDF/`:

```bash
cd "Firmware/C++ code reading PVDF/test"
g++ run_sensor_V2.cpp ../src/sensor_serial_V2.cpp -I ../include -o run_sensor_V2 -lpthread
sudo ./run_sensor_V2 start,1-16
```

- It writes a CSV with columns `BoardTimestamp,Sensor1,...`. Keys: **space** shows values, **s** splits the CSV, **esc** quits.
- Plot with `python/plot_data.py` (pandas + matplotlib).

**LabVIEW** (🔒 [Labview](https://github.com/cosmiclab-unige/Labview), LabVIEW 2023 + NI-VISA):

- `PVDF Sensors v23/pvdf.vi`: read the active channels and save to file.
- `PVDF Sensors and Load Cell v23/`: PVDF plus a 6-axis ATI F/T load cell via NI-DAQmx. Open the **VI directly**, because the `.lvproj` points to a stale VI name.
- `PVDF Sensors e Contact Detection WASP v23/`: streams 8 channels at 2 kHz over TCP to a Python contact-detection server, and drives a WASP stimulator.

**Python GUI + robot**: see [Indentation Tests](Indentation-Tests).

## From samples to force

The DDC samples are charge **per window** (∝ dF/dt). Subtract the baseline at rest and sum to get a quantity ∝ force. See [Switched Integrator and DDC232](Switched-Integrator-and-DDC232#what-a-sample-contains) and the real-time STM32 implementation in [Force_recontruction_algorithm](https://github.com/cosmiclab-unige/Force_recontruction_algorithm).

## Older firmware variants

The 2026-11 restructure removed some variants from `main`. They are still in the `gamma-interface` git history: 64-channel read, IMU, PVDF + IMU, DDC config sender, dummy UART data, and a Qt GUI.

<!-- nav:start -->

<sub>📍 Interface Electronics · page 10 of 10</sub>

⬅️ **Previous:** [16MV1 Board](16MV1-Board) &nbsp;·&nbsp; **Next section (Embedded Machine Learning):** [EML Overview](EML-Overview) ➡️

<!-- nav:end -->

---
**Sources:** gamma-interface firmware and C++ code, Labview repo README. *Last surveyed 2026-12-01.*
