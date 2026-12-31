"""Week 5. Separate local rain rate from annual path-loss statistics."""
import argparse
import os

from plots import OUTPUT, save_plot, save_table

os.environ.setdefault("ITUR_DATA_DIR", str(OUTPUT / "maps"))

import itur
from itur.models import itu618, itu838

from link_budget import budget
from receiver import receiver
from units import linear


def london_benchmark() -> float:
    """Published P.618-13 case with fixed rain rate and station height."""
    original = itu618.get_version()
    try:
        itu618.change_version(13)
        loss = itu618.rain_attenuation(
            lat=51.5, lon=-0.14, hs=0.031382984, el=31.07699124,
            f=14.25, tau=0, p=1, R001=26.48052,
        )
        return float(loss.value)
    finally:
        itu618.change_version(original)


def sweep() -> list[dict]:
    """Compare weather at fixed range to isolate the atmospheric terms."""
    rows = []
    for city, latitude, longitude in (("San Francisco", 37.77, -122.42),
                                      ("Singapore", 1.35, 103.82)):
        for ghz in (2.2, 12, 20, 30):
            for elevation in (5, 15, 45, 90):
                for percent in (0.1, 0.01):
                    losses = itur.atmospheric_attenuation_slant_path(
                        latitude, longitude, ghz, elevation, percent, 1.0,
                        return_contributions=True,
                    )
                    gas, cloud, rain, scintillation, total = [float(x.value) for x in losses]
                    # Simple absorbing slab at 275 K. Include gases and clouds only.
                    sky_k = 275 * (1 - linear(-(gas + cloud)))
                    link = budget(400_000, ghz * 1e9, extra_db=total)
                    rows.append(dict(
                        city=city, ghz=ghz, elevation_deg=elevation, exceedance_pct=percent,
                        gas_db=gas, cloud_db=cloud, rain_db=rain, scintillation_db=scintillation,
                        total_db=total, power_dbm=link["power_dbm"], sky_increment_k=sky_k,
                        fixed_cn_db=receiver(link)["cn_db"],
                        warmer_cn_db=receiver(link, 290 + sky_k)["cn_db"],
                        boundary=elevation == 5, itur=itur.__version__, p618=itu618.get_version(),
                    ))
    return rows


def plot_weather(rows: list[dict]) -> None:
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
    for city in ("San Francisco", "Singapore"):
        for percent in (0.1, 0.01):
            subset = [r for r in rows if r["city"] == city and r["exceedance_pct"] == percent]
            for ax, x, fixed, value in ((axes[0], "ghz", "elevation_deg", 45),
                                        (axes[1], "elevation_deg", "ghz", 20)):
                points = [r for r in subset if r[fixed] == value]
                ax.plot([r[x] for r in points], [r["total_db"] for r in points],
                        "o-", label=f"{city} {percent}%")
    axes[0].set(xlabel="Frequency (GHz) at 45°", ylabel="Total attenuation (dB)")
    axes[1].set(xlabel="Elevation (degrees) at 20 GHz", ylabel="Total attenuation (dB)")
    axes[0].legend()
    save_plot(fig, "05_weather")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true", help="Run only map-free examples")
    args = parser.parse_args()
    print(f"ITU-Rpy {itur.__version__}, P.618-{itu618.get_version()}, P.838-{itu838.get_version()}")
    print(f"London P.618-13: {london_benchmark():.9f} dB (target 0.495317069)")
    for rate in (1, 10, 25, 50):
        print(f"{rate} mm/h at 20 GHz:", itu838.rain_specific_attenuation(rate, 20, 45, 0))
    if not args.offline:
        weather = sweep()
        save_table(weather, "05_weather")
        plot_weather(weather)
