# Onboarding checklist

> **TL;DR** — Get org access, read the four "start here" pages, clone the repos you need with submodules, and run one acquisition end-to-end in your first weeks.

*TODO (lab): complete with university-specific steps (badge, lab access, safety course, VPN, licences).*

## Week 1: access

- [ ] GitHub account added to **cosmiclab-unige**. Ask an org owner for write access.
- [ ] Read the members-only org profile (🔒 `.github-private`) for internal links and project boards.
- [ ] Join the project boards relevant to your work (Modular Interface, Finger DDC PCB, FPGA research line, GAP9 research line).
- [ ] *TODO (lab):* university account, lab key/badge, safety training, shared drives, meeting schedule.
- [ ] *TODO (lab):* software licences (LabVIEW, Altium if needed, MATLAB…).

## Week 1–2: read

- [ ] [Signal Chain and Requirements](Signal-Chain-and-Requirements)
- [ ] [Piezoelectricity Basics](Piezoelectricity-Basics) → [Sensor Electrical Model](Sensor-Electrical-Model)
- [ ] [Choosing a Readout](Choosing-a-Readout), then the pages it links to
- [ ] [Fares et al. 2020](Paper-Notes-Fares-2020) and the rest of the [Reading List](Reading-List)
- [ ] The interface-electronics lecture handout, which includes exercises ([lezione-elettronica-interfaccia-piezo](https://github.com/cosmiclab-unige/lezione-elettronica-interfaccia-piezo))

## Week 2–4: hands-on

- [ ] Install the tools you need: STM32CubeIDE, KiCad, Python 3.11+, and LabVIEW 2023 if you use the bench VIs.
- [ ] Clone repos with submodules: `git clone --recurse-submodules <url>`.
- [ ] Run an acquisition with the gamma board ([Acquiring Data](Acquiring-Data)), plot it, and reconstruct force by summation.
- [ ] Watch or assist an indentation test ([Indentation Tests](Indentation-Tests)).
- [ ] If you make sensors: read [Elastomer Encapsulation](Elastomer-Encapsulation).

## Working conventions

- One KiCad project per hardware repo.
- Track work as **issues** on the org project boards.
- Meeting notes go in 🔒 `Meetings`.
- Publish datasets on **Zenodo** and list them in [Datasets](Datasets).
- When you learn something the hard way, **add it to this wiki** ([Contributing](Contributing)).

<!-- nav:start -->

<sub>📍 Getting Started · page 1 of 4</sub>

**Next:** [Lab Equipment](Lab-Equipment) ➡️

<!-- nav:end -->
