"""Week 5. Spherical ground tracks and interpolated contact intervals."""
import numpy as np
from gravity import R, launch, plt, propagate, save_plot
from coordinates import earth_fixed


def geometry(times, states, latitude=0, longitude=20):
    positions, _ = earth_fixed(times, states)
    lat, lon = np.radians([latitude, longitude])
    zenith = np.array([np.cos(lat)*np.cos(lon), np.cos(lat)*np.sin(lon), np.sin(lat)])
    sight = positions - R * zenith
    elevation = np.arcsin(np.clip(sight @ zenith / np.linalg.norm(sight, axis=1), -1, 1))
    x, y, z = positions.T
    return np.degrees(np.arctan2(y, x)), np.degrees(np.arctan2(z, np.hypot(x, y))), np.degrees(elevation)


def intervals(times, elevation, mask):
    visible = elevation >= mask
    boundaries = [times[0]] if visible[0] else []
    for i in np.flatnonzero(visible[1:] != visible[:-1]):
        weight = (mask - elevation[i]) / (elevation[i+1] - elevation[i])
        boundaries.append(times[i] + weight * (times[i+1] - times[i]))
    if visible[-1]:
        boundaries.append(times[-1])
    return list(zip(boundaries[::2], boundaries[1::2]))


def draw_track(ax, lon, lat, name):
    # Break the polyline at the date line.
    breaks = np.flatnonzero(abs(np.diff(lon)) > 180) + 1
    ax.plot(np.insert(lon, breaks, np.nan), np.insert(lat, breaks, np.nan), label=name)
    ax.set(xlabel="Longitude (°)", ylabel="Latitude (°)", xlim=(-180,180), ylim=(-90,90))


if __name__ == "__main__":
    fig, axes = plt.subplots(2, figsize=(10, 7))
    for inclination in (0, 53):
        times, states = propagate(launch(inclination=inclination))
        lon, lat, elevation = geometry(times, states)
        draw_track(axes[0], lon, lat, f"{inclination}°")
        axes[1].plot(times, elevation)
        print(f"{inclination}° peak at {times[elevation.argmax()]} s")
        for mask in (5, 15):
            print(f"{mask}° intervals (s):", np.array(intervals(times, elevation, mask)))
    axes[0].scatter(20, 0, marker="*", color="black", label="Station")
    axes[0].legend()
    axes[1].set(xlabel="Time (s)", ylabel="Elevation (°)")
    save_plot(fig, "05_tracks")
