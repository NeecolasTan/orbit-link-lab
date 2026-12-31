# Week 4 · Noise and receiver sensitivity

Calculate the weakest usable signal and explain why component order matters.

**Read** — [Rust sample()](../../../src/lib.rs) — compare `noise` and `snr` with [MATLAB cascaded noise](https://www.mathworks.com/help/phased/ref/noisefigure.html).

## Model and worked example

The noise in a bandwidth B is kTB. At 290 K the density is −173.975 dBm/Hz. Integrating across 100 kHz adds 50 dB. With 3 dB receiver noise figure, the input-referred noise becomes −120.975 dBm. A 10 dB required C/N gives sensitivity −110.975 dBm.

For a passive 2 dB cable at 290 K, gain is 0.631 and noise factor is 1.585. A following amplifier with 1 dB noise figure contributes (1.259 − 1)/0.631 to the input noise factor.

## Predict

Would moving the cable after a 20 dB gain amplifier change total signal gain? Would it change noise figure?

## Experiment

**[Worked Python solution](../../../rf_lab/receiver.py)** · From the [lab environment](README.md#run-the-solutions), run `python receiver.py`.

Inspect the noise figures with the first two stages reversed and the last three rows of C/N and Eb/N₀.

### Walk through the code

1. In `receiver.py` model cable, LNA, mixer, filter and receiver as (gain dB, noise figure dB) pairs. Use (−2,2), (20,1), (−6,6), (−2,2), (0,5). Compare swapping the first two.
2. First test just the cable and LNA. Then add stages. Convert each factor to linear units before applying the [cascade equation](EQUATIONS.md).
3. Reproduce the baseline independently using G/T and C/N₀. Sweep antenna temperature from 50 to 500 K. Double bandwidth alone, then bit rate alone. Log C/N and Eb/N₀ separately.

**Debug** — Break on each cascade term. The denominator is the product of all preceding gains. When Tsys includes receiver noise, adding noise figure again double counts it.

**Pass when** the two baseline methods agree within 0.01 dB and you can explain which ratio changes with bandwidth versus bit rate.

[Check your reasoning](answers.md#week-4) · [Track index](README.md) · [Next week](week-05.md)
