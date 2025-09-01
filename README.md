# AtomIR - Multi-Language IR Framework

A minimalist intermediate representation framework implemented across C++, Rust, and Python for educational compiler development.

## Overview

AtomIR provides a complete IR infrastructure with parsing, printing, transformation passes, and built-in dialects. The framework demonstrates compiler design patterns across different programming languages while maintaining identical semantics and behavior.

## Features

- **Core IR Infrastructure**: Module, Operation, Block, Value abstractions with SSA semantics
- **Built-in Dialects**: Function, Arithmetic, and Linear Algebra dialects
- **Pass System**: Transformation passes with dependency management
- **Cross-Language Consistency**: Identical behavior across C++, Rust, and Python implementations
- **Zero Dependencies**: Self-contained implementations using only standard libraries
- **FileCheck Testing**: Built-in test validation engine

## Quick Start

### Building

**C++ Implementation:**
```bash
cd cpp
mkdir build && cd build
cmake ..
make
```

**Rust Implementation:**
```bash
cd rust
cargo build --release
```

**Python Implementation:**
```bash
cd python
pip install -e .
```

### Usage

All implementations provide identical command-line interfaces:

```bash
# C++ version
./cpp/build/tools/atomlir-opt-cpp input.atmlir -pass-pipeline="linalg-canonicalize"

# Rust version  
./rust/target/release/atomlir-opt-rs input.atmlir -pass-pipeline="linalg-canonicalize"

# Python version
python python/bin/atomlir-opt-py input.atmlir -pass-pipeline="linalg-canonicalize"
```

## Example IR

```atmlir
func.func @matmul_example(%lhs: tensor<4x8xf32>, %rhs: tensor<8x4xf32>) -> tensor<4x4xf32> {
  %empty = tensor.empty() : tensor<4x4xf32>
  %result = linalg.matmul ins(%lhs, %rhs : tensor<4x8xf32>, tensor<8x4xf32>) 
                          outs(%empty : tensor<4x4xf32>) -> tensor<4x4xf32>
  func.return %result : tensor<4x4xf32>
}
```

## Testing

Run the unified test suite across all implementations:

```bash
# Run tests for all languages
./tools/run_tests.sh
```

## License

MIT License - see LICENSE file for details.