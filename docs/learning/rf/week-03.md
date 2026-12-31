# Week 3 · Free-space link budget

Build a loss-by-loss power report and reconcile Friis with a logarithmic budget.

**Read** — [Rust sample()](../../../src/lib.rs) — follow `d`, `fspl` and `power`. Compare the [MATLAB budget](https://www.mathworks.com/help/satcom/gs/satellite-link-budget.html).

## Model and worked example

Power spreads over a sphere of area 4πd². Multiplying incident power density by the receiving aperture gives Friis. Taking 10 log₁₀ turns its squared wavelength-to-distance ratio into the familiar 20 log₁₀ term.

At 400 km and 2.2 GHz, free-space loss is 151.3374 dB. The [baseline](README.md) gives 12 + 30 + 18 − 151.3374 − 2 = −93.3374 dBm.

## Predict

What happens to received power if frequency doubles with fixed gains? What if the receiving dish keeps the same diameter and efficiency?

## Experiment

**[Worked Python solution](../../../rf_lab/link_budget.py)** · From the [lab environment](README.md#run-the-solutions), run `python link_budget.py`.

Compare the printed Friis residual with zero and open `output/03_range.png`.

### Walk through the code

1. Implement `link_budget.py` in SI units. Return named terms for EIRP, free-space loss, isotropic received power, receive gain, other losses and received power.
2. Compute the same result independently in watts. Compare ranges of 400, 20,200 and 35,786 km. Use these as overhead distances.
3. In a separate sweep hold altitude at 400 km and vary elevation from 5° to 90°. Use the slant-range equation in [Equations](EQUATIONS.md). Plot power against both distance and elevation.

**Debug** — Print distance in meters and wavelength side by side. A km/m mismatch introduces 60 dB of error. Check whether transmitter gain is already included in EIRP.

**Pass when** both methods agree within 0.01 dB, zenith range equals altitude and doubling distance costs 6.0206 dB.

[Check your reasoning](answers.md#week-3) · [Track index](README.md) · [Next week](week-04.md)
