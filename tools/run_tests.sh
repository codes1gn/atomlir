#!/bin/bash
# Cross-language test runner for AtomIR

set -e

echo "Building all implementations..."

# Build C++
echo "Building C++ implementation..."
cd cpp
mkdir -p build
cd build
cmake ..
make -j$(nproc)
cd ../..

# Build Rust
echo "Building Rust implementation..."
cd rust
cargo build --release
cd ..

# Build Python
echo "Building Python implementation..."
cd python
pip install -e .
cd ..

echo "Running cross-language consistency tests..."

# Test basic functionality
for test_file in tests/core/*.atmlir tests/linalg/*.atmlir; do
    if [[ -f "$test_file" ]]; then
        echo "Testing $test_file..."
        
        # Run all three implementations
        cpp_output=$(./cpp/build/tools/atomlir-opt-cpp "$test_file" 2>&1 || echo "FAILED")
        rust_output=$(./rust/target/release/atomlir-opt-rs "$test_file" 2>&1 || echo "FAILED")
        python_output=$(python python/bin/atomlir-opt-py "$test_file" 2>&1 || echo "FAILED")
        
        # Compare outputs (basic check for now)
        if [[ "$cpp_output" == "$rust_output" && "$rust_output" == "$python_output" ]]; then
            echo "  ✓ Consistent output across all implementations"
        else
            echo "  ✗ Output mismatch detected"
            echo "  C++: $cpp_output"
            echo "  Rust: $rust_output"
            echo "  Python: $python_output"
        fi
    fi
done

echo "Test run complete!"