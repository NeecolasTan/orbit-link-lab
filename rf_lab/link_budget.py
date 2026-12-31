"""Week 3. Power ledger referred to the receive antenna terminals."""
import math

from constants import EARTH_RADIUS
from plots import save_plot
from units import db, linear, wavelength, watts_to_dbm


def slant_range(height_m: float, elevation_deg: float) -> float:
    """Solve the spherical Earth triangle for station-to-satellite distance."""
    angle = math.radians(elevation_deg)
    radius = EARTH_RADIUS
    return math.sqrt((radius + height_m)**2 - (radius * math.cos(angle))**2) - radius * math.sin(angle)


def budget(distance_m: float, frequency_hz: float = 2.2e9, gain_dbi: float = 18,
           extra_db: float = 2, tx_dbw: float = 10, tx_gain_dbi: float = 3,
           feed_db: float = 1) -> dict[str, float]:
    eirp = tx_dbw + tx_gain_dbi - feed_db
    path = 2 * db(4 * math.pi * distance_m / wavelength(frequency_hz))
    isotropic = eirp - path - extra_db
    return dict(eirp_dbw=eirp, feed_db=feed_db, fspl_db=path, extra_db=extra_db,
                isotropic_dbw=isotropic, gain_dbi=gain_dbi, power_dbm=isotropic + gain_dbi + 30)


def friis_watts(distance_m: float, frequency_hz: float = 2.2e9) -> float:
    """Independent calculation with the workbook's fixed baseline powers."""
    spread = (wavelength(frequency_hz) / (4 * math.pi * distance_m)) ** 2
    return 10 * linear(3) / linear(1) * spread * linear(18) / linear(2)


if __name__ == "__main__":
    import matplotlib.pyplot as plt

    for km in (400, 20200, 35786):
        result = budget(km * 1000)
        check = watts_to_dbm(friis_watts(km * 1000))
        print(f"{km} km: {result}, Friis residual {result['power_dbm'] - check:.3g} dB")
    elevations = range(5, 91)
    distances = [slant_range(400_000, angle) for angle in elevations]
    powers = [budget(d)["power_dbm"] for d in distances]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), layout="constrained")
    axes[0].plot([d / 1000 for d in distances], powers)
    axes[0].set(xlabel="Range (km)", ylabel="Carrier (dBm)")
    axes[1].plot(elevations, powers)
    axes[1].set(xlabel="Elevation (degrees)", ylabel="Carrier (dBm)")
    save_plot(fig, "03_range")
