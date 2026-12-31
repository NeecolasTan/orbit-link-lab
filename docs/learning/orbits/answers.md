# Worked answers

## Week 1

The spacecraft passes the initial point by about 5.145 s, so Y is positive by about 39.5 km. Compare positions at equal times to isolate integration error. The higher initial speed raises the opposite side of the orbit.

[Return to exercise](week-01.md)

## Week 2

A smooth trajectory can hide phase drift. Expect ratios near 2 for either Euler method, 4 for Verlet and 16 for RK4 in the asymptotic regime. Energy can oscillate even when phase error grows.

The supplied run ends almost exactly one revolution after launch. Semi-implicit Euler’s errors partly cancel there. With 30, 15 and 7.5 s steps its endpoint orders are 2.00 and 2.00, while the maximum position errors across the run give 0.97 and 0.99. Compare both before identifying the method’s order.

For the supplied circular state at 5550 s, the Rust CLI produced position errors of 1.55472 m at 30 s, 0.089264 m at 15 s and 0.005332 m at 7.5 s. The ratios are 17.42 and 16.74. Taking their base-two logarithms gives observed orders of about 4.12 and 4.07.

[Return to exercise](week-02.md)

## Week 3

Rotation preserves speed and the right angle to position. The inclined ellipse starts at the ascending node and periapsis, giving Ω = ω = ν = 0°. An equatorial orbit has no unique ascending node. A circular orbit has no unique periapsis.

[Return to exercise](week-03.md)

## Week 4

An equatorial station moves east at about 465 m/s in inertial axes. Subtracting ω × r removes that motion. OrbitLab’s last three CSV fields contain inertial velocity expressed on rotating axes, so a rotating-frame derivative needs the correction.

[Return to exercise](week-04.md)

## Week 5

The higher threshold shortens the usable interval on both sides. The peak falls between samples. The 330 s row is near zenith and its range is close to 400 km. The inclined trajectory need not pass over this station.

[Return to exercise](week-05.md)

## Week 6

The cos i term vanishes at 90°. J2 alone produces short-period variations around a secular node drift. Drag reduces orbital energy. Fixed density isolates the effect and cannot establish a realistic orbital lifetime.

For comparison, a 10 s RK4 run over 86400 s with the workbook constants gave a fitted J₂ node rate of −4.887°/day. The drag-only run ended with a semimajor axis about 91.3 m below its initial value. The two-body control drifted about 3.4 mm. The analytical rate predicts the secular trend, while the fitted values also include short-period variations.

[Return to exercise](week-06.md)

## Week 7

At apoapsis the transfer speed is low. A further 107.73 m/s circularizes it. A pure 10° plane change costs roughly 1337 m/s, illustrating the cost of redirecting orbital velocity.

[Return to exercise](week-07.md)

## Week 8

Energy and angular momentum survive a pure phase shift. Equal-time Cartesian position and access event timing expose it. The comparison for J2 and drag uses control runs and secular trends because a Kepler ellipse omits these accelerations.

[Return to exercise](week-08.md)
