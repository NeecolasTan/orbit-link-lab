use std::f64::consts::TAU;
const R: f64 = 6371.;
const C: f64 = 299792.458;
pub const DEFAULT: [f64; 11] = [
    550., 53., 12., 37.77, -122.42, 2200., 12., 18., 100., 2., 5.,
];
pub const HEADER:&str="time_s,satellite,x_km,y_km,z_km,range_km,elevation_deg,doppler_hz,power_dbm,snr_db,margin_db,visible,loss_db,noise_dbm,inertial_vx_kms,inertial_vy_kms,inertial_vz_kms";

pub fn sample(t: f64, id: usize, p: [f64; 11]) -> [f64; 15] {
    let [h, i, n, lat, lon, mhz, eirp, gain, khz, loss, mask] = p;
    let (si, ci) = i.to_radians().sin_cos();
    let (sl, cl) = lat.to_radians().sin_cos();
    let (so, co) = lon.to_radians().sin_cos();
    let a = R + h;
    let rate = (398600.4418 / a.powi(3)).sqrt();
    let spin = TAU / 86164.09;
    let planes = 3.min(n as usize);
    let plane = id % planes;
    let slots = 1 + (n as usize - 1 - plane) / planes;
    let (su, cu) =
        (rate * t + 0.78 + TAU * ((id / planes) as f64 / slots as f64 + plane as f64 / n))
            .sin_cos();
    let (sw, cw) = (-2.79 + TAU * plane as f64 / planes as f64 - spin * t).sin_cos();
    let x = a * (cw * cu - sw * su * ci);
    let y = a * (sw * cu + cw * su * ci);
    let z = a * su * si;
    let dx = x - R * cl * co;
    let dy = y - R * cl * so;
    let dz = z - R * sl;
    let d = dx.hypot(dy).hypot(dz);
    let el = ((dx * cl * co + dy * cl * so + dz * sl) / d)
        .clamp(-1., 1.)
        .asin()
        .to_degrees();
    let vx = a * rate * (-cw * su - sw * cu * ci) + spin * y;
    let vy = a * rate * (-sw * su + cw * cu * ci) - spin * x;
    let vz = a * rate * cu * si;
    let shift = -mhz * 1e6 * (dx * vx + dy * vy + dz * vz) / d / C;
    let fspl = 20. * (2. * TAU * d * mhz * 1e6 / C).log10();
    let power = eirp + 30. + gain - fspl - loss;
    let noise = 10. * (1.380649e-23_f64 * 290. * khz * 1e3 * 1e3).log10() + 3.;
    let snr = power - noise;
    [
        x,
        y,
        z,
        d,
        el,
        shift,
        power,
        snr,
        snr - 10.,
        if el >= mask { 1. } else { 0. },
        fspl,
        noise,
        vx - spin * y,
        vy + spin * x,
        vz,
    ]
}
#[no_mangle]
pub extern "C" fn period(h: f64) -> f64 {
    TAU * ((R + h).powi(3) / 398600.4418).sqrt()
}
#[cfg(target_arch = "wasm32")]
#[no_mangle]
pub extern "C" fn run(
    t: f64,
    id: usize,
    h: f64,
    i: f64,
    n: f64,
    lat: f64,
    lon: f64,
    f: f64,
    e: f64,
    g: f64,
    b: f64,
    l: f64,
    m: f64,
) -> *const f64 {
    static mut OUT: [f64; 15] = [0.; 15];
    unsafe {
        OUT = sample(t, id, [h, i, n, lat, lon, f, e, g, b, l, m]);
        std::ptr::addr_of!(OUT).cast()
    }
}
#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn orbit() {
        assert!((period(550.) - 5730.).abs() < 2.);
        for t in 0..100 {
            let s = sample(t as f64 * 100., 2, DEFAULT);
            assert!((s[0].hypot(s[1]).hypot(s[2]) - 6921.).abs() < 1e-8);
        }
    }
    #[test]
    fn zenith() {
        let mut p = DEFAULT;
        p[1] = 0.;
        p[3] = 0.;
        p[4] = (-2.79_f64 + 0.78).to_degrees();
        let s = sample(0., 0, p);
        assert!((s[4] - 90.).abs() < 1e-5 && s[5].abs() < 1e-8 && s[9] == 1.);
        assert!((s[10] - 154.1).abs() < 0.1);
        p[4] += 180.;
        assert_eq!(sample(0., 0, p)[9], 0.);
    }
    #[test]
    fn doppler() {
        let dr = (sample(100.01, 0, DEFAULT)[3] - sample(99.99, 0, DEFAULT)[3]) / 0.02;
        assert!((sample(100., 0, DEFAULT)[5] + dr * 2.2e9 / C).abs() < 0.001);
    }
}
#[no_mangle]
pub extern "C" fn spectrum(
    offset: f64,
    shift: f64,
    band: f64,
    power: f64,
    noise: f64,
    visible: f64,
) -> f64 {
    let width = band * 1000.;
    let signal = visible
        * 10f64.powf(power / 10.)
        * (-0.5 * ((offset - shift) / (width * 0.2)).powi(2)).exp()
        / (0.2 * width * TAU.sqrt());
    10. * (signal + 10f64.powf(noise / 10.) / width).log10()
}
