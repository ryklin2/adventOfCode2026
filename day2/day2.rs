std::collections::HashMap;
use std::fs;

fn main() {
    let commands = HashMap::from([
        ('r', 0),
        ('o', 1),
        ('y', 2),
        ('g', 3),
        ('b', 4),
        ('v', 5)
    ]);


    let c = fs::read_to_string(r"G:\gitHubG\takehome_v3\adventOfCode2026\day2\inputday2.txt")
        .expect("failed to find string");
    let mut current = 0;
    let mut total = 0;

    for ch in c.trim().chars() {

    }

    println!("{total}");
}