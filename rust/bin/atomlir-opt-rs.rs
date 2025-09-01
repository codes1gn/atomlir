//! AtomIR optimizer tool - Rust implementation

use std::env;
use std::fs;

use std::process;

use atomlir::Module;

fn print_usage(prog_name: &str) {
    println!("Usage: {} [options] <input-file>", prog_name);
    println!("Options:");
    println!("  -pass-pipeline=<pipeline>  Run transformation passes");
    println!("  -o <output-file>           Output file (default: stdout)");
    println!("  -h, --help                 Show this help message");
}

fn main() {
    let args: Vec<String> = env::args().collect();
    
    if args.len() < 2 {
        print_usage(&args[0]);
        process::exit(1);
    }

    let mut input_file = String::new();
    let mut output_file = String::new();
    let mut pass_pipeline = String::new();
    let mut i = 1;

    // Parse command line arguments
    while i < args.len() {
        let arg = &args[i];
        
        if arg == "-h" || arg == "--help" {
            print_usage(&args[0]);
            process::exit(0);
        } else if arg.starts_with("-pass-pipeline=") {
            pass_pipeline = arg[15..].to_string();
        } else if arg == "-o" && i + 1 < args.len() {
            i += 1;
            output_file = args[i].clone();
        } else if !arg.starts_with('-') {
            input_file = arg.clone();
        } else {
            eprintln!("Unknown option: {}", arg);
            process::exit(1);
        }
        i += 1;
    }

    if input_file.is_empty() {
        eprintln!("Error: No input file specified");
        process::exit(1);
    }

    // Read input file
    let content = match fs::read_to_string(&input_file) {
        Ok(content) => content,
        Err(err) => {
            eprintln!("Error: Cannot open input file '{}': {}", input_file, err);
            process::exit(1);
        }
    };

    // Parse IR
    let module = match Module::parse_from_text(&content) {
        Ok(module) => module,
        Err(err) => {
            eprintln!("Error: Failed to parse input file: {}", err);
            process::exit(1);
        }
    };

    // TODO: Apply pass pipeline if specified
    if !pass_pipeline.is_empty() {
        eprintln!("Pass pipeline not yet implemented: {}", pass_pipeline);
    }

    // Verify module
    if let Err(err) = module.verify_structural_integrity() {
        eprintln!("Error: Module verification failed: {}", err);
        process::exit(1);
    }

    // Output result
    let result = module.to_textual_format();
    if output_file.is_empty() {
        print!("{}", result);
    } else {
        if let Err(err) = fs::write(&output_file, result) {
            eprintln!("Error: Cannot write to output file '{}': {}", output_file, err);
            process::exit(1);
        }
    }
}