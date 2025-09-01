/**
 * AtomIR Optimizer Tool - C++ Implementation
 * 
 * This is the C++ version of the AtomIR optimizer tool. It provides a
 * command-line interface for parsing, transforming, and optimizing AtomIR
 * intermediate representation code.
 * 
 * The tool follows the standard compiler tool pattern:
 * 1. Parse input IR from a file
 * 2. Apply a series of transformation passes (if specified)
 * 3. Verify the resulting IR is valid
 * 4. Output the transformed IR
 * 
 * This implementation is designed to be:
 * - User-friendly with clear error messages
 * - Consistent with the Rust and Python versions
 * - Educational for learning compiler design
 * - Robust with proper error handling
 * 
 * Usage examples:
 *   # Parse and print IR (no transformations)
 *   atomlir-opt-cpp input.atmlir
 *   
 *   # Apply optimization passes
 *   atomlir-opt-cpp input.atmlir -pass-pipeline="dce,canonicalize"
 *   
 *   # Save output to file
 *   atomlir-opt-cpp input.atmlir -o output.atmlir
 */

#include "atomlir/IR/Module.h"
#include <iostream>
#include <fstream>
#include <string>
#include <vector>

/**
 * Display usage information and available command-line options.
 * 
 * @param program_name The name of the program (argv[0])
 */
void display_usage_information(const char* program_name) {
    std::cout << "AtomIR Optimizer Tool - C++ Implementation\n\n";
    std::cout << "Usage: " << program_name << " [options] <input-file>\n\n";
    std::cout << "Arguments:\n";
    std::cout << "  input-file                 Path to the input .atmlir file to process\n\n";
    std::cout << "Options:\n";
    std::cout << "  -pass-pipeline=<passes>    Comma-separated list of transformation passes\n";
    std::cout << "                             Example: -pass-pipeline=\"dce,canonicalize\"\n";
    std::cout << "  -o <output-file>           Output file path (default: stdout)\n";
    std::cout << "  -h, --help                 Show this help message and exit\n\n";
    std::cout << "Examples:\n";
    std::cout << "  " << program_name << " input.atmlir\n";
    std::cout << "  " << program_name << " input.atmlir -o output.atmlir\n";
    std::cout << "  " << program_name << " input.atmlir -pass-pipeline=\"dce,canonicalize\"\n";
}

/**
 * Read the entire contents of a file into a string.
 * 
 * @param file_path Path to the file to read
 * @return String containing the file contents
 * @throws std::runtime_error if the file cannot be read
 */
std::string read_input_file_contents(const std::string& file_path) {
    std::ifstream input_file(file_path);
    if (!input_file.is_open()) {
        throw std::runtime_error("Cannot open input file: " + file_path);
    }
    
    // Read the entire file into a string efficiently
    std::string file_contents(
        (std::istreambuf_iterator<char>(input_file)),
        std::istreambuf_iterator<char>()
    );
    
    return file_contents;
}

/**
 * Parse IR source code into a Module object.
 * 
 * @param ir_source_code String containing the IR source code
 * @param file_path Original file path (for error reporting)
 * @return Unique pointer to the parsed Module
 * @throws std::runtime_error if parsing fails
 */
std::unique_ptr<atomlir::Module> parse_ir_module(
    const std::string& ir_source_code, 
    const std::string& file_path
) {
    auto parsed_module = atomlir::Module::parseFromText(ir_source_code);
    if (!parsed_module) {
        throw std::runtime_error("Failed to parse IR from file: " + file_path);
    }
    return parsed_module;
}

/**
 * Apply transformation passes to the module.
 * 
 * @param module The module to transform
 * @param pass_pipeline_specification Comma-separated list of pass names
 */
