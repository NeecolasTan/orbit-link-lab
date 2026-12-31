# Reading guide

- **Weeks 1–2** — Sketch the antenna patterns from [STK](https://help.agi.com/stk/Content/comm/CommRadarA-02.htm). For more detail see Balanis, *Antenna Theory*, on aperture and directivity, and Pozar, *Microwave Engineering*, on power and noise.
- **Weeks 3–4** — Derive the [MATLAB satellite link budget](https://www.mathworks.com/help/satcom/gs/satellite-link-budget.html). Match your report columns to [STK communications links](https://help.agi.com/stk/content/comm/CommRadar10-01.htm) and the [Satellite Link Budget Analyzer](https://www.mathworks.com/help/satcom/gs/get-started-with-satellite-link-budget-app.html). Compare the reference planes before comparing numbers.
- **Week 5** — Use the [model register](MODELS.md) for individual ITU recommendations, the [ITU-Rpy API](https://itu-rpy.readthedocs.io/en/latest/apidoc/itur.html) for argument units and the [validation tables](https://itu-rpy.readthedocs.io/en/latest/validation.html) for numerical targets.
- **Week 6** — Work through [PySDR](https://pysdr.org/) on IQ sampling and frequency-domain displays. Connect the signed peak to range rate.
- **Weeks 7–8** — Check the [BER equations](https://www.mathworks.com/help/comm/ug/analytical-expressions-used-in-berawgn-function-and-bit-error-rate-analysis-app.html). For coding and detection theory see Proakis and Salehi, *Digital Communications*.

The commercial tools supply published models and report conventions. All required calculations use Python or the existing Rust CLI.

[RF index](README.md)
