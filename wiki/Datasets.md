# Datasets

> 🚧 **Stub.** Our datasets are published on **Zenodo**. Most are 8-channel PVDF at 2 kHz; others are TIAGo (32 ch at 500 Hz), an FMG armband (24 ch), BioTac (19 ch), FEM simulations, and a shaker transfer function (1 Hz – 1 kHz). The full list with DOIs is on the [org profile](https://github.com/cosmiclab-unige) and in [Tactile-Datasets](https://github.com/cosmiclab-unige/Tactile-Datasets).

## Index (to complete)

| Dataset | Sensors / channels | Rate | Task | DOI |
|---|---|---|---|---|
| D_T1000 | | | | [Zenodo 20835836](https://zenodo.org/records/20835836) |
| D_Objects | | | | [Zenodo 20843033](https://zenodo.org/records/20843033) |
| Hardness (cube/cylinder) | PVDF | | hardness classification | [10.5281/zenodo.23925535](https://doi.org/10.5281/zenodo.23925535) |
| Multisensory glove | 5 FSR + 5 IMU | | 28-object recognition | [10.5281/zenodo.18783222](https://doi.org/10.5281/zenodo.18783222) |
| D_BioTac (external) | BioTac, 19 ch | | | [clear-nus/TactileLearning](https://github.com/clear-nus/TactileLearning) |

*TODO (lab):* fill in the table. For each dataset, document the file format, channel order, units (codes or pC), baseline handling, and the acquisition setup ([Indentation Tests](Indentation-Tests)).

## Conventions for new datasets

- Publish on Zenodo under the lab community. Don't commit large data to git.
- Include a README with: board and firmware version, $t_{int}$/range or gain, channel map, sampling rate, units, and protocol.

<!-- nav:start -->

<sub>📍 Embedded Machine Learning · page 2 of 5</sub>

⬅️ **Previous:** [EML Overview](EML-Overview) &nbsp;·&nbsp; **Next:** [Signal Processing and Features](Signal-Processing-and-Features) ➡️

<!-- nav:end -->
