# Repository Structure

## Directory Layout
```
atomlir/
├── README.md                    # Project overview and quick start
├── docs/                        # Documentation and specifications
│   ├── design/                  # Architecture and design decisions
│   └── examples/                # Usage examples and tutorials
├── tests/                       # Unified cross-language test suite
│   ├── core/                    # Core IR functionality tests
│   │   ├── parser.atmlir
│   │   └── passes.atmlir
│   ├── linalg/                  # Linalg dialect tests
│   │   ├── matmul.atmlir
│   │   ├── canonicalize.atmlir
│   │   └── constant_fold.atmlir
│   └── filecheck/               # FileCheck engine tests
├── tools/                       # Shared tooling
│   └── atomlir-filecheck/       # Cross-language test validation
├── cpp/                         # C++ implementation
│   ├── include/atomlir/         # Public headers
│   ├── lib/                     # Core implementation
│   │   ├── IR/                  # IR core (Module, Operation, etc.)
│   │   ├── Parser/              # Text format parser
│   │   ├── Printer/             # Text format printer
│   │   ├── Pass/                # Pass infrastructure
│   │   └── Dialects/            # Built-in dialects
│   │       ├── Func/            # Function dialect
│   │       ├── Arith/           # Arithmetic dialect
│   │       └── Linalg/          # Linear algebra dialect
│   ├── tools/                   # C++ specific tools
│   │   └── atomlir-opt-cpp/     # C++ optimizer binary
│   └── CMakeLists.txt           # C++ build configuration
├── rust/                        # Rust implementation
│   ├── src/                     # Source code
│   │   ├── ir/                  # IR core modules
│   │   ├── parser/              # Text format parser
│   │   ├── printer/             # Text format printer
│   │   ├── pass/                # Pass infrastructure
│   │   └── dialects/            # Built-in dialects
│   │       ├── func/            # Function dialect
│   │       ├── arith/           # Arithmetic dialect
│   │       └── linalg/          # Linear algebra dialect
│   ├── bin/                     # Rust binaries
│   │   └── atomlir-opt-rs.rs    # Rust optimizer binary
│   └── Cargo.toml               # Rust build configuration
└── python/                      # Python implementation
    ├── atomlir/                 # Python package
    │   ├── ir/                  # IR core modules
    │   ├── parser/              # Text format parser
    │   ├── printer/             # Text format printer
    │   ├── pass_/               # Pass infrastructure (pass is keyword)
    │   └── dialects/            # Built-in dialects
    │       ├── func/            # Function dialect
    │       ├── arith/           # Arithmetic dialect
    │       └── linalg/          # Linear algebra dialect
    ├── bin/                     # Python scripts
    │   └── atomlir-opt-py       # Python optimizer binary
    └── setup.py                 # Python build configuration
```

## Key Design Decisions
- **Language Independence**: Each implementation is completely self-contained
- **Consistent Structure**: Similar directory layouts across languages where idiomatic
- **Unified Testing**: All languages use the same `.atmlir` test files
- **Minimal Tooling**: Only essential tools (optimizer + filecheck) to keep complexity low
- **Standard Build Systems**: CMake for C++, Cargo for Rust, setuptools for Python
