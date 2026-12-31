# RF engineering · 4–5 hours per week

The [RF lab](../../../rf_lab/) contains complete Python solutions for every experiment. Run a script, compare the intermediate values with your calculations, then change one input and rerun it.

## Run the solutions

From the repository root, set up the lab once with Python 3.11 or newer.

```sh
cd rf_lab
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python units.py
python -m unittest discover -s tests
```

In a new terminal, repeat just `cd rf_lab` and `source .venv/bin/activate`. Each lesson links to its solution and gives the command to run here. The steps describe the calculations already implemented in the script. Use breakpoints to follow the values.

Scripts write PNGs and CSVs to `rf_lab/output/`. Week 5 downloads geographic maps there on first use (about 359 MiB cached). Use `python atmosphere.py --offline` for the London benchmark and rain-rate sweep without maps. The tests also work offline.

## Baseline downlink

| Parameter | Value |
|---|---|
| Carrier and range | 2.2 GHz, 400 km |
| Transmitter | 10 dBW, 3 dBi gain, 1 dB feed loss |
| Receive gain and extra path loss | 18 dBi, 2 dB |
| Antenna temperature and receiver noise figure | 290 K, 3 dB |
| Noise bandwidth and bit rate | 100 kHz, 100 kbit/s |
| Required C/N and mask | 10 dB, 5° |

Use this synthetic overhead case throughout. OrbitLab opens with different geometry.

## Sessions

1. [Power and decibels](week-01.md)
2. [Antennas and pointing](week-02.md)
3. [Free-space link budget](week-03.md)
4. [Noise and receiver sensitivity](week-04.md)
5. [Weather and availability](week-05.md)
6. [Doppler and sampled signals](week-06.md)
7. [Modulation and bit errors](week-07.md)
8. [Build a link simulator](week-08.md)

[Theory](THEORY.md) · [Equations](EQUATIONS.md) · [Model register](MODELS.md) · [Verification](VERIFICATION.md) · [References](REFERENCES.md) · [Answers](answers.md)
