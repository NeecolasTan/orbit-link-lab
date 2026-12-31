# Week 6 · Doppler and sampled signals

Predict a frequency shift from motion, then measure it in generated IQ samples.

**Read** — [Rust sample()](../../../src/lib.rs) — compare the `doppler` test and `spectrum()` with [MATLAB Doppler](https://www.mathworks.com/help/satcom/ref/matlabshared.satellitescenario.satellite.dopplershift.html).

## Model and worked example

Range rate is the signed speed along the line of sight. At 2.2 GHz a closing speed of 1000 m/s gives +7338.41 Hz. A complex sample rotates by 2πfD/fs radians per sample. With changing frequency, accumulate those increments to preserve phase.

Use a straight flyby with closest distance h = 400,000 m, speed v = 7500 m/s and time t relative to closest approach. Range is √(h² + v²t²) and range rate is v²t/range.

## Predict

Sketch the spectrogram from −60 to +60 seconds. At what instant is the frequency offset zero? Where is its slope steepest?

## Experiment

**[Worked Python solution](../../../rf_lab/doppler.py)** · From the [lab environment](README.md#run-the-solutions), run `python doppler.py`.

Open `output/06_doppler.png`. Compare the dashed prediction to the spectrogram ridge.

### Walk through the code

1. In `doppler.py` compare analytic range rate with a centered difference at t ± 0.01 s. Estimate Doppler rate in Hz/s.
2. For a constant +7338.41 Hz tone, generate 4096 samples at 128 kHz. Use `np.exp(1j * phase)`. Add independent Gaussian I and Q noise with standard deviation 0.1 each. Plot a shifted FFT against `np.fft.fftfreq` with the same shift.
3. Generate the flyby in 4096-sample blocks using `np.cumsum` on phase increments. Carry phase between blocks. Save one Hann-windowed spectrum per 0.25 s for a spectrogram. Overlay predicted Doppler. For density, divide squared FFT magnitude by sample rate times sum of squared window weights.

**Debug** — Inspect the first phase increments and both signed FFT axes. Check the maximum absolute shift against fs/2. OrbitLab analytically distributes power in a Gaussian curve. Your FFT measures a sampled tone.

**Pass when** the constant-tone peak is within one 31.25 Hz bin and the flyby crosses zero with the correct sign.

[Check your reasoning](answers.md#week-6) · [Track index](README.md) · [Next week](week-07.md)
