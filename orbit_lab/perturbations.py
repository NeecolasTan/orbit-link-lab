"""Week 6. Isolate Earth's quadrupole and a constant-density drag experiment."""
import numpy as np
from coordinates import SPIN
from gravity import MU, R0, energy, gravity, launch, plt, propagate, save_plot

J2 = 0.00108263
RE = 6_378_137.0


def oblate(state):
    x, y, z = state[:3]
    radius = np.linalg.norm(state[:3])
    q = 5 * (z / radius)**2
    scale = 1.5 * J2 * MU * RE**2 / radius**5
    return gravity(state) + scale * np.array([x*(q-1), y*(q-1), z*(q-3)])


def drag(state):
    x, y = state[:2]
    relative = state[3:] - np.array([-SPIN*y, SPIN*x, 0])
    # Density (kg/m³), drag coefficient and area per mass (m²/kg).
    return gravity(state) - 0.5 * 1e-12 * 2.2 * 0.01 * np.linalg.norm(relative) * relative


def diagnostics(times, states):
    momentum = np.cross(states[:, :3], states[:, 3:])
    node = np.degrees(np.unwrap(np.arctan2(momentum[:, 0], -momentum[:, 1])))
    axis = -MU / (2 * energy(states))
    rate = np.polyfit(times / 86400, node, 1)[0]
    return node, axis - axis[0], rate


def secular_rate():
    rate = -1.5 * J2 * (RE/R0)**2 * np.sqrt(MU/R0**3) * np.cos(np.radians(53))
    return np.degrees(rate) * 86400


if __name__ == "__main__":
    print(f"Analytical J2 estimate {secular_rate():.5f}°/day")
    fig, axes = plt.subplots(2, figsize=(9, 6))
    for force in (gravity, oblate, drag):
        for step in (10, 5):
            times, states = propagate(launch(inclination=53), 86400, step, acceleration=force)
            node, change, rate = diagnostics(times, states)
            print(f"{force.__name__}, {step}s: {rate:.6f}°/day, Δa {change[-1]:.5f} m")
            if step == 10:
                axes[0].plot(times/3600, node, label=force.__name__)
                axes[1].plot(times/3600, change)
    axes[0].set_ylabel("Node longitude (°)")
    axes[0].legend()
    axes[1].set(xlabel="Time (h)", ylabel="Change in semimajor axis (m)", yscale="symlog")
    save_plot(fig, "06_perturbations")
