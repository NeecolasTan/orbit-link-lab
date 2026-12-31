# Week 1 · Power and decibels

Translate a physical signal into the units on a receiver display.

**Read** — [Rust sample()](../../../src/lib.rs) — find `eirp + 30.` and `mhz * 1e6`. See the [equation sheet](EQUATIONS.md).

## Model and worked example

A watt measures power. A decibel compares two powers. Dividing by 1 mW before taking the logarithm makes the result dBm. For 2 W, 10 log₁₀(2/0.001) = 33.0103 dBm. Across 50 Ω that takes √(2 × 50) = 10 V RMS. Doubling voltage at fixed resistance quadruples power.

Wavelength is the distance a wave travels in one cycle. At 2.2 GHz each cycle lasts 0.455 ns and spans 0.13627 m in vacuum.

## Predict

Two independent noise sources each contribute −100 dBm. What does a power meter read when both are on?

## Experiment

**[Worked Python solution](../../../rf_lab/units.py)** · From the [lab environment](README.md#run-the-solutions), run `python units.py`.

Check the printed wavelength and noise sum. See [constants.py](../../../rf_lab/constants.py) and [round-trip tests](../../../rf_lab/tests/test_units.py).

### Walk through the code

1. Put the speed of light and Boltzmann constant in `constants.py`. In `units.py` implement watts ↔ dBm, gain ratio ↔ dB and wavelength in meters. Reject nonpositive arguments to finite logarithms.
2. Tabulate 1.57542, 2.2, 12 and 30 GHz. Express each wavelength in centimeters.
3. Add two powers by converting each to watts first. Divide the total by 100,000 Hz to obtain mean spectral density. Write round-trip tests in `tests/test_units.py`.

**Debug** — Break before the logarithm. A value of 1 W must enter the dBm logarithm as 1000. Inspect the reference power if the result is off by 30.

**Pass when** 1 W gives 30 dBm, 100 W gives 50 dBm and 20 dB loss divides power by 100.

[Check your reasoning](answers.md#week-1) · [Track index](README.md) · [Next week](week-02.md)
