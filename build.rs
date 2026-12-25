//! Turns data/*.txt into `$OUT_DIR/problems.rs`.

use std::fmt::Write as _;
use std::{env, fs, path::Path};

const TOPICS: [&str; 4] = ["meccanica", "onde", "elettricita", "moderna"];
const LEVELS: [&str; 3] = ["facile", "medio", "difficile"];

fn main() {
    println!("cargo:rerun-if-changed=data");
    let mut out = String::from("static LISTS: [&[(&str, &str)]; 12] = [\n");
    for topic in TOPICS {
        let text = fs::read_to_string(format!("data/{topic}.txt")).unwrap();
        let groups: Vec<&str> = text.trim_start_matches('@').split("\n@").collect();
        assert_eq!(groups.len(), LEVELS.len(), "{topic}");
        for (group, level) in groups.iter().zip(LEVELS) {
            let mut problems = group.split("\n#");
            assert_eq!(problems.next(), Some(format!("{topic} {level}").as_str()), "lists out of order");
            out.push_str("&[\n");
            for p in problems {
                let (id, body) = p.split_once('\n').expect("a problem without text");
                // the `c` lines are for tools/recheck.py
                let body: Vec<&str> = body.lines().filter(|l| !l.starts_with('c')).collect();
                writeln!(out, "({id:?}, {:?}),", body.join("\n")).unwrap();
            }
            out.push_str("],\n");
        }
    }
    out.push_str("];\n");
    fs::write(Path::new(&env::var("OUT_DIR").unwrap()).join("problems.rs"), out).unwrap();
}
