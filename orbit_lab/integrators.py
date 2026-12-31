"""Week 2. Compare equal-time errors, including the sibling Rust CLI when available."""
from pathlib import Path
import subprocess
import shutil
import tempfile

import numpy as np
from gravity import ROOT, OUTPUT, circular, energy, plt, propagate, rk4, save_plot


def euler(y, h, acceleration):
    return y + h * np.concatenate((y[3:], acceleration(y)))


def semi_implicit(y, h, acceleration):
    velocity = y[3:] + h * acceleration(y)
    return np.concatenate((y[:3] + h * velocity, velocity))


def verlet(y, h, acceleration):
    # For forces depending on position only, kick half a step on each side.
    half = y[3:] + h * acceleration(y) / 2
    result = np.concatenate((y[:3] + h * half, half))
    result[3:] += h * acceleration(result) / 2
    return result


def compare_rust(times, states):
    project = ROOT.parent.parent / "spacecraft_sim"
    if not (project / "Cargo.toml").exists() or not shutil.which("cargo"):
        print("Rust comparison unavailable. Using the analytical checks.")
        return
    with tempfile.TemporaryDirectory() as folder:
        cfg = Path(folder) / "run.toml"
        lines = (ROOT / "baseline.toml").read_text().splitlines()
        cfg.write_text("\n".join(f"timestep_s = {times[1]}" if line.startswith("timestep_s") else line
                                 for line in lines))
        output = subprocess.check_output(["cargo", "run", "--quiet", "--locked",
                                          "--target-dir", str(ROOT / "output/cargo"), "--",
                                          "--config", str(cfg)], cwd=project, text=True)
    (OUTPUT / f"02_rust_{times[1]:g}s.csv").write_text(output)
    rust = np.loadtxt(output.splitlines(), delimiter=",", skiprows=1)
    np.testing.assert_allclose(times, rust[:, 0], atol=1e-9, rtol=0)
    difference = np.linalg.norm(rust[:, 1:4] - states[:, :3], axis=1)
    print(f"Rust vs Python maximum position difference: {difference.max():.3e} m")
    np.testing.assert_allclose(difference, 0, atol=0.001)


if __name__ == "__main__":
    steps = [30, 15, 7.5]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    for method in (euler, semi_implicit, verlet, rk4):
        errors, peaks, drifts = [], [], []
        for step in steps:
            times, states = propagate(step=step, method=method)
            if method == rk4:
                compare_rust(times, states)
            residual = np.linalg.norm(states[:, :3] - circular(times), axis=1)
            errors.append(residual[-1])
            peaks.append(residual.max())
            values = energy(states)
            drifts.append(np.max(abs(values / values[0] - 1)))
        print(method.__name__, "errors (m)", np.array(errors), "orders", -np.diff(np.log2(errors)))
        print("Order using maximum error over the orbit:", -np.diff(np.log2(peaks)))
        for ax, values in zip(axes, (errors, drifts)):
            ax.loglog(steps, values, "o-", label=method.__name__)
            ax.set_xlabel("Step (s)")
    axes[0].set_ylabel("Final position error (m)")
    axes[1].set_ylabel("Peak fractional energy drift")
    axes[0].legend()
    save_plot(fig, "02_integrators")
