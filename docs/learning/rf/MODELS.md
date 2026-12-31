# Model register

Use explicit model names in reports. Record software version, recommendation edition, digital map set, frequency, geometry, polarization and the receiver reference plane. The ranges below describe workbook use or stated model limits. Check the linked edition before extrapolating.

| Model and source | When to use it | Limitation and independent check |
|---|---|---|
| [STK antenna patterns](https://help.agi.com/stk/Content/comm/CommRadarA-02.htm) | Peak parabolic gain and Gaussian main-lobe studies, electrically large dish | Week 2 uses an approximate beamwidth. Compare peak and half-power points separately. Sidelobes require a full pattern. |
| [P.525](https://www.itu.int/rec/R-REC-P.525/en) | Clear far-field spreading, 2.2–30 GHz exercises | Verify with Friis. Excludes obstructions, atmosphere and multipath. |
| [MATLAB noise cascade](https://www.mathworks.com/help/phased/ref/noisefigure.html) | Matched stages at the chosen frequency | Gains and figures depend on frequency. Check cable-first at 290 K. |
| [P.838](https://www.itu.int/rec/R-REC-P.838/en) | Specific rain attenuation, 1–1000 GHz for P.838-3 | Use polarization and elevation dependent coefficients. Check against ITU-Rpy at the same rain rate. |
| [P.837](https://www.itu.int/rec/R-REC-P.837/en) and [P.839](https://www.itu.int/rec/R-REC-P.839/en) | Site rainfall statistics and rain height | Geographical inputs. Compare mapped and explicitly supplied R₀.₀₁ in the rain case. |
| [P.676](https://www.itu.int/rec/R-REC-P.676/en) | Oxygen and water vapour, week 5 microwave bands | Exact and approximate methods differ. Compare the gas term at fixed pressure, temperature and humidity. |
| [P.840](https://www.itu.int/rec/R-REC-P.840/en) | Cloud and fog absorption using liquid water | Check the liquid water column and edition. Compare the cloud term alone. |
| [P.453](https://www.itu.int/rec/R-REC-P.453/en) | Radio refractivity and wet-term statistics | Meteorological input for scintillation. Verify site and time percentile. |
| [P.618](https://www.itu.int/rec/R-REC-P.618/en) | Earth-space combination. Keep the rain exercise at or below 30 GHz and 0.001–5% | Annual site statistics. Compare a matched [validation case](VERIFICATION.md). Treat the 5° row as a boundary study and check component elevation limits. |
| [MATLAB Doppler](https://www.mathworks.com/help/satcom/ref/matlabshared.satellitescenario.satellite.dopplershift.html) | First-order one-way motion, speed much less than c | Compare against range differences. Excludes oscillator error and two-way turnaround. |
| [MATLAB BER](https://www.mathworks.com/help/comm/ug/analytical-expressions-used-in-berawgn-function-and-bit-error-rate-analysis-app.html) | Coherent uncoded BPSK and Gray QPSK in white Gaussian noise | Assumes ideal timing and phase. Check theory against sampled bits. |

[RF index](README.md)
