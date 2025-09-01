# Implementation Plan

- [x] 1. Set up project structure and build systems
  - Create directory structure for all three language implementations
  - Set up CMakeLists.txt for C++, Cargo.toml for Rust, setup.py for Python
  - Configure build systems to produce atomlir-opt-* binaries
  - _Requirements: 2.3, 9.1, 10.1, 10.2, 10.3_

- [ ] 2. Implement core IR data structures
- [ ] 2.1 Create base IR types and interfaces
  - Implement Type hierarchy (IntegerType, FloatType, TensorType) in all languages
  - Create Attribute system (IntegerAttr, FloatAttr, StringAttr, ArrayAttr)
  - Write Value class with SSA semantics and use-def chains
  - _Requirements: 1.3, 5.1, 6.1_

- [ ] 2.2 Implement Operation and Block structures
  - Create Operation class with opcode, operands, results, and attributes
  - Implement Block class containing sequences of operations
  - Add operation verification methods for structural consistency
  - _Requirements: 1.4, 3.2_

- [ ] 2.3 Implement Module container
  - Create Module class as top-level IR container
  - Add function storage and global value management
  - Implement module-level verification and validation
  - _Requirements: 1.4, 4.5_

- [ ] 3. Create lexer and tokenizer
- [ ] 3.1 Implement lexical analysis
  - Write tokenizer for .atmlir format (identifiers, numbers, operators, keywords)
  - Handle SSA value names (%0, %arg0) and operation syntax
  - Add error reporting with line/column information
  - _Requirements: 1.1_

- [ ] 3.2 Create token stream interface
  - Implement token stream with lookahead capabilities
  - Add token position tracking for error messages
  - Write unit tests for lexer with various input formats
  - _Requirements: 1.1_

- [ ] 4. Implement recursive descent parser
- [ ] 4.1 Create parser infrastructure
  - Implement Parser class with token stream and dialect registry
  - Add expect_token and parse error handling methods
  - Create parsing context for symbol table management
  - _Requirements: 1.1, 3.1_

- [ ] 4.2 Implement core parsing methods
  - Write parse_module, parse_function, parse_block methods
  - Implement parse_operation with dialect dispatch
  - Add parse_type and parse_attribute methods
  - _Requirements: 1.1, 3.2, 4.1, 5.2_

- [ ] 4.3 Add SSA value parsing and symbol resolution
  - Implement SSA value name resolution and forward references
  - Add symbol table management for function parameters
  - Write type inference and validation during parsing
  - _Requirements: 1.1, 4.2, 5.3_

- [ ] 5. Implement pretty printer
- [ ] 5.1 Create printer infrastructure
  - Implement Printer class with output stream and formatting
  - Add indentation management and syntax highlighting hooks
  - Create print context for symbol name generation
  - _Requirements: 1.2, 3.3_

- [ ] 5.2 Implement core printing methods
  - Write print_module, print_function, print_block methods
  - Implement print_operation with dialect dispatch
  - Add print_type and print_attribute methods
  - _Requirements: 1.2, 3.3_

- [ ] 5.3 Add SSA value printing and name management
  - Implement SSA value name assignment and deduplication
  - Add consistent formatting for operation syntax
  - Write tests to verify parser/printer round-trip consistency
  - _Requirements: 1.2, 2.2_

- [ ] 6. Create dialect system infrastructure
- [ ] 6.1 Implement dialect registry
  - Create DialectRegistry class for managing loaded dialects
  - Add dialect registration and lookup methods
  - Implement namespace conflict detection and resolution
  - _Requirements: 3.1, 3.5_

- [ ] 6.2 Create base dialect interface
  - Define Dialect trait/interface with parse/print/verify methods
  - Add dialect-specific operation creation and validation
  - Implement dialect namespace management
  - _Requirements: 3.2, 3.3, 3.4_

- [ ] 7. Implement Function dialect
- [ ] 7.1 Create function dialect operations
  - Implement func.func operation for function definitions
  - Add func.call operation with type checking
  - Create func.return operation with return value validation
  - _Requirements: 4.1, 4.2, 4.3_

- [ ] 7.2 Add function dialect parsing and printing
  - Extend parser to handle function syntax and parameter lists
  - Implement function-specific pretty printing with proper formatting
  - Add symbol table integration for function names and parameters
  - _Requirements: 4.1, 4.5_

- [ ] 7.3 Implement function type checking and verification
  - Add function signature validation (parameters vs arguments)
  - Implement return type checking against function signature
  - Write comprehensive tests for function dialect operations
  - _Requirements: 4.2, 4.3, 4.4_

- [ ] 8. Implement Arithmetic dialect
- [ ] 8.1 Create arithmetic operations
  - Implement arith.addi, arith.muli for integer arithmetic
  - Add arith.addf, arith.mulf for floating-point arithmetic
  - Create arith.constant operation for literal values
  - _Requirements: 5.1, 5.2_

- [ ] 8.2 Add arithmetic type checking
  - Implement operand type validation for arithmetic operations
  - Add type compatibility checking between operands
  - Create error reporting for type mismatches
  - _Requirements: 5.3, 5.4_

- [ ] 8.3 Implement constant folding for arithmetic
  - Add compile-time evaluation of constant arithmetic expressions
  - Implement constant propagation within basic blocks
  - Write tests for arithmetic operations and constant folding
  - _Requirements: 5.5_

- [ ] 9. Implement Linalg dialect core
- [ ] 9.1 Create tensor type system
  - Implement TensorType with dimensions and element types
  - Add tensor type parsing and printing (tensor<NxMxf32> syntax)
  - Create tensor type validation and dimension checking
  - _Requirements: 6.1, 6.7_

- [ ] 9.2 Implement linalg operations
  - Create linalg.matmul operation with dimension validation
  - Implement linalg.add operation for element-wise tensor addition
  - Add linalg.fill operation for tensor initialization
  - _Requirements: 6.2, 6.7_

- [ ] 9.3 Add linalg operation verification
  - Implement dimension compatibility checking for matmul (MxK * KxN -> MxN)
  - Add shape validation for element-wise operations
  - Create comprehensive error messages for dimension mismatches
  - _Requirements: 6.5, 6.7_

- [ ] 10. Implement pass infrastructure
- [ ] 10.1 Create pass manager framework
  - Implement PassManager class with pass registration and execution
  - Add pass dependency tracking and ordering
  - Create pass pipeline parsing from command-line strings
  - _Requirements: 7.1, 7.3_

- [ ] 10.2 Implement base pass interface
  - Define Pass trait/interface with run_on_module and run_on_function methods
  - Add pass result tracking (modified/unchanged)
  - Implement pass failure handling and error propagation
  - _Requirements: 7.2, 7.4_

- [ ] 10.3 Create pass utilities
  - Implement IR traversal utilities for pass implementations
  - Add dominance analysis and CFG utilities
  - Create pass testing framework with before/after IR comparison
  - _Requirements: 7.5_

- [ ] 11. Implement Linalg optimization passes
- [ ] 11.1 Create linalg canonicalization pass
  - Implement pattern matching for common linalg operation simplifications
  - Add identity operation elimination (A + 0, A * 1)
  - Create operation reordering for better optimization opportunities
  - _Requirements: 6.3, 6.7_

- [ ] 11.2 Implement linalg constant folding pass
  - Add compile-time evaluation of constant tensor operations
  - Implement constant tensor creation and manipulation
  - Create folding rules for linalg.fill with constant values
  - _Requirements: 6.4, 6.7_

- [ ] 11.3 Create dead code elimination pass
  - Implement unused operation detection and removal
  - Add SSA use-def analysis for liveness computation
  - Create safe operation elimination with side-effect analysis
  - _Requirements: 6.6, 6.7_

- [ ] 12. Create command-line interface
- [ ] 12.1 Implement atomlir-opt-* binaries
  - Create main() functions for C++, Rust, and Python implementations
  - Add command-line argument parsing (input file, output file, passes)
  - Implement pass pipeline parsing and execution
  - _Requirements: 9.1, 9.2_

- [ ] 12.2 Add consistent CLI interface
  - Implement identical argument formats across all implementations
  - Add help text and usage information
  - Create error handling and user-friendly error messages
  - _Requirements: 9.3, 9.4, 9.5_

- [ ] 13. Implement FileCheck testing engine
- [ ] 13.1 Create FileCheck parser
  - Implement CHECK directive parsing (CHECK, CHECK-NEXT, CHECK-NOT, CHECK-LABEL)
  - Add pattern extraction from test files with line number tracking
  - Create regex pattern compilation and validation
  - _Requirements: 8.1, 8.2, 8.3, 8.4_

- [ ] 13.2 Implement FileCheck matcher
  - Create pattern matching engine with line-by-line processing
  - Add CHECK-NEXT immediate line matching
  - Implement CHECK-NOT negative pattern matching
  - _Requirements: 8.1, 8.2, 8.3_

- [ ] 13.3 Add FileCheck CLI tool
  - Create atomlir-filecheck binary with input file processing
  - Implement detailed failure reporting with line numbers and patterns
  - Add support for multiple input files and batch processing
  - _Requirements: 8.5_

- [ ] 14. Create comprehensive test suite
- [ ] 14.1 Write core IR tests
  - Create parser/printer round-trip tests for all IR constructs
  - Add SSA value resolution and type checking tests
  - Implement module verification and error handling tests
  - _Requirements: 1.1, 1.2, 1.4_

- [ ] 14.2 Create dialect-specific tests
  - Write function dialect tests (definitions, calls, returns)
  - Add arithmetic dialect tests with type checking
  - Create comprehensive linalg dialect tests with tensor operations
  - _Requirements: 4.1, 4.2, 4.3, 5.1, 5.2, 5.3, 6.2, 6.5_

- [ ] 14.3 Implement cross-language consistency tests
  - Create identical .atmlir test files for all three implementations
  - Add FileCheck validation for identical output across languages
  - Implement automated testing pipeline for cross-language verification
  - _Requirements: 2.1, 2.2, 8.6_

- [ ] 15. Integration and validation
- [ ] 15.1 Verify cross-language consistency
  - Run identical test suites across C++, Rust, and Python implementations
  - Validate that all implementations produce byte-identical output
  - Create regression tests for semantic equivalence
  - _Requirements: 2.1, 2.2, 2.4_

- [ ] 15.2 Performance and correctness validation
  - Add stress tests with large IR files and complex pass pipelines
  - Implement memory leak detection and resource usage monitoring
  - Create end-to-end integration tests with real-world IR examples
  - _Requirements: 1.5, 7.5_