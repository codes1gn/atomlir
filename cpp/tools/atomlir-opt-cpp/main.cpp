#include "atomlir/IR/Module.h"
#include <iostream>
#include <fstream>
#include <string>

void printUsage(const char* progName) {
    std::cout << "Usage: " << progName << " [options] <input-file>\n";
    std::cout << "Options:\n";
    std::cout << "  -pass-pipeline=<pipeline>  Run transformation passes\n";
    std::cout << "  -o <output-file>           Output file (default: stdout)\n";
    std::cout << "  -h, --help                 Show this help message\n";
}

int main(int argc, char* argv[]) {
    if (argc < 2) {
        printUsage(argv[0]);
        return 1;
    }

    std::string inputFile;
    std::string outputFile;
    std::string passPipeline;

    // Parse command line arguments
    for (int i = 1; i < argc; ++i) {
        std::string arg = argv[i];
        
        if (arg == "-h" || arg == "--help") {
            printUsage(argv[0]);
            return 0;
        } else if (arg.find("-pass-pipeline=") == 0) {
            passPipeline = arg.substr(15);
        } else if (arg == "-o" && i + 1 < argc) {
            outputFile = argv[++i];
        } else if (arg.find("-") != 0) {
            inputFile = arg;
        } else {
            std::cerr << "Unknown option: " << arg << std::endl;
            return 1;
        }
    }

    if (inputFile.empty()) {
        std::cerr << "Error: No input file specified" << std::endl;
        return 1;
    }

    // Read input file
    std::ifstream file(inputFile);
    if (!file) {
        std::cerr << "Error: Cannot open input file: " << inputFile << std::endl;
        return 1;
    }

    std::string content((std::istreambuf_iterator<char>(file)),
                        std::istreambuf_iterator<char>());

    // Parse IR
    auto module = atomlir::Module::parse(content);
    if (!module) {
        std::cerr << "Error: Failed to parse input file" << std::endl;
        return 1;
    }

    // TODO: Apply pass pipeline if specified
    if (!passPipeline.empty()) {
        std::cerr << "Pass pipeline not yet implemented: " << passPipeline << std::endl;
    }

    // Verify module
    if (!module->verify()) {
        std::cerr << "Error: Module verification failed" << std::endl;
        return 1;
    }

    // Output result
    std::string result = module->print();
    if (outputFile.empty()) {
        std::cout << result;
    } else {
        std::ofstream outFile(outputFile);
        if (!outFile) {
            std::cerr << "Error: Cannot open output file: " << outputFile << std::endl;
            return 1;
        }
        outFile << result;
    }

    return 0;
}