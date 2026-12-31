# Follow a bit from transmitter to receiver

## Power at the receive antenna

Imagine a sphere centered on the transmitter. Doubling the radius covers four times the surface, so each square meter intercepts a quarter of the power. Gain concentrates radiation in particular directions. EIRP describes the isotropic power that would produce the same density in the chosen direction. A receiver collects a fraction determined by its effective area.

Keep a ledger with a reference plane for every row. At the transmit antenna input subtract its cable loss. Add directional gain to reach EIRP. Apply spreading and atmospheric loss to reach an ideal isotropic receiver. Add receive antenna gain to reach the antenna terminals. A receive cable can be the first stage in your receiver noise model. Count it once.

## What limits detection?

Random thermal motion adds noise. A wider filter admits more of it. Divide carrier watts by noise watts per hertz to obtain C/N₀ in Hz. Divide this by noise bandwidth to compare powers, or divide by bit rate to compare energy per bit to noise density. When bandwidth and bit rate are numerically equal, those two ratios coincide. Change just one to see them diverge.

At the antenna terminals use Tsys = Tant + Te for a cascade referred to those terminals. For a 290 K source and noise factor F this becomes 290F. This identity explains OrbitLab's shortcut of adding noise figure to the 290 K noise floor.

## Read a simulator report from top to bottom

Use the [STK link report](https://help.agi.com/stk/content/comm/CommRadar10-01.htm) and [MATLAB analyzer](https://www.mathworks.com/help/satcom/gs/get-started-with-satellite-link-budget-app.html) alongside this example. Set polarization and pointing losses to zero. Assume full receiver bandwidth overlap. Refer all receiver noise to the antenna terminals.

| Report quantity | Baseline calculation | What a mismatch suggests |
|---|---|---|
| Transmit EIRP | 10 + 3 − 1 = 12 dBW | Transmit feeder loss or gain counted twice |
| Power flux density | 12 − 10 log₁₀(4π × 400000²) − 2 = −113.03 dBW/m² | Check whether additional attenuation is included |
| Received isotropic power | 12 − 151.3374 − 2 = −141.3374 dBW | Check distance, carrier and path losses |
| Received carrier | −141.3374 + 18 = −123.3374 dBW | Check receive gain and dBW versus dBm |
| System temperature | 290 × 10^(3/10) ≈ 578.63 K | Check noise figure and antenna temperature |
| G/T | 18 − 10 log₁₀(578.63) ≈ −9.62 dB/K | Check receiver reference plane |
| C/N₀ | −141.3374 − 9.624 + 228.599 ≈ 77.64 dB-Hz | Check noise density and bandwidth overlap |
| C/N | 77.64 − 50 = 27.64 dB | Check equivalent noise bandwidth |
| Eb/N₀ at 50 kbit/s | 77.64 − 46.99 = 30.65 dB | Check information bit rate and coding convention |

The last row intentionally halves the baseline rate. At fixed carrier power, each bit now lasts twice as long and collects twice the energy. The noise admitted by the unchanged 100 kHz filter stays the same.

## Three different ways to lose a contact

1. **Geometry** — Below the elevation mask the station excludes the satellite. OrbitLab still computes an unobstructed budget.
2. **Power** — Above the mask a fade can reduce the available Eb/N₀ below the modem requirement.
3. **Tracking** — A signal can have enough power while Doppler places it outside a receiver's acquisition window. The week 6 FFT lets you measure the offset. Predicting lock would require a tracking model.

Use the [equation sheet](EQUATIONS.md) to trace units and the [model register](MODELS.md) to identify assumptions.

[RF index](README.md)
