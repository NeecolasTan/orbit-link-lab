fn main() {
    let mut p = orbit::DEFAULT;
    let args: Vec<_> = std::env::args()
        .skip(1)
        .map(|v| v.parse::<f64>().expect("numeric arguments"))
        .collect();
    if !args.is_empty() {
        p.copy_from_slice(&args);
    }
    assert!(
        (1. ..=48.).contains(&p[2]) && p[2].fract() == 0. && p[0] > 0. && p[5] > 0. && p[8] > 0.
    );
    println!("{}", orbit::HEADER);
    for t in (0..=7200).step_by(10) {
        for id in 0..p[2] as usize {
            print!("{t},{}", id + 1);
            for v in orbit::sample(t as f64, id, p) {
                print!(",{v}");
            }
            println!();
        }
    }
}
