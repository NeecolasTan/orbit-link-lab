"""Week 4. Refer every noise contribution to the antenna terminals."""
from constants import K, T0
from link_budget import budget
from units import db, linear, watts_to_dbm


def cascade(stages: list[tuple[float, float]]) -> float:
    """Total noise figure in dB for (gain dB, noise figure dB) stages."""
    previous_gain = 1.0
    factor = 1.0
    for gain_db, nf_db in stages:
        factor += (linear(nf_db) - 1) / previous_gain
        previous_gain *= linear(gain_db)
    return db(factor)


def receiver(link: dict, antenna_k: float = 290, nf_db: float = 3,
             bandwidth_hz: float = 1e5, bit_rate: float = 1e5) -> dict[str, float]:
    """Compute C/N by kTB and independently from G/T."""
    system_k = antenna_k + T0 * (linear(nf_db) - 1)
    noise = watts_to_dbm(K * system_k * bandwidth_hz)
    gt = link["gain_dbi"] - db(system_k)
    cn0 = link["isotropic_dbw"] + gt - db(K)
    cn = link["power_dbm"] - noise
    return dict(system_k=system_k, noise_dbm=noise, gt_db_k=gt, cn0_db_hz=cn0,
                cn_db=cn, ebn0_db=cn0 - db(bit_rate), residual_db=cn - (cn0 - db(bandwidth_hz)))


if __name__ == "__main__":
    cable, lna = (-2, 2), (20, 1)
    for pair in ([cable, lna], [lna, cable]):
        chain = pair + [(-6, 6), (-2, 2), (0, 5)]
        print(f"{pair}: pair NF {cascade(pair):.3f} dB, full NF {cascade(chain):.3f} dB")
    baseline = budget(400_000)
    print("Baseline:", receiver(baseline))
    print("Sensitivity at 10 dB C/N:", receiver(baseline)["noise_dbm"] + 10, "dBm")
    for temperature in range(50, 501, 50):
        print(f"{temperature} K: C/N {receiver(baseline, temperature)['cn_db']:.3f} dB")
    for bandwidth, rate in ((1e5, 1e5), (2e5, 1e5), (1e5, 2e5)):
        row = receiver(baseline, bandwidth_hz=bandwidth, bit_rate=rate)
        print(f"{bandwidth:g} Hz, {rate:g} bit/s: C/N {row['cn_db']:.3f}, Eb/N0 {row['ebn0_db']:.3f} dB")
