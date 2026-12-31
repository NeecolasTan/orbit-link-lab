"""Week 2. Ideal aperture and Gaussian main-lobe approximation."""
import math

from plots import save_plot
from units import db, wavelength


def dish_gain(diameter_m: float, frequency_hz: float, efficiency: float = 0.6) -> float:
    """Peak gain in dBi from effective area divided by isotropic aperture."""
    if diameter_m <= 0 or not 0 < efficiency <= 1:
        raise ValueError("Check dish diameter and aperture efficiency")
    return db(efficiency * (math.pi * diameter_m / wavelength(frequency_hz)) ** 2)


def beamwidth(diameter_m: float, frequency_hz: float) -> float:
    """Approximate full half-power beamwidth in degrees."""
    return 70 * wavelength(frequency_hz) / diameter_m


def pointing_loss(offset_deg: float, width_deg: float) -> float:
    return 12 * (offset_deg / width_deg) ** 2


def polarization_loss(angle_deg: float) -> float:
    """Ideal linear antennas have zero coupling when crossed."""
    if angle_deg % 180 == 90:
        return math.inf
    return -db(math.cos(math.radians(angle_deg)) ** 2)


def plot_patterns() -> None:
    import numpy as np
    import matplotlib.pyplot as plt

    fig = plt.figure(figsize=(11, 5), layout="constrained")
    polar = fig.add_subplot(121, projection="polar")
    gain = fig.add_subplot(122)
    angles = np.linspace(-10, 10, 501)
    for diameter in (0.3, 1, 3):
        peak = dish_gain(diameter, 2.2e9)
        width = beamwidth(diameter, 2.2e9)
        print(f"{diameter} m: {peak:.3f} dBi, full width {width:.3f}°")
        losses = np.array([pointing_loss(x, width) for x in angles])
        polar.plot(np.radians(angles), 10 ** (-losses / 10))
        line, = gain.plot(angles, peak - losses, label=f"{diameter} m")
        for sign in (-1, 1):
            gain.scatter(sign * width / 2, peak - 3, color=line.get_color())
    polar.set_thetalim(-0.2, 0.2)
    polar.set_theta_zero_location("N")
    polar.set_title("Normalized power")
    gain.set(xlabel="Offset (degrees)", ylabel="Gain (dBi)",
             title="Dots at −3 dB · outer tails are extrapolated")
    gain.legend()
    save_plot(fig, "02_patterns")


if __name__ == "__main__":
    print(f"EIRP = 10 + 3 − 1 = {10 + 3 - 1} dBW")
    for angle in (0, 45, 90):
        print(f"{angle}° polarization mismatch: {polarization_loss(angle):.4f} dB")
    plot_patterns()
