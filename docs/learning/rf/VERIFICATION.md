# RF acceptance tests

## Static reference

Use the [baseline](README.md). Check each term to 0.01 dB before rounding. Derive noise independently from kTB and from system temperature.

| Term | Target |
|---|---:|
| EIRP | 12 dBW |
| Free-space loss | 151.3374 dB |
| Carrier | −93.3374 dBm |
| Noise including receiver | −120.9752 dBm |
| C/N₀ | 77.6378 dB-Hz |
| C/N at 100 kHz | 27.6378 dB |
| Margin at 10 dB required C/N | 17.6378 dB |

For an independent OrbitLab check, run `cargo run --release` in the OrbitLab root. Read the first satellite's first row. Feed its range in meters, the baseline RF settings and its elevation into your calculator. Compare loss, power, noise and margin to the CSV precision. With the default starting geometry the margin rounds to +10.30 dB. Increasing extra loss from 2 to 18 dB gives −5.70 dB.

If you are working entirely in Python, use this first-row extract from the Rust CLI. Feed only the range and baseline radio settings into the budget. Use the other columns as check values. The difference from the overhead case comes from the longer slant range.

```csv
range_km,elevation_deg,doppler_hz,power_dbm,snr_db,margin_db,visible,loss_db,noise_dbm
930.873333,32.907943,40726.287587,-100.674049,20.301139,10.301139,1,158.674049,-120.975187
```

In this CSV, `loss_db` contains free-space loss alone. The extra 2 dB enters the received power calculation separately.

## Published rain benchmark

Run this in a fresh Python process to isolate version selection. The first London example supplies the local rain rate so you can test the path model separately from the map lookup. [ITU-Rpy P.618-13 validation](https://itu-rpy.readthedocs.io/en/latest/validation/itur618_13.html)

```python
from itur.models import itu618

itu618.change_version(13)
loss = itu618.rain_attenuation(
    lat=51.5, lon=-0.14, hs=0.031382984, el=31.07699124,
    f=14.25, tau=0, p=1, R001=26.48052,
)
print(loss, loss.value - 0.495317069)
assert abs(loss.value - 0.495317069) < 0.001
```

Record any discrepancy with dependency versions. The [MATLAB P.618-14 example](https://www.mathworks.com/help/satcom/ref/p618propagationlosses.html) uses separate exceedance settings for rain and total attenuation. Its result belongs to that configuration.

## Dynamic and statistical checks

- Compare centered range differences with analytic range rate to 0.01 m/s away from the endpoints. Confirm the FFT peak within one bin.
- Check 0 dB BPSK against 0.07865. Report the exact binomial interval, seed and bit count. Recheck unusual deviations on fresh draws.
- Introduce a 20 dB fade. Confirm power and margin each fall by 20 dB with fixed temperature. Record the bit-rate change needed to restore service.
- Store results as input, prediction, measured value, residual, tolerance and explanation. Include the model edition for every external comparison.

[RF index](README.md)
