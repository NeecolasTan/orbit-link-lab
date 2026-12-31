# Week 7 · Modulation and bit errors

Translate a power budget into a predicted error rate and test it with random bits.

**Read** — [MATLAB BER expressions](https://www.mathworks.com/help/comm/ug/analytical-expressions-used-in-berawgn-function-and-bit-error-rate-analysis-app.html) and [Rust sample()](../../../src/lib.rs) — locate the fixed 10 dB threshold.

## Model and worked example

Map one bit to ±1. With unit bit energy and linear γ = Eb/N₀, Gaussian noise has variance 1/(2γ) per real axis. The probability of crossing zero is ½ erfc(√γ). At 0 dB, γ = 1 and predicted BER is 0.07865. For Gray-coded QPSK use two independent ±1 axes, giving symbol energy 2 and bit energy 1.

## Predict

Will QPSK require twice the Eb/N₀ of BPSK at the same uncoded BER with coherent detection? How many errors would you expect in 100,000 bits at 0 dB?

## Experiment

**[Worked Python solution](../../../rf_lab/modulation.py)** · From the [lab environment](README.md#run-the-solutions), run `python modulation.py`.

Open `output/07_ber.png` and `output/07_errors.csv`. Each point represents one million bits. The plotted markers shift horizontally by ±0.1 dB for readability.

### Walk through the code

1. In `modulation.py` use `np.random.default_rng(42)`. Generate bits, map to signed floating-point amplitudes, add noise, decide by sign and count bit mismatches. Plot QPSK constellations at 0 and 8 dB.
2. Sweep −2 to 12 dB in 2 dB steps using one million bits per point in batches. Plot theory and measured BER on log axes. Use `scipy.stats.binomtest(errors, bits).proportion_ci(0.99)` for exact intervals. Mark zero-error trials with their upper bounds.
3. Solve for the Eb/N₀ giving BER 10⁻⁵ using bisection. Calculate bit rates at 50 ksymbols/s. Compare with the Shannon bound for 100 kHz and 10 dB C/N. Describe how a modulation and coding choice would change the threshold.

**Debug** — Check empirical noise variance and verify that mapping bit zero produces −1. Unsigned subtraction can wrap. Count bit errors separately from symbol errors.

**Pass when** the two coherent schemes follow the same theoretical bit curve within sampling uncertainty. Investigate outliers with independent seeds.

[Check your reasoning](answers.md#week-7) · [Track index](README.md) · [Next week](week-08.md)
