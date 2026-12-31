# Week 5 · Weather and availability

Distinguish a fixed fade, a rain-rate calculation and a long-term exceedance prediction.

**Read** — [model register](MODELS.md) and [ITU-Rpy P.618](https://itu-rpy.readthedocs.io/en/latest/apidoc/itu618.html). Trace OrbitLab’s `loss` input in [Rust sample()](../../../src/lib.rs).

## Model and worked example

Rain-specific attenuation γ = kR^α is measured in dB/km. For illustrative coefficients k = 0.1 and α = 1, rainfall R = 25 mm/h through 2 effective km gives 5 dB. Replace these teaching coefficients with P.838 values for real cases.

An attenuation exceeded for 0.01% of a 365-day year corresponds to 52.56 minutes in aggregate. It gives no schedule for individual outages.

## Predict

At fixed elevation and rainfall, which of 2.2 and 20 GHz will usually suffer greater rain loss? Why is a 16 dB fade alone insufficient to infer availability?

## Experiment

**[Worked Python solution](../../../rf_lab/atmosphere.py)** · From the [lab environment](README.md#run-the-solutions), run `python atmosphere.py`.

Inspect `output/05_weather.csv` and `output/05_weather.png`. The sweep fixes range at 400 km to isolate weather. The sky increment uses a 275 K gas and cloud slab. Each 5° row carries a boundary flag. Use `--offline` to skip the maps.

### Walk through the code

1. In `atmosphere.py` call the following example. Record package and recommendation versions. The last tuple entry is combined attenuation.

```python
import itur
from itur.models import itu618, itu838

print(itur.__version__, itu618.get_version(), itu838.get_version())
print(itu838.rain_specific_attenuation(25, 20, 45, 0))
print(itur.atmospheric_attenuation_slant_path(
    37.77, -122.42, 20, 45, 0.01, 1.0, return_contributions=True))
```

2. Sweep rain rates 1, 10, 25 and 50 mm/h in P.838. Separately sweep San Francisco and Singapore (1.35°, 103.82°), frequencies 2.2, 12, 20 and 30 GHz, elevations 5°, 15°, 45° and 90°, and annual exceedance percentages 0.1 and 0.01. Use a 1 m dish. Plot attenuation against frequency and elevation. Flag out-of-range component calls using the model register.
3. Reproduce a published validation row using its exact inputs. Replace the baseline 2 dB allowance with the predicted atmospheric total for this experiment. Keep sky noise fixed initially, then estimate its change using [Equations](EQUATIONS.md).

**Debug** — Inspect the units on the returned quantities. Confirm the percentage argument is 0.01 for 0.01%. Check total attenuation against the combined model output.

**Pass when** you reproduce a version-matched reference row and can explain why a percentage of the year differs from a percentage of one pass.

[Check your reasoning](answers.md#week-5) · [Track index](README.md) · [Next week](week-06.md)
