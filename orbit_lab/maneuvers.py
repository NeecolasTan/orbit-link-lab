"""Week 7. A two-impulse transfer with a shortened step at apoapsis."""
import numpy as np
from gravity import MU, R, R0, V0, energy, launch, plt, propagate, save_plot
from orbital_elements import elements

TARGET = R + 800_000
AXIS = (R0 + TARGET) / 2
ARRIVAL = np.pi * np.sqrt(AXIS**3 / MU)
BURN1 = np.sqrt(MU * (2/R0 - 1/AXIS)) - V0
BURN2 = np.sqrt(MU/TARGET) - np.sqrt(MU * (2/TARGET - 1/AXIS))


def transfer(step=10):
    t1, first = propagate(launch(V0 + BURN1), ARRIVAL, step)
    after = first[-1].copy()
    # Prograde follows the arrival velocity, now pointing along −Y.
    after[3:] += BURN2 * after[3:] / np.linalg.norm(after[3:])
    t2, second = propagate(after, 2 * np.pi * np.sqrt(TARGET**3/MU), step)
    return np.concatenate((t1[:-1], ARRIVAL+t2)), np.vstack((first[:-1], second))


if __name__ == "__main__":
    times, states = transfer()
    print(f"Burns {BURN1:.3f} + {BURN2:.3f} = {BURN1+BURN2:.3f} m/s at 0 and {ARRIVAL:.3f} s")
    print(f"10° plane change {2*V0*np.sin(np.radians(5)):.2f} m/s")
    print("Final eccentricity", elements(states[-1])["e"])
    fig, axes = plt.subplots(2, figsize=(9, 6))
    axes[0].plot(times, (np.linalg.norm(states[:, :3], axis=1)-R)/1000)
    axes[0].set_ylabel("Altitude (km)")
    axes[1].step(times, energy(states)/1e6, where="post")
    axes[1].set(xlabel="Time (s)", ylabel="Energy (MJ/kg)")
    for ax in axes:
        for burn in (0, ARRIVAL):
            ax.axvline(burn, linestyle="--", color="C1")
    save_plot(fig, "07_transfer")
