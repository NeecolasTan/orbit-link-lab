"""Write plots and tables beside the lab, including in headless sessions."""
import csv
import os
from pathlib import Path

OUTPUT = Path(__file__).resolve().parent / "output"
os.environ.setdefault("MPLCONFIGDIR", str(OUTPUT / ".matplotlib"))


def save_plot(figure, name: str) -> None:
    from matplotlib import pyplot as plt

    OUTPUT.mkdir(exist_ok=True)
    path = OUTPUT / f"{name}.png"
    figure.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(figure)
    print(path)


def save_table(rows: list[dict], name: str) -> None:
    OUTPUT.mkdir(exist_ok=True)
    path = OUTPUT / f"{name}.csv"
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    print(path)


def dashboard(rows: list[dict], config: dict, name: str) -> None:
    """Compare the two receive antennas and illustrate the closest-approach spectrum."""
    import numpy as np
    import matplotlib.pyplot as plt
    from antenna import beamwidth, pointing_loss
    from modulation import ber
    from units import linear

    fig, axes = plt.subplots(3, 2, figsize=(12, 11), layout="constrained")
    frequency = config["frequency_hz"]
    fig.suptitle(f"{frequency / 1e9:g} GHz downlink · closest approach at 0 s", fontsize=16)
    pattern, power, shift, margin, spectrum, errors = axes.flat
    width = beamwidth(config["dish_m"], frequency)
    angles = np.linspace(-width, width, 201)
    pattern.plot(angles, [-pointing_loss(x, width) for x in angles])
    pattern.set(xlabel="Pointing offset (°)", ylabel="Relative dish gain (dB)")
    for mode in ("fixed", "dish"):
        flight = [r for r in rows if r["mode"] == mode]
        time = [r["time_s"] for r in flight]
        power.plot([r["range_m"] / 1000 for r in flight],
                   [r["power_dbm"] for r in flight], label=mode)
        margin.plot(time, [r["bpsk_margin_db"] for r in flight], label=mode)
    power.set(xlabel="Range (km)", ylabel="Received power (dBm)")
    power.legend()
    shift.plot(time, [r["doppler_hz"] / 1000 for r in flight])
    shift.set(xlabel="Time (s)", ylabel="Doppler (kHz)")
    fixed = [r for r in rows if r["mode"] == "fixed"]
    margin.plot(time, [r["faded_margin_db"] for r in fixed], "--", label="fixed with fade")
    margin.axhline(0, color="black", linewidth=0.8)
    margin.set(xlabel="Time (s)", ylabel="BPSK margin (dB)")
    margin.legend()

    # OrbitLab uses a Gaussian with integrated area equal to carrier power.
    peak = min(fixed, key=lambda row: row["range_m"])
    bandwidth = config["bandwidth_hz"]
    sigma = bandwidth / 5
    offsets = np.linspace(-2 * bandwidth, 2 * bandwidth, 801)
    shape = np.exp(-0.5 * (offsets / sigma)**2) / (sigma * np.sqrt(2 * np.pi))
    density = linear(peak["power_dbm"]) * shape + linear(peak["noise_dbm"]) / bandwidth
    spectrum.plot(offsets / 1000, 10 * np.log10(density))
    spectrum.set(xlabel="Offset at 0 s (kHz)", ylabel="Fixed-gain model (dBm/Hz)")
    levels = np.linspace(-2, 12, 200)
    errors.semilogy(levels, [ber(level) for level in levels])
    errors.axhline(config["target_ber"], linestyle="--", color="C1")
    errors.set(xlabel="Eb/N₀ (dB)", ylabel="Coherent BPSK bit error rate")
    save_plot(fig, name)