void apply_transformation_passes(
    atomlir::Module& module, 
    const std::string& pass_pipeline_specification
) {
    // Suppress unused parameter warning for module (will be used when passes are implemented)
    (void)module;
    
    if (!pass_pipeline_specification.empty()) {
        // TODO: Implement pass pipeline execution in a future task
        std::cerr << "Warning: Pass pipeline execution not yet implemented.\n";
        std::cerr << "  Requested passes: " << pass_pipeline_specification << "\n";
        std::cerr << "  The module will be processed without transformations.\n";
    }
}

/**
 * Verify that the module is structurally sound and semantically valid.
 * 
 * @param module The module to verify
 * @throws std::runtime_error if verification fails
 */
void verify_module_integrity(const atomlir::Module& module) {
    if (!module.verifyStructuralIntegrity()) {
        throw std::runtime_error(
            "Module verification failed - the IR contains structural or semantic errors"
        );
    }
}

/**
 * Write the module's textual representation to the specified output.
 * 
 * @param module The module to output
 * @param output_file_path Path to output file, or empty string for stdout
 * @throws std::runtime_error if writing fails
 */
void write_output_ir(const atomlir::Module& module, const std::string& output_file_path) {
    std::string textual_ir_output = module.toTextualFormat();
    
    if (output_file_path.empty()) {
        // Write to stdout
        std::cout << textual_ir_output;
    } else {
        // Write to specified file
        std::ofstream output_file(output_file_path);
        if (!output_file.is_open()) {
            throw std::runtime_error("Cannot open output file: " + output_file_path);
        }
        output_file << textual_ir_output;
    }
}

/**
 * Main entry point for the AtomIR optimizer tool.
 * 
 * Orchestrates the entire optimization pipeline:
 * 1. Parse command-line arguments
 * 2. Read and parse input IR
 * 3. Apply transformation passes
 * 4. Verify the result
 * 5. Write output
 * 
 * @param argc Number of command-line arguments
 * @param argv Array of command-line argument strings
 * @return Exit code (0 for success, non-zero for error)
 */
int main(int argc, char* argv[]) {
    // Check if we have at least one argument
    if (argc < 2) {
        std::cerr << "Error: No input file specified.\n\n";
        display_usage_information(argv[0]);
        return 1;
    }

    // Variables to store parsed command-line options
    std::string input_file_path;
    std::string output_file_path;
    std::string transformation_pass_pipeline;

    // Parse command-line arguments
    for (int argument_index = 1; argument_index < argc; ++argument_index) {
        std::string current_argument = argv[argument_index];
        
        if (current_argument == "-h" || current_argument == "--help") {
            display_usage_information(argv[0]);
            return 0;
        } else if (current_argument.find("-pass-pipeline=") == 0) {
            // Extract the pass pipeline specification after the '=' sign
            transformation_pass_pipeline = current_argument.substr(15);
        } else if (current_argument == "-o" && argument_index + 1 < argc) {
            // Next argument is the output file path
            output_file_path = argv[++argument_index];
        } else if (current_argument.find("-") != 0) {
            // This is not an option (doesn't start with '-'), so it's the input file
            input_file_path = current_argument;
        } else {
            std::cerr << "Error: Unknown option '" << current_argument << "'.\n\n";
            display_usage_information(argv[0]);
            return 1;
        }
    }

    // Ensure we have an input file
    if (input_file_path.empty()) {
        std::cerr << "Error: No input file specified.\n\n";
        display_usage_information(argv[0]);
        return 1;
    }

    try {
        // Read the input IR file
        std::string ir_source_code = read_input_file_contents(input_file_path);
        
        // Parse the IR into a Module object
        auto ir_module = parse_ir_module(ir_source_code, input_file_path);
        
        // Apply any requested transformation passes
        apply_transformation_passes(*ir_module, transformation_pass_pipeline);
        
        // Verify the module is still valid after transformations
        verify_module_integrity(*ir_module);
        
        // Write the result to the specified output
        write_output_ir(*ir_module, output_file_path);
        
        return 0;  // Success
        
    } catch (const std::exception& error) {
        std::cerr << "Error: " << error.what() << std::endl;
        return 1;  // Failure
    }
}