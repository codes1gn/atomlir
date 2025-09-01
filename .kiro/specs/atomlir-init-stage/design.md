# Design Document

## Overview

The AtomIR initialization stage implements a minimalist intermediate representation framework across three programming languages (C++, Rust, Python) with identical semantics and behavior. The design emphasizes educational value, portability, and cross-language consistency while maintaining the simplicity needed for compiler education.

## Architecture

### Core IR Architecture

The IR follows a hierarchical structure with clear separation of concerns:

```
Module
├── Functions (func.func operations)
│   ├── Blocks (basic blocks with control flow)
│   │   ├── Operations (dialect-specific instructions)
│   │   │   ├── Operands (SSA values)
│   │   │   ├── Results (SSA values)
│   │   │   └── Attributes (compile-time data)
│   │   └── Terminator (block-ending operation)
│   └── Type Signature (parameters and returns)
└── Global Data (constants, metadata)
```

**Design Rationale:** This structure mirrors MLIR's design but simplified to essential components. The hierarchical approach enables modular parsing, validation, and transformation while keeping the implementation tractable for educational purposes.

### Multi-Language Implementation Strategy

Each language implementation follows identical architectural patterns while leveraging language-specific idioms:

**C++ Implementation:**
- RAII for memory management
- Virtual dispatch for operation polymorphism  
- Template-based type safety
- Standard library containers

**Rust Implementation:**
- Ownership model for memory safety
- Trait objects for operation polymorphism
- Enum-based type safety
- Standard library collections

**Python Implementation:**
- Garbage collection for memory management
- Duck typing for operation polymorphism
- Runtime type checking
- Standard library data structures

**Design Rationale:** Language-specific implementations allow comparison of different approaches to the same problems while maintaining semantic equivalence through comprehensive testing.

## Components and Interfaces

### IR Core Components

#### Module Interface
```
class/struct Module:
  - functions: List<Function>
  - globals: List<GlobalValue>
  + parse(text: String) -> Result<Module>
  + print() -> String
  + verify() -> Result<void>
```

#### Operation Interface  
```
class/struct Operation:
  - opcode: String (e.g., "linalg.matmul")
  - operands: List<Value>
  - results: List<Value>  
  - attributes: Map<String, Attribute>
  + create(opcode, operands, types) -> Operation
  + verify() -> Result<void>
```

#### Value Interface (SSA)
```
class/struct Value:
  - type: Type
  - defining_op: Operation (nullable for block arguments)
  - uses: List<Use>
  + get_type() -> Type
  + replace_all_uses_with(other: Value)
```

### Dialect System Architecture

#### Dialect Registry
```
class/struct DialectRegistry:
  - dialects: Map<String, Dialect>
  + register_dialect(name: String, dialect: Dialect)
  + get_dialect(name: String) -> Dialect
  + parse_operation(opcode: String, ...) -> Operation
```

#### Dialect Interface
```
trait/interface Dialect:
  + get_namespace() -> String
  + parse_operation(parser: Parser, opcode: String) -> Operation
  + print_operation(printer: Printer, op: Operation)
  + verify_operation(op: Operation) -> Result<void>
```

**Design Rationale:** The dialect system uses a plugin architecture that allows extending the IR without modifying core components. This demonstrates how real compilers achieve modularity.

### Parser/Printer Architecture

#### Recursive Descent Parser
```
class/struct Parser:
  - lexer: Lexer
  - dialect_registry: DialectRegistry
  + parse_module() -> Module
  + parse_operation() -> Operation
  + parse_type() -> Type
  + expect_token(token: TokenType) -> Result<Token>
```

#### Pretty Printer
```
class/struct Printer:
  - output: OutputStream
  - dialect_registry: DialectRegistry  
  + print_module(module: Module)
  + print_operation(op: Operation)
  + print_type(type: Type)
```

**Design Rationale:** Recursive descent parsing is simple to implement and understand. The printer mirrors the parser structure for consistency and maintainability.

### Pass Infrastructure Architecture

