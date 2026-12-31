# RF equation sheet

Use log₁₀ throughout. Lowercase linear powers are in watts. Express ratios in linear units unless marked dB. Use c = 299,792,458 m/s, k = 1.380649 × 10⁻²³ J/K and reference temperature T₀ = 290 K.

| Calculation | Equation | Inputs and output |
|---|---|---|
| Wave and resistor | λ = c/f, P = V²/R | f in Hz, λ in m, RMS volts, resistance Ω, power W |
| Power level | dBW = 10 log(P/1 W), dBm = dBW + 30 | P in watts, inverse P = 10^((dBm−30)/10) |
| Gain ratio | GdB = 10 log G | G = output/input power, G = 10^(GdB/10) |
| Aperture | Ae = ηπD²/4 = Gλ²/(4π) | efficiency η, diameter D in m, area m², linear gain G |
| Dish and pointing | G = η(πD/λ)², β ≈ 70λ/D, Lp ≈ 12(θ/β)² | full beamwidth β and offset θ in degrees, loss dB |
| Linear polarization | Lpol = −10 log(cos²ψ) | misalignment ψ, positive loss dB |
| EIRP | Pt + Gt − Lt | transmit power dBW, gain dBi, feed loss dB |
| Spherical geometry | d = √((R+h)² − R²cos²e) − R sin e | Earth radius R, altitude h and range d in m, elevation e |
| Friis | Pr = Pt Gt Gr (λ/(4πd))² | matched aligned antennas, watts and linear gains |
| Free-space loss | Lfs = 20 log(4πd/λ) | positive dB with matching length units |
| Carrier at antenna | C = EIRP − Lfs − Lother + Gr | dBW, receive gain dBi, other path losses dB |
| Rain | γR = kR Rrain^α, Ar = γR Leff | rate mm/h, P.838 coefficients kR and α, dB/km, effective km |
| Gases | Ag = ∫(γoxygen + γwater) ds | integrate dB/km along path in km |
| Sky emission | τ = 10^(−A/10), Tsky ≈ Tm(1−τ) | absorption A in dB, mean physical temperature Tm in K, isothermal slab |
| Cascade | F = F₁ + (F₂−1)/G₁ + (F₃−1)/(G₁G₂) + … | linear noise factors F and available power gains G |
| Receiver | Te = T₀(F−1), Tsys = Tant + Te | equivalent receiver, system and antenna temperatures K |
| Noise | N₀ = kTsys, N = N₀B | W/Hz, W, equivalent noise bandwidth B in Hz |
| Sensitivity | Cmin = 10 log(kTsys B) + required C/N | dBW with noise in W and requirement in dB |
| Figure of merit | G/T = Gr − 10 log(Tsys) | dB/K, receive gain in dBi |
| Density ratio | C/N₀ = EIRP − Lfs − Lother + G/T + 228.5992 | dB-Hz, EIRP in dBW, constant = −10 log k |
| Power and bit ratios | C/N = C/N₀ − 10 log B, Eb/N₀ = C/N₀ − 10 log Rb | dB, information bit rate Rb in bit/s |
| Margin | available ratio − required ratio | dB, use the same ratio on both sides |
| Range rate | ρ = rs − rg, ḋ = (vs − vg) · ρ / ‖ρ‖ | satellite and ground positions m and velocities m/s in one frame |
| Frequency offset | fD = −f ḋ/c | Hz, positive on approach |
| IQ | φ[n+1] = φ[n] + 2πfD[n]/fs, s[n] = A exp(jφ[n]) | sampling rate fs in Hz, phase radians, amplitude A |
| BPSK bit errors | Pb = ½ erfc(√γ) | γ = linear Eb/N₀, erfc is complementary error function |
| Symbol rate | Rb = Rs log₂ M | uncoded M-ary alphabet, Rs symbols/s |
| Shannon capacity | B log₂(1 + SNR) | bit/s, linear signal-to-noise ratio in AWGN |

[RF index](README.md)
