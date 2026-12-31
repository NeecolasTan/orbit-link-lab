"""Week 6. A straight flyby, a sampled tone and a continuous-phase chirp."""
import math

import numpy as np

from constants import C
from plots import save_plot

HEIGHT = 400_000.0
SPEED = 7500.0
FS = 128_000
BLOCK = 4096


def distance(t):
    return np.hypot(HEIGHT, SPEED * t)


def range_rate(t):
    """Derivative of range, in m/s. Negative means closing."""
    return SPEED**2 * t / distance(t)


def doppler(t, frequency_hz=2.2e9):
    return -frequency_hz * range_rate(t) / C


def spectrum(samples: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Two-sided Hann periodogram in linear power per Hz."""
    window = np.hanning(len(samples))
    bins = np.fft.fftfreq(len(samples), 1 / FS)
    power = abs(np.fft.fft(samples * window))**2 / (FS * np.sum(window**2))
    return np.fft.fftshift(bins), np.fft.fftshift(power)


def tone():
    rng = np.random.default_rng(42)
    shift = 2.2e9 * 1000 / C
    samples = np.exp(2j * np.pi * shift * np.arange(BLOCK) / FS)
    samples += rng.normal(0, 0.1, BLOCK) + 1j * rng.normal(0, 0.1, BLOCK)
    return spectrum(samples)


def spectrogram():
    """Integrate instantaneous frequency continuously, retaining one FFT per 0.25 s."""
    stride = FS // 4
    phase = 0.0
    times, columns = [], []
    for start in range(0, 120 * FS, stride):
        # Split each quarter second into full blocks and a shorter final block.
        # Integrate even the discarded blocks to preserve the phase at the next FFT.
        for offset in range(0, stride, BLOCK):
            count = min(BLOCK, stride - offset)
            t = -60 + (start + offset + np.arange(count)) / FS
            increments = 2 * math.pi * doppler(t) / FS
            phases = phase + np.cumsum(increments)
            phase = phases[-1] % (2 * math.pi)
            if offset == 0:
                bins, density = spectrum(np.exp(1j * phases))
                times.append(t[0] + BLOCK / (2 * FS))
                columns.append(density)
    return np.array(times), bins, np.array(columns).T


if __name__ == "__main__":
    import matplotlib.pyplot as plt

    t = np.arange(-60, 61)
    derivative = (distance(t + 0.01) - distance(t - 0.01)) / 0.02
    print("Maximum rate residual (m/s):", max(abs(derivative - range_rate(t))))
    print("Doppler slope at closest approach (Hz/s):", (doppler(.01) - doppler(-.01)) / .02)
    frequencies, powers = tone()
    print("Measured tone (Hz):", frequencies[powers.argmax()])
    times, bins, densities = spectrogram()
    fig, axes = plt.subplots(2, figsize=(10, 7), layout="constrained")
    axes[0].plot(frequencies / 1000, 10 * np.log10(powers))
    axes[0].set(xlabel="Offset (kHz)", ylabel="Tone PSD (dB/Hz)")
    image = axes[1].imshow(10 * np.log10(np.maximum(densities, 1e-14)),
                           extent=(-60, 60, -64, 64), origin="lower", aspect="auto",
                           vmin=-110, vmax=-15)
    axes[1].plot(times, doppler(times) / 1000, "w--", label="Predicted")
    axes[1].set(xlabel="Time (s)", ylabel="Doppler (kHz)")
    axes[1].legend()
    fig.colorbar(image, ax=axes[1], label="PSD (dB/Hz)")
    save_plot(fig, "06_doppler")
