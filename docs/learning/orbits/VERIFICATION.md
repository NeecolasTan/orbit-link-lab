# Orbit verification log

Run `cargo test --locked` in spacecraft_sim first. Save the command, input file, timestep, frame and measured residual for each case.

| Case | Check |
|---|---|
| Baseline | 556 samples including both endpoints. At 5550 s Y is positive. Compare to the analytical position at exactly 5550 s. |
| Refinement | Final error drops as the step shrinks. Estimate order as log₂(error at h / error at h/2). |
| Ellipse | The 7800 m/s case has e ≈ 0.03349 and predicted apoapsis altitude 869.17 km. Allow 0.1 km for sampling. |
| Rotation | Radius preserved within 1 mm. Verify fixed-station velocity vanishes in rotating coordinates. |
| Access | Closest sampled approach to 0° N, 20° E occurs at 330 s. Increasing the mask shortens access. |
| Perturbations | Compare J₂ node rate with −4.86°/day and compare drag to a central-force control. |
| Transfer | Total cost 217.02 ± 0.1 m/s, target altitude 800 ± 0.1 km, e below 0.0001. |
| Negative control | Deliberately offset time by one sample. Position check must fail even when energy passes. |

Use the same frame and epoch for both sides of a comparison. Report the first failing timestamp and the effect of halving the timestep.

[Orbit index](README.md)
