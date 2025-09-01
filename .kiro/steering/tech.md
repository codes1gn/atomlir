# Technical Specification

## Architecture Overview
AtomIR follows a modular design with clear separation between core IR infrastructure and dialect-specific functionality.

### Core IR Components
- **Module**: Top-level container for functions and global data
- **Operation**: Base abstraction for all IR instructions and constructs  
- **Block**: Sequence of operations with control flow semantics
- **Value**: SSA values produced by operations
- **Type System**: Minimal type hierarchy (builtin types + dialect extensions)
- **Attributes**: Compile-time constant data attached to operations

### Infrastructure Components
- **Parser**: Converts textual `.atmlir` format to in-memory IR
- **Printer**: Converts in-memory IR to textual `.atmlir` format  
- **Pass Manager**: Orchestrates transformation passes with dependency tracking
- **Dialect Registry**: Plugin system for extending IR with domain-specific operations

## Textual Format Specification
AtomIR uses an MLIR-inspired textual syntax optimized for simplicity:

```atmlir
// Function definition
func.func @example(%arg0: tensor<4x4xf32>) -> tensor<4x4xf32> {
  %0 = linalg.fill ins(%cst : f32) outs(%arg0 : tensor<4x4xf32>) -> tensor<4x4xf32>
  func.return %0 : tensor<4x4xf32>
}
```

### Syntax Rules
- Operations: `%result = dialect.op_name operands attributes : types`
- SSA values: `%0`, `%1`, `%arg0` (numbered or named)
- Types: `f32`, `i32`, `tensor<4x4xf32>`, etc.
- Attributes: `{key = value}` syntax for compile-time constants
- Comments: `//` line comments only

## Dialect System

### Built-in Dialects
1. **Func Dialect**: Function definitions, calls, returns
   - `func.func`, `func.call`, `func.return`
   
2. **Arith Dialect**: Basic arithmetic operations  
   - `arith.addi`, `arith.muli`, `arith.constant`
   
3. **Linalg Dialect**: Linear algebra operations (full implementation)
   - `linalg.matmul`, `linalg.add`, `linalg.fill`
   - Tensor types: `tensor<NxMxT>` where N,M are dimensions, T is element type

### Linalg Dialect Specification
The Linalg dialect demonstrates a complete domain-specific extension:

**Operations:**
- `linalg.matmul`: Matrix multiplication `(MxK, KxN) -> MxN`
- `linalg.add`: Element-wise tensor addition `(NxM, NxM) -> NxM`  
- `linalg.fill`: Fill tensor with scalar value `(scalar, NxM) -> NxM`

**Types:**
- `tensor<NxMxT>`: Multi-dimensional dense tensor
- Supported element types: `f32`, `f64`, `i32`, `i64`

**Passes:**
- Canonicalization: Simplify operation patterns
- Constant folding: Evaluate compile-time constants
- Dead code elimination: Remove unused operations

## Pass Infrastructure

### Pass Types
- **Function Pass**: Operates on individual functions
- **Module Pass**: Operates on entire modules
- **Dialect Pass**: Dialect-specific transformations

### Pass Pipeline Syntax
```bash
atomlir-opt input.atmlir -pass-pipeline="func(linalg-canonicalize),dce"
```

## Testing Infrastructure

### FileCheck Engine
Built-in testing framework supporting LLVM-style FileCheck directives:

- `// CHECK: pattern` - Must match next occurrence
- `// CHECK-NEXT: pattern` - Must match immediately following line  
- `// CHECK-NOT: pattern` - Must not appear before next CHECK
- `// CHECK-LABEL: pattern` - Resets search scope

### Cross-Language Validation
```bash
# Test consistency across implementations
atomlir-opt-cpp test.atmlir -pass-pipeline="linalg-canonicalize" | atomlir-filecheck test.atmlir
atomlir-opt-rs  test.atmlir -pass-pipeline="linalg-canonicalize" | atomlir-filecheck test.atmlir  
atomlir-opt-py  test.atmlir -pass-pipeline="linalg-canonicalize" | atomlir-filecheck test.atmlir
```

## Implementation Constraints

### Minimalist Principles
- No external dependencies beyond standard language libraries
- Single-file implementations where possible
- Prefer composition over inheritance
- Explicit over implicit behavior

### Humanized Code Requirements
- **Readable and Self-Documenting**: Code should be immediately understandable by humans
- **Descriptive Naming**: Use clear, descriptive names for variables, functions, and classes
- **Comprehensive Comments**: Include meaningful comments explaining the "why" behind complex logic
- **Logical Structure**: Organize code in a way that follows natural human thought patterns
- **Error Messages**: Provide clear, actionable error messages that help users understand what went wrong
- **Documentation**: Include inline documentation and examples for all public APIs
- **Consistent Style**: Maintain consistent formatting and naming conventions across all languages
- **Educational Value**: Code should serve as a learning resource for compiler design patterns

### Language-Specific Considerations
- **C++**: Modern C++17, RAII, smart pointers
- **Rust**: Ownership model, zero-cost abstractions, error handling
- **Python**: Duck typing, generator expressions, context managers

### Performance Expectations
- Parsing: ~1MB/s for typical IR files
- Pass execution: Linear in IR size for most transformations
- Memory usage: <2x IR size in memory representation
