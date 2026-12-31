"""Week 1. SI units throughout. Each row is [x,y,z,vx,vy,vz] in inertial axes."""
import os
from pathlib import Path
import tomllib

import numpy as np

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "output"
os.environ.setdefault("MPLCONFIGDIR", str(OUTPUT / ".matplotlib"))
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

MU = 3.986004418e14
R = 6_371_000.0
with (ROOT / "baseline.toml").open("rb") as stream:
    config = tomllib.load(stream)
initial = config["initial_conditions"]
BASE = np.array(initial["position_m"] + initial["velocity_m_s"], dtype=float)
DURATION = config["simulation"]["duration_s"]
STEP = config["simulation"]["timestep_s"]
R0 = BASE[0]
V0 = BASE[4]
PERIOD = 2 * np.pi * np.sqrt(R0**3 / MU)


def launch(speed=V0, inclination=0):
    """Rotate tangential velocity about +X, preserving speed."""
    angle = np.radians(inclination)
    return np.array([R0, 0, 0, 0, speed * np.cos(angle), speed * np.sin(angle)])


def gravity(state):
    position = state[:3]
    return -MU * position / np.linalg.norm(position)**3


def energy(states):
    return np.sum(states[..., 3:]**2, axis=-1) / 2 - MU / np.linalg.norm(states[..., :3], axis=-1)


def circular(times):
    angle = 2 * np.pi * times / PERIOD
    return R0 * np.column_stack((np.cos(angle), np.sin(angle), np.zeros_like(angle)))


def rk4(state, dt, acceleration):
    def slope(y):
        return np.concatenate((y[3:], acceleration(y)))

    k1 = slope(state)
    k2 = slope(state + dt * k1 / 2)
    k3 = slope(state + dt * k2 / 2)
    k4 = slope(state + dt * k3)
    return state + dt * (k1 + 2*k2 + 2*k3 + k4) / 6


def propagate(start=BASE, duration=DURATION, step=STEP, method=rk4, acceleration=gravity):
    """Shorten the final step to land exactly on a requested event."""
    if step <= 0 or duration <= 0:
        raise ValueError("Duration and timestep must be positive")
    times = np.append(np.arange(0, duration, step), duration)
    states = np.empty((len(times), 6))
    states[0] = start
    for i, dt in enumerate(np.diff(times)):
        states[i+1] = method(states[i], dt, acceleration)
    return times, states


def save_states(name, times, states):
    OUTPUT.mkdir(exist_ok=True)
    np.savetxt(OUTPUT / f"{name}.csv", np.column_stack((times, states)), delimiter=",",
               comments="", header="time_s,x_m,y_m,z_m,vx_m_s,vy_m_s,vz_m_s")


def save_plot(fig, name):
    OUTPUT.mkdir(exist_ok=True)
    path = OUTPUT / f"{name}.png"
    fig.tight_layout()
    fig.savefig(path, dpi=135)
    plt.close(fig)
    print(path)


if __name__ == "__main__":
    times, states = propagate()
    _, ellipse = propagate(launch(7800))
    save_states("01_baseline", times, states)
    error = np.linalg.norm(states[:, :3] - circular(times), axis=1)
    print(f"Speed {V0:.5f} m/s, period {PERIOD:.5f} s, final Y {states[-1,1]:.3f} m")
    print(f"Equal-time error {error[-1]:.6f} m, initial acceleration {gravity(BASE)} m/s²")
    fig, axes = plt.subplots(2, 2, figsize=(10, 7))
    for run, label in [(states, "Circular"), (ellipse, "7800 m/s")]:
        axes[0,0].plot(times, (np.linalg.norm(run[:, :3], axis=1) - R)/1000, label=label)
        axes[0,1].plot(times, energy(run)/1e6)
    axes[0,0].legend()
    axes[0,0].set_ylabel("Altitude (km)")
    axes[0,1].set_ylabel("Specific energy (MJ/kg)")
    axes[1,0].plot(times, np.linalg.norm(states[:, :3] - BASE[:3], axis=1)/1000)
    axes[1,0].set_ylabel("Distance from launch (km)")
    axes[1,1].plot(times, error)
    axes[1,1].set_ylabel("Equal-time error (m)")
    for ax in axes.flat:
        ax.set_xlabel("Elapsed time (s)")
    save_plot(fig, "01_gravity")
