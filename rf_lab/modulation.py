"""Week 7. Coherent decisions with unit bit energy in Gaussian noise."""
import math

import numpy as np
from scipy.stats import binomtest

from plots import save_plot, save_table
from units import linear


def ber(ebn0_db: float) -> float:
    """Theoretical BER for BPSK or Gray QPSK."""
    return 0.5 * math.erfc(math.sqrt(linear(ebn0_db)))


def required_ebn0(target: float = 1e-5) -> float:
    """Bisect the monotone BER curve over the lab's operating range."""
    low, high = -20.0, 30.0
    if not 0 < target < ber(low):
        raise ValueError("Target outside the BER search range")
    for _ in range(50):
        mid = (low + high) / 2
        if ber(mid) > target:
            low = mid
        else:
            high = mid
    return high


def transmit(rng, symbols: int, axes: int, ebn0_db: float):
    """One real decision axis per bit. QPSK uses two axes per symbol."""
    bits = rng.integers(0, 2, size=(symbols, axes))
    amplitude = 2.0 * bits - 1
    sigma = math.sqrt(0.5 / linear(ebn0_db))
    received = amplitude + rng.normal(0, sigma, size=bits.shape)
    return received, int(np.count_nonzero((received > 0) != bits))


def experiment() -> list[dict]:
    rng = np.random.default_rng(42)
    rows = []
    for name, axes in (("BPSK", 1), ("QPSK", 2)):
        for level in range(-2, 13, 2):
            errors = 0
            for _ in range(10):
                samples, count = transmit(rng, 100_000 // axes, axes, level)
                errors += count
            interval = binomtest(errors, 1_000_000).proportion_ci(0.99)
            rows.append(dict(scheme=name, ebn0_db=level, errors=errors,
                             measured=errors / 1e6, theory=ber(level),
                             lower=interval.low, upper=interval.high))
    return rows


if __name__ == "__main__":
    import matplotlib.pyplot as plt

    print(f"BER 1e-5 requires {required_ebn0():.4f} dB")
    print("At 50 ksymbols/s: BPSK 50 kbit/s, QPSK 100 kbit/s")
    print("Capacity (bit/s):", 100_000 * math.log2(1 + linear(10)))
    results = experiment()
    save_table(results, "07_errors")
    fig, axes = plt.subplots(1, 3, figsize=(13, 4), layout="constrained")
    rng = np.random.default_rng(42)
    for ax, level in zip(axes[:2], (0, 8)):
        points, _ = transmit(rng, 2000, 2, level)
        ax.scatter(*points.T, s=2, alpha=0.4)
        ax.set(title=f"QPSK at {level} dB", xlabel="I", ylabel="Q",
               xlim=(-3, 3), ylim=(-3, 3), aspect="equal")
    curve = axes[2]
    grid = np.linspace(-2, 12)
    curve.semilogy(grid, [ber(level) for level in grid], label="Theory")
    for name, shift, color in (("BPSK", -0.1, "C1"), ("QPSK", 0.1, "C2")):
        curve.scatter([], [], color=color, label=name)
        for row in results:
            if row["scheme"] == name:
                x = row["ebn0_db"] + shift
                if row["errors"]:
                    curve.vlines(x, row["lower"], row["upper"], color=color)
                    curve.scatter(x, row["measured"], color=color)
                else:
                    curve.scatter(x, row["upper"], marker="v", color=color)
    curve.set(xlabel="Eb/N₀ (dB)", ylabel="Bit error rate", title="99% intervals · ▼ upper limit")
    curve.legend()
    save_plot(fig, "07_ber")
