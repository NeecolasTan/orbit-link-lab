# Week 8 · Build a link simulator

Deliver a reproducible link report and diagnose one failed contact.

**Read** — [Verification cases](VERIFICATION.md), [STK link reports](https://help.agi.com/stk/content/comm/CommRadar10-01.htm) and [OrbitLab model notes](../../engineering.md).

## Model and worked example

Budget the link at one instant before adding time. In the baseline, C/N₀ = 77.638 dB-Hz. At 100 kbit/s that leaves 27.638 dB of Eb/N₀. A 9.59 dB requirement gives 18.05 dB of margin. An additional 20 dB fade takes that to approximately −1.95 dB.

## Predict

Which would restore this link with more margin, adding 2 dB receive gain at fixed noise temperature or halving the bit rate?

## Experiment

**[Worked Python solution](../../../rf_lab/simulate.py)** · From the [lab environment](README.md#run-the-solutions), run `python simulate.py configs/s_band.toml`.

Repeat with `configs/ku_band.toml` and `configs/ka_band.toml`. Each run writes `output/08_<band>.png`, `_budget.csv` and `_pass.csv` with both gain modes. Compare the dashboard with `05_weather.png` from Week 5. The flyby uses the configured fixed loss. The weather sweep studies annual statistics separately. See [plotting code](../../../rf_lab/plots.py).

### Walk through the code

1. Create `configs/{s_band,ku_band,ka_band}.toml` with the [baseline](README.md), changing only carrier to 2.2, 12 and 20 GHz. Use Python 3.11 `tomllib`. Start with fixed gains, then repeat with the week 2 dish. Label both modes.
2. In `simulate.py` run `python simulate.py configs/s_band.toml` over the week 6 flyby at 1 s intervals. For this local flat geometry elevation is atan2(h, |vt|). Write CSV columns for time, range, elevation, each loss, received power, Doppler, C/N₀, C/N, Eb/N₀, BER, visibility and margin. Keep the 5° mask independent of the margin test.
3. In `plots.py` assemble antenna pattern, received power versus range, attenuation versus elevation, Doppler and margin over time, received spectrum and BER curve. Export a closest-approach budget and annotate the failed case. Compare OrbitLab mode (10 dB C/N required) with uncoded BPSK mode. Record inputs, model versions and residuals.

**Debug** — Stop after each loss is applied. Compare the first differing term against the hand budget. Hold bandwidth and transmitted power fixed when changing bit rate.

**Pass when** all [verification cases](VERIFICATION.md) have recorded outcomes and you can identify the first failing term without inspecting a plot.

[Check your reasoning](answers.md#week-8) · [Track index](README.md) · [Final checks](VERIFICATION.md)
