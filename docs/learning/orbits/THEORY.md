# From a state vector to a ground track

Use SI units throughout. Write **r**, **v** for vectors, r and v for their magnitudes. Use μ = 3.986004418 × 10¹⁴ m³/s², spherical radius R = 6371000 m and spin ωE = 2π/86164.09 rad/s. Angles in code are radians.

## Dynamics and integration

Gravity gives a(r) = −μ **r**/r³. A circular orbit has angular speed n = √(μ/r³). For the baseline, **r**(t) = r[cos(nt), sin(nt), 0]. At step size h use one of these updates.

- Forward Euler adds h **v** and h **a** to position and velocity using the old state.
- Semi-implicit Euler updates velocity first and uses that new velocity for position.
- Velocity Verlet computes **r**′ = **r** + h **v** + h² **a**/2, then **v**′ = **v** + h(**a** + **a**′)/2 for position-dependent forces.
- RK4 evaluates the derivative [**v**, **a**] at the start, two predicted midpoints and a predicted endpoint. Weight these slopes 1, 2, 2, 1 and multiply the sum by h/6. See the [Rust stages](https://github.com/NeecolasTan/spacecraft_sim/blob/master/src/physics/translation.rs).

## Recover the elements

Specific energy ε = v²/2 − μ/r gives semimajor axis a = −μ/(2ε) for bound motion. Angular momentum **H** = **r** × **v** is perpendicular to the orbit. Eccentricity vector **e** = (**v** × **H**)/μ − **r**/r points toward periapsis. Its length is eccentricity e.

Let **N** = [0,0,1] × **H** and **u** = **H**/‖**H**‖. Define angle(p,q) = atan2(**u** · (p × q), p · q), wrapped into [0,2π).

- Inclination i = acos(u_z). Ascending node longitude Ω = atan2(N_y,N_x).
- Argument of periapsis ω = angle(**N**,**e**). True anomaly ν = angle(**e**,**r**).
- For circular inclined motion use angle(**N**,**r**). For circular equatorial motion use atan2(y,x). For an equatorial prograde ellipse use longitude of periapsis atan2(e_y,e_x). Treat e or sin i below 10⁻⁸ as degenerate for these examples.

## Independent ellipse and maneuvers

For the equatorial ellipse starting at periapsis, M = √(μ/a³)t. Start E at M. Subtract (E − e sin E − M)/(1 − e cos E) until the absolute residual is below 10⁻¹², with a 20-step limit. Then x = a(cos E − e), y = a√(1−e²) sin E, z = 0.

For transfer radii r₁ and r₂ set a = (r₁+r₂)/2. Vis-viva gives v(r) = √(μ(2/r − 1/a)). Subtract circular speed at departure from v(r₁), then subtract v(r₂) from circular speed at arrival. A pure plane rotation at speed v costs 2v sin(Δi/2).

## Earth-fixed motion

Rotate by −ωE t about Z with matrix rows [cos θ, −sin θ, 0], [sin θ, cos θ, 0], [0,0,1] for θ = −ωE t. Call this rotation Q. Then **rF** = Q **r** and **vF** = Q **v** − [0,0,ωE] × **rF**.

At latitude φ and longitude λ, station zenith **z** = [cos φ cos λ, cos φ sin λ, sin φ]. The line of sight **d** = **rF** − R **z** gives elevation asin((**d** · **z**)/‖**d**‖). Clamp the argument to [−1,1].

## Perturbations

Use J₂ = 0.00108263 and equatorial reference radius Re = 6378137 m for the J₂ term. Set q = 5z²/r². Add this acceleration to central gravity.

```text
a_J2 = (3 J₂ μ Re² / (2 r⁵)) [x(q−1), y(q−1), z(q−3)]
dΩ/dt ≈ −1.5 J₂ √(μ/a³) (Re / (a(1−e²)))² cos i
v_rel = v − [0,0,ωE] × r
a_drag = −0.5 ρ Cd (A/m) ‖v_rel‖ v_rel
```

Density ρ is kg/m³, Cd is dimensionless, A/m is cross-section per unit mass in m²/kg. Keep the same initial state in every control run.

[Orbit index](README.md)
