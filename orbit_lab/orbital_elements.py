"""Week 3. Convert an inertial state to Keplerian elements and handle singular angles."""
import numpy as np
from numpy.linalg import norm
from gravity import MU, R, energy, launch


def elements(state):
    r, v = state[:3], state[3:]
    h = np.cross(r, v)
    normal = h / norm(h)
    node = np.cross([0, 0, 1], normal)
    eccentricity = np.cross(v, h) / MU - r / norm(r)
    e = norm(eccentricity)
    a = -MU / (2 * energy(state))

    def angle(p, q):
        # atan2 preserves which side of the reference vector the point lies on.
        return np.degrees(np.arctan2(np.cross(p, q) @ normal, p @ q)) % 360

    values = dict(a_m=a, e=e, inclination_deg=np.degrees(np.arccos(np.clip(normal[2], -1, 1))),
                  apoapsis_km=(a * (1 + e) - R) / 1000)
    ascending = norm(node) >= 1e-8
    if ascending:
        values["node_deg"] = np.degrees(np.arctan2(node[1], node[0])) % 360
    if e >= 1e-8:
        values["true_anomaly_deg"] = angle(eccentricity, r)
        if ascending:
            values["argument_periapsis_deg"] = angle(node, eccentricity)
        else:
            values["longitude_periapsis_deg"] = angle([1, 0, 0], eccentricity)
    elif ascending:
        values["argument_latitude_deg"] = angle(node, r)
    else:
        values["true_longitude_deg"] = angle([1, 0, 0], r)
    return values


if __name__ == "__main__":
    for state in (launch(7800), launch(7800, 53), launch(inclination=53), launch()):
        print("Velocity (m/s)", state[3:])
        for name, value in elements(state).items():
            print(f"  {name}: {value:.8f}")
