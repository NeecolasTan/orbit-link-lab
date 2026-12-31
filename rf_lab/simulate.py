"""Week 8. Compare fixed-gain and dish links on the same straight flyby."""
import argparse
import math
from pathlib import Path
import tomllib

from antenna import dish_gain
from doppler import HEIGHT, SPEED, distance, doppler
from link_budget import budget
from modulation import ber, required_ebn0
from plots import dashboard, save_table
from receiver import receiver
from units import db


def simulate(config: dict, mode: str) -> list[dict]:
    frequency = config["frequency_hz"]
    gain = config["gain_dbi"]
    if mode == "dish":
        gain = dish_gain(config["dish_m"], frequency)
    threshold = required_ebn0(config["target_ber"])
    rows = []
    for t in range(-60, 61):
        range_m = float(distance(t))
        elevation = math.degrees(math.atan2(HEIGHT, abs(SPEED * t)))
        link = budget(range_m, frequency, gain, config["extra_db"],
                      config["tx_dbw"], config["tx_gain_dbi"], config["feed_db"])
        rx = receiver(link, config["antenna_k"], config["nf_db"],
                      config["bandwidth_hz"], config["bit_rate"])
        margin = rx["ebn0_db"] - threshold
        visible = elevation >= config["mask_deg"]
        rows.append(dict(
            mode=mode, time_s=t, range_m=range_m, elevation_deg=elevation,
            doppler_hz=float(doppler(t, frequency)), **link, **rx,
            ber=ber(rx["ebn0_db"]), required_ebn0_db=threshold,
            orbitlab_margin_db=rx["cn_db"] - config["required_cn_db"],
            bpsk_margin_db=margin, visible=visible, bpsk_active=visible and margin >= 0,
            faded_margin_db=margin - config["fade_db"],
        ))
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", type=Path)
    args = parser.parse_args()
    with args.config.open("rb") as stream:
        config = tomllib.load(stream)
    name = "08_" + args.config.stem
    rows = []
    closest = []
    for mode in ("fixed", "dish"):
        flight = simulate(config, mode)
        rows.extend(flight)
        peak = min(flight, key=lambda row: row["range_m"])
        faded = peak["faded_margin_db"]
        closest.append({**config, **peak, "plus_2_db": faded + 2,
                        "half_rate_db": faded + db(2)})
        print(f"{mode}: C/N margin {peak['orbitlab_margin_db']:.3f} dB, "
              f"BPSK margin {peak['bpsk_margin_db']:.3f} dB")
        print(f"With {config['fade_db']} dB fade: {faded:.3f} dB, "
              f"+2 dB gain: {faded + 2:.3f} dB, half rate: {faded + db(2):.3f} dB")
    save_table(rows, name + "_pass")
    save_table(closest, name + "_budget")
    dashboard(rows, config, name)


if __name__ == "__main__":
    main()