#### Pass Manager
```
class/struct PassManager:
  - passes: List<Pass>
  + add_pass(pass: Pass)
  + run(module: Module) -> Result<void>
  + run_pipeline(pipeline: String, module: Module) -> Result<void>
```

#### Pass Interface
```
trait/interface Pass:
  + get_name() -> String
  + run_on_module(module: Module) -> Result<bool> // returns true if modified
  + run_on_function(func: Function) -> Result<bool>
```

**Design Rationale:** The pass system separates transformation logic from IR structure, enabling reusable optimizations and clear separation of concerns.

## Data Models

### Type System

#### Built-in Types
- `i32`, `i64`: Signed integers
- `f32`, `f64`: IEEE floating point
- `tensor<NxMxT>`: Multi-dimensional tensors

#### Type Hierarchy
```
Type (base)
├── IntegerType
├── FloatType  
└── TensorType
    ├── dimensions: List<int>
    └── element_type: Type
```

**Design Rationale:** Minimal type system focuses on essential types needed for linear algebra while remaining extensible for future dialects.

### Attribute System

#### Attribute Types
- `IntegerAttr`: Compile-time integer constants
- `FloatAttr`: Compile-time floating-point constants  
- `StringAttr`: String literals and identifiers
- `ArrayAttr`: Lists of other attributes

**Design Rationale:** Attributes provide compile-time constant data without complicating the runtime value system.

### Dialect-Specific Data Models

#### Linalg Dialect Operations

**MatMul Operation:**
```
linalg.matmul ins(%lhs, %rhs : tensor<MxKxf32>, tensor<KxNxf32>) 
              outs(%out : tensor<MxNxf32>) -> tensor<MxNxf32>
```

**Add Operation:**
```
linalg.add ins(%lhs, %rhs : tensor<NxMxf32>, tensor<NxMxf32>)
           outs(%out : tensor<NxMxf32>) -> tensor<NxMxf32>
```

**Fill Operation:**
```
linalg.fill ins(%value : f32) outs(%out : tensor<NxMxf32>) -> tensor<NxMxf32>
```

**Design Rationale:** Linalg operations follow a consistent pattern with explicit input/output specification, making data flow clear and enabling optimization.

## Error Handling

### Error Categories
1. **Parse Errors**: Syntax errors in textual IR
2. **Verification Errors**: Semantic inconsistencies in IR structure
3. **Type Errors**: Type mismatches in operations
4. **Pass Errors**: Transformation failures

### Error Reporting Strategy
- **C++**: Exception-based error handling with detailed error messages
- **Rust**: Result<T, Error> types with structured error information
- **Python**: Exception-based handling with traceback information

**Design Rationale:** Language-appropriate error handling maintains idiomatic code while providing consistent error information across implementations.

## Testing Strategy

### Multi-Level Testing Approach

#### Unit Tests
- Individual component testing (parser, printer, passes)
- Language-specific test frameworks
- Mock objects for isolated testing

#### Integration Tests  
- End-to-end pipeline testing
- Cross-dialect interaction testing
- FileCheck-based output validation

#### Cross-Language Consistency Tests
```bash
# Generate output from all implementations
atomlir-opt-cpp test.atmlir -pass-pipeline="linalg-canonicalize" > cpp.out
atomlir-opt-rs  test.atmlir -pass-pipeline="linalg-canonicalize" > rust.out  
atomlir-opt-py  test.atmlir -pass-pipeline="linalg-canonicalize" > python.out

# Verify identical output
diff cpp.out rust.out && diff rust.out python.out
```

### FileCheck Engine Design

#### Pattern Matching Engine
```
class/struct FileCheckEngine:
  + check_file(input: String, patterns: List<CheckPattern>) -> Result<void>
  + parse_check_patterns(test_file: String) -> List<CheckPattern>
```

#### Check Pattern Types
- `CHECK: pattern` - Must appear in output
- `CHECK-NEXT: pattern` - Must appear on next line
- `CHECK-NOT: pattern` - Must not appear before next CHECK
- `CHECK-LABEL: pattern` - Resets search scope

**Design Rationale:** FileCheck provides deterministic output validation that's independent of implementation details, ensuring semantic equivalence across languages.