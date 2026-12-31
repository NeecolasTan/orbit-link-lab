# Week 2 · Antennas and pointing

Replace a fixed gain with an antenna whose response depends on direction.

**Read** — [Rust sample()](../../../src/lib.rs) — locate `gain`. Compare the parabolic and Gaussian patterns in [STK](https://help.agi.com/stk/Content/comm/CommRadarA-02.htm).

## Model and worked example

A dish collects power over its effective area, ηπD²/4. Multiplying by 4π/λ² gives linear gain. At 2.2 GHz, D = 1 m and efficiency η = 0.60 give 25.04 dBi. The same aperture spans more wavelengths at higher frequency.

For a teaching pattern use full half-power beamwidth β ≈ 70λ/D degrees. Fit a quadratic loss in dB through the half-power points, L = 12(θ/β)². With β = 10° and offset θ = 5°, loss is 3 dB.

## Predict

If diameter doubles at fixed frequency, how do boresight gain and loss at the same small pointing error change?

## Experiment

**[Worked Python solution](../../../rf_lab/antenna.py)** · From the [lab environment](README.md#run-the-solutions), run `python antenna.py`.

Open `output/02_patterns.png` and compare the marked half-power points.

### Walk through the code

1. Implement `antenna.py` with peak gain, beamwidth, pointing loss and linear polarization mismatch. Compute EIRP for 10 dBW, 3 dBi gain and 1 dB feeder loss.
2. Sweep offsets from −10° to +10° for 0.3, 1 and 3 m dishes at 2.2 GHz. Plot normalized response on polar axes and absolute gain on Cartesian axes. Mark ±β/2 and label extrapolation beyond the main lobe.
3. Compare linear polarization offsets of 0°, 45° and 90°. Represent ideal orthogonality explicitly as zero coupling.

**Debug** — Inspect radians entering cosine. For an independent check, recover effective area from the calculated gain. It must equal efficiency times physical area.

**Pass when** the half-power offsets lose 3 dB, polarization at 45° loses 3.0103 dB and peak gain increases by 6.0206 dB per doubling of diameter.

[Check your reasoning](answers.md#week-2) · [Track index](README.md) · [Next week](week-03.md)
