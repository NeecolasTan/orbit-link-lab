# Worked answers

## Week 1

Each source is 10⁻¹³ W. Together they give −96.9897 dBm, or −146.9897 dBm/Hz if flat across 100 kHz. Wavelengths are about 19.03, 13.63, 2.50 and 1.00 cm. Adding a coherent copy would require adding complex amplitudes first.

[Return to exercise](week-01.md)

## Week 2

Doubling D quadruples effective area and halves β. At a fixed small offset the estimated loss in dB quadruples. EIRP is 12 dBW. With ideal crossed linear polarizations the received power is zero, so a finite loss printed at 90° can be floating-point residue.

[Return to exercise](week-02.md)

## Week 3

At fixed gains doubling frequency adds 6.0206 dB of loss. For a fixed receiving aperture, its gain rises by the same amount, cancelling this term under ideal alignment. Frequency-dependent atmospheric losses can still change the result.

[Return to exercise](week-03.md)

## Week 4

Both arrangements give 18 dB net gain for the first two stages. Cable first gives 3 dB noise figure. LNA first gives 10 log₁₀(1.2589 + 0.5849/100) ≈ 1.02 dB. With fixed carrier and density, doubling B costs 3.01 dB of C/N, while doubling bit rate costs 3.01 dB of Eb/N₀.

[Return to exercise](week-04.md)

## Week 5

Rain typically attenuates 20 GHz more strongly. A single loss value has no occurrence probability. An annual exceedance statistic describes a site and geometry. Access time and changing elevation require separate treatment. The P.618 combination accounts for how effects coincide, so summing individual percentile losses can mislead.

With ITU-Rpy 0.5.1 the P.838-3 example gives 2.62163 dB/km. The [London P.618-13 benchmark](VERIFICATION.md) gives 0.495317069 dB. The first is attenuation per unit length at a chosen rain rate. The second is attenuation over a whole path at a specified annual exceedance percentage.

[Return to exercise](week-05.md)

## Week 6

Approach is positive, closest approach is zero and recession is negative. The slope magnitude peaks at zero because the derivative of range rate there is v²/h. The closest bin to 7338.41 Hz is 7343.75 Hz. Multiplying instantaneous frequency by elapsed time would add an unwanted term to the phase derivative.

With NumPy’s default_rng(42), drawing all 4096 real noise values before the imaginary ones, the measured FFT peak was 7343.75 Hz. Its 5.34 Hz difference from the predicted 7338.41 Hz is smaller than the 31.25 Hz spacing. Increasing the observation duration improves this spacing for a stationary tone.

[Return to exercise](week-06.md)

## Week 7

Expect about 7865 errors in 100,000 bits. Independent QPSK axes have the same decision geometry per bit. Rates are 50 and 100 kbit/s. Capacity is 100,000 log₂(11) ≈ 345.94 kbit/s. The theoretical threshold is about 9.59 dB for BER 10⁻⁵. Zero observed errors still allow a positive true BER.

[Return to exercise](week-07.md)

## Week 8

An extra 2 dB gives about +0.05 dB. Halving bit rate gives +3.0103 dB, leaving roughly +1.06 dB at half the throughput. The decision depends on required throughput. A configuration that fails its elevation mask still lacks access regardless of margin.

[Return to exercise](week-08.md)
