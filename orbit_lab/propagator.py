"""Week 8. Generate a reproducible report with independent position references."""
import numpy as np
from gravity import (BASE, MU, OUTPUT, R0, V0, circular, launch, plt,
                     propagate, save_plot, save_states)
from ground_tracks import geometry, draw_track, intervals
from maneuvers import transfer, ARRIVAL, BURN1, BURN2
from perturbations import diagnostics, oblate, drag, secular_rate


def ellipse(times, speed=7800):
    """Equatorial launch at periapsis. Solve Kepler's equation without RK4."""
    a = 1 / (2/R0 - speed**2/MU)
    e = 1 - R0/a
    mean = times * np.sqrt(MU/a**3)
    anomaly = mean.copy()
    for _ in range(20):
        residual = anomaly - e*np.sin(anomaly) - mean
        if np.max(abs(residual)) < 1e-12:
            break
        anomaly -= residual / (1 - e*np.cos(anomaly))
    else:
        raise ArithmeticError("Kepler solver did not converge")
    return np.column_stack((a*(np.cos(anomaly)-e), a*np.sqrt(1-e**2)*np.sin(anomaly),
                            np.zeros_like(anomaly)))


def cases():
    for name, start in (("baseline", BASE), ("ellipse", launch(7800)),
                        ("inclined", launch(inclination=53))):
        times, states = propagate(start)
        reference = ellipse(times) if name == "ellipse" else circular(times)
        if name == "inclined":
            reference[:, 1:] = reference[:, 1:2] * start[4:] / V0
        yield name, times, states, reference, "Kepler"
    for force in (oblate, drag):
        times, states = propagate(launch(inclination=53), 86400, 10, acceleration=force)
        _, refined = propagate(launch(inclination=53), 86400, 5, acceleration=force)
        yield force.__name__, times, states, refined[::2, :3], "5 s RK4"
    times, states = transfer()
    fine_t, fine = transfer(5)
    # Both runs split at the same burn. Match times rather than assuming a stride.
    indices = np.searchsorted(fine_t, times)
    np.testing.assert_allclose(fine_t[indices], times, atol=1e-8, rtol=0)
    yield "transfer", times, states, fine[indices, :3], "5 s RK4"


def report():
    lines = ["# Equal-time validation", "",
             "All states use inertial meters and seconds. Station at 0° N, 20° E.",
             "See baseline.toml for the starting configuration. Each CSV includes its initial state.",
             f"Transfer burns {BURN1:.4f} and {BURN2:.4f} m/s at 0 and {ARRIVAL:.4f} s.", ""]
    for name, times, states, reference, model in cases():
        error = np.linalg.norm(states[:, :3] - reference, axis=1)
        save_states(name, times, states)
        settings = [
            f'model = "{name}"',
            f'duration_s = {times[-1]}',
            f'timestep_s = {times[1]}',
            f'position_m = {states[0,:3].tolist()}',
            f'velocity_m_s = {states[0,3:].tolist()}',
        ]
        if name == "transfer":
            settings.extend([f'arrival_s = {ARRIVAL}', f'arrival_burn_m_s = {BURN2}'])
        (OUTPUT / f"{name}.toml").write_text("\n".join(settings)+"\n")
        lon, lat, elevation = geometry(times, states)
        np.savetxt(OUTPUT / f"{name}_errors.csv", np.column_stack((times, error, lon, lat, elevation)),
                   header="time_s,error_m,lon_deg,lat_deg,elevation_deg", delimiter=",", comments="")
        fig, axes = plt.subplots(1, 3, figsize=(13, 4))
        axes[0].plot(times, error)
        axes[0].set(xlabel="Time (s)", ylabel=f"Residual vs {model} (m)")
        draw_track(axes[1], lon, lat, name)
        axes[2].plot(states[:,0]/1000, states[:,1]/1000)
        axes[2].set(xlabel="Inertial X (km)", ylabel="Inertial Y (km)", aspect="equal")
        save_plot(fig, name)
        lines.extend([f"## {name}", "", f"Step {times[1]:g} s, duration {times[-1]:.3f} s. "
                      f"Maximum difference vs {model} = {error.max():.6f} m.", ""])
        for mask in (5, 15):
            windows = intervals(times, elevation, mask)
            text = ", ".join(f"{a:.2f}–{b:.2f}" for a,b in windows)
            lines.append(f"- {mask}° access (s) — {text or 'none'}")
        if name == "baseline":
            shifted = np.linalg.norm(states[1:, :3] - reference[:-1], axis=1)
            lines.append(f"- One-row shift fails at t=0 by {shifted[0]:.1f} m (1 m limit).")
            assert error.max() < 1 < shifted[0]
        if name in ("oblate", "drag"):
            _, axis, rate = diagnostics(times, states)
            lines.append(f"- Node rate {rate:.5f}°/day, final Δa {axis[-1]:.4f} m.")
            if name == "oblate":
                lines.append(f"- First-order J2 prediction {secular_rate():.5f}°/day.")
        lines.extend(["", f"[Inputs]({name}.toml) · [States]({name}.csv) · [Errors]({name}_errors.csv)", "",
                      f"![{name}]({name}.png)", ""])
    (OUTPUT / "report.md").write_text("\n".join(lines))
    print(OUTPUT / "report.md")


if __name__ == "__main__":
    report()
