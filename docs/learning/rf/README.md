# RF engineering · 4–5 hours per week

Build a standalone Python link simulator. Start with fixed numbers and generate your own flyby in week 6. Use Python 3.11 or newer in a fresh directory.

```sh
mkdir rf_lab
cd rf_lab
python3 -m venv .venv
source .venv/bin/activate
python -m pip install numpy scipy matplotlib itur
mkdir tests configs
python -m pip freeze > requirements.txt
```

Use `python -m unittest discover -s tests` for numerical checks. ITU-Rpy 0.5 downloads geographic datasets on first use. Allow network access for the week 5 examples. Reserve the first hour for pencil calculations, two hours for coding and the rest for plots and verification.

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
