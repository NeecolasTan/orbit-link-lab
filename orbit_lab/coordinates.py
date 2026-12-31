"""Week 4. Inertial to rotating axes, aligned at time zero."""
import numpy as np
from gravity import R, propagate

SPIN = 2 * np.pi / 86164.09


def rotate(vectors, angles):
    x, y, z = vectors.T
    c, s = np.cos(angles), np.sin(angles)
    return np.column_stack((c*x - s*y, s*x + c*y, z))


def earth_fixed(times, states):
    positions = rotate(states[:, :3], -SPIN * times)
    # Rotating components alone would still describe inertial velocity.
    velocities = rotate(states[:, 3:], -SPIN * times) - np.cross([0, 0, SPIN], positions)
    return positions, velocities


if __name__ == "__main__":
    for step in (10, 5):
        times, states = propagate(step=step)
        positions, velocities = earth_fixed(times, states)
        derivative = (positions[2:] - positions[:-2]) / (2 * step)
        error = np.linalg.norm(derivative - velocities[1:-1], axis=1)
        print(f"{step} s: max derivative residual {error.max():.5f} m/s")
        station = rotate(np.tile([R, 0, 0], (len(times), 1)), times * SPIN)
        inertial = np.column_stack((station, np.cross([0, 0, SPIN], station)))
        _, velocity = earth_fixed(times, inertial)
        print("Station peak speed (m/s)", np.linalg.norm(velocity, axis=1).max())
