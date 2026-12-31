"""Week 1. Keep powers linear until you need a logarithmic display."""
import math

from constants import C


def db(ratio: float) -> float:
    """Convert a positive linear power ratio to decibels."""
    if not math.isfinite(ratio) or ratio <= 0:
        raise ValueError("Expected a positive finite power ratio")
    return 10 * math.log10(ratio)


def linear(gain_db: float) -> float:
    return 10 ** (gain_db / 10)


def watts_to_dbm(watts: float) -> float:
    return db(watts / 0.001)


def dbm_to_watts(dbm: float) -> float:
    return 0.001 * linear(dbm)


def wavelength(frequency_hz: float) -> float:
    """Distance in meters travelled in one cycle."""
    if not math.isfinite(frequency_hz) or frequency_hz <= 0:
        raise ValueError("Expected a positive finite frequency in Hz")
    return C / frequency_hz


if __name__ == "__main__":
    for ghz in (1.57542, 2.2, 12, 30):
        print(f"{ghz:g} GHz -> {100 * wavelength(ghz * 1e9):.4f} cm")
    for watts in (1, 2, 100):
        print(f"{watts} W = {watts_to_dbm(watts):.4f} dBm")
    total = dbm_to_watts(-100) + dbm_to_watts(-100)
    print(f"Combined noise: {total:g} W = {watts_to_dbm(total):.4f} dBm")
    print(f"Across 100 kHz: {watts_to_dbm(total / 100_000):.4f} dBm/Hz")
