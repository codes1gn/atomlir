# Requirements Document

## Introduction

The AtomIR initialization stage establishes the foundational infrastructure for a minimalist, multi-language intermediate representation framework. This stage focuses on creating the core IR components, basic dialects, and testing infrastructure that will serve as the foundation for educational compiler development across C++, Rust, and Python implementations.

## Requirements

### Requirement 1: Core IR Infrastructure

**User Story:** As a compiler developer, I want a complete IR framework with parsing, printing, and transformation capabilities, so that I can build and manipulate intermediate representations programmatically.

#### Acceptance Criteria

1. WHEN parsing a valid `.atmlir` file THEN the system SHALL produce an in-memory IR representation
2. WHEN printing an in-memory IR THEN the system SHALL generate valid `.atmlir` textual format
3. WHEN creating IR programmatically THEN the system SHALL support SSA value creation and operation building
4. WHEN validating IR THEN the system SHALL detect and report structural inconsistencies
5. IF IR contains undefined SSA values THEN the system SHALL reject the IR with clear error messages

### Requirement 2: Multi-Language Implementation Parity

**User Story:** As an educator, I want identical IR semantics across C++, Rust, and Python implementations, so that students can compare language design trade-offs without semantic differences.

#### Acceptance Criteria

1. WHEN parsing identical `.atmlir` files THEN all three language implementations SHALL produce equivalent IR structures
2. WHEN applying identical transformations THEN all implementations SHALL generate identical output
3. WHEN using CLI tools THEN all `atomlir-opt-*` binaries SHALL accept identical command-line arguments
4. IF an operation is supported in one language THEN it SHALL be supported with identical semantics in all languages
5. WHEN printing IR THEN all implementations SHALL generate byte-identical textual output

### Requirement 3: Built-in Dialect System

**User Story:** As a domain expert, I want to extend the IR with domain-specific operations and types, so that I can represent specialized computations efficiently.

#### Acceptance Criteria

1. WHEN registering a dialect THEN the system SHALL make dialect operations available to the parser
2. WHEN parsing dialect operations THEN the system SHALL create appropriate dialect-specific IR nodes
3. WHEN printing dialect operations THEN the system SHALL use dialect-specific syntax
4. IF a dialect defines custom types THEN the parser SHALL recognize and construct those types
5. WHEN loading multiple dialects THEN the system SHALL handle namespace conflicts gracefully

### Requirement 4: Function Dialect Implementation

**User Story:** As a compiler developer, I want basic function definition and call capabilities, so that I can represent modular code structures.

#### Acceptance Criteria

1. WHEN defining a function THEN the system SHALL support typed parameters and return values
2. WHEN calling a function THEN the system SHALL validate argument types against parameter types
3. WHEN returning from a function THEN the system SHALL validate return value types
4. IF function signatures mismatch THEN the system SHALL report type errors during validation
5. WHEN parsing function definitions THEN the system SHALL create proper symbol table entries

### Requirement 5: Arithmetic Dialect Implementation

**User Story:** As a compiler developer, I want basic arithmetic operations, so that I can represent computational expressions in the IR.

#### Acceptance Criteria

1. WHEN using arithmetic operations THEN the system SHALL support integer and floating-point types
2. WHEN creating constants THEN the system SHALL support literal value representation
3. WHEN performing type checking THEN arithmetic operations SHALL validate operand types
4. IF operand types are incompatible THEN the system SHALL report type mismatch errors
5. WHEN optimizing THEN constant arithmetic expressions SHALL be evaluable at compile time

### Requirement 6: Linalg Dialect Implementation

**User Story:** As a machine learning engineer, I want tensor operations with optimization passes, so that I can represent and optimize linear algebra computations.

#### Acceptance Criteria

1. WHEN defining tensors THEN the system SHALL support multi-dimensional tensor types with element types
2. WHEN performing matrix multiplication THEN the system SHALL validate dimension compatibility
3. WHEN applying canonicalization THEN the system SHALL simplify operation patterns
4. WHEN folding constants THEN the system SHALL evaluate compile-time tensor operations
5. IF tensor dimensions are incompatible THEN the system SHALL report dimension mismatch errors
6. WHEN eliminating dead code THEN the system SHALL remove unused tensor operations
7. WHEN parsing linalg operations THEN all three languages SHALL support identical operation syntax

### Requirement 7: Pass Infrastructure

**User Story:** As a compiler developer, I want a pass management system, so that I can apply transformations in controlled pipelines.

#### Acceptance Criteria

1. WHEN defining a pass pipeline THEN the system SHALL execute passes in specified order
2. WHEN a pass modifies IR THEN subsequent passes SHALL see the modified IR
3. WHEN pass dependencies exist THEN the system SHALL enforce dependency ordering
4. IF a pass fails THEN the system SHALL report the failure and halt the pipeline
5. WHEN running passes THEN the system SHALL preserve IR validity between transformations

### Requirement 8: FileCheck Testing Infrastructure

**User Story:** As a test engineer, I want automated output validation, so that I can verify transformation correctness across language implementations.

#### Acceptance Criteria

1. WHEN using CHECK directives THEN the system SHALL match patterns in program output
2. WHEN using CHECK-NEXT THEN the system SHALL match the immediately following line
3. WHEN using CHECK-NOT THEN the system SHALL verify pattern absence in the search region
4. WHEN using CHECK-LABEL THEN the system SHALL reset the search scope
5. IF patterns don't match THEN the system SHALL report specific line and pattern failures
6. WHEN running cross-language tests THEN all implementations SHALL pass identical FileCheck validations

### Requirement 9: Command-Line Interface Consistency

**User Story:** As a developer, I want consistent CLI interfaces across language implementations, so that I can use the same commands regardless of implementation language.

#### Acceptance Criteria

1. WHEN invoking `atomlir-opt-*` THEN all implementations SHALL accept identical argument formats
2. WHEN specifying pass pipelines THEN all implementations SHALL use identical pipeline syntax
3. WHEN processing input files THEN all implementations SHALL handle identical file formats
4. IF invalid arguments are provided THEN all implementations SHALL generate similar error messages
5. WHEN displaying help THEN all implementations SHALL show consistent option descriptions

### Requirement 10: Zero External Dependencies

**User Story:** As a system administrator, I want self-contained builds, so that I can compile the system without installing external IR frameworks.

#### Acceptance Criteria

1. WHEN building C++ implementation THEN only standard C++17 library SHALL be required
2. WHEN building Rust implementation THEN only standard Rust library SHALL be required  
3. WHEN building Python implementation THEN only Python standard library SHALL be required
4. IF external dependencies are needed THEN they SHALL be bundled or implemented internally
5. WHEN deploying THEN the system SHALL run on systems without LLVM or MLIR installed

### Requirement 11: Humanized Code Quality

**User Story:** As a developer learning compiler design, I want code that is immediately readable and understandable, so that I can learn from the implementation and contribute effectively.

#### Acceptance Criteria

1. WHEN reading variable names THEN they SHALL clearly describe their purpose and content
2. WHEN encountering complex logic THEN comments SHALL explain the reasoning and approach
3. WHEN viewing function signatures THEN parameter names SHALL indicate their role and expected values
4. IF an error occurs THEN error messages SHALL clearly explain what went wrong and how to fix it
5. WHEN exploring the codebase THEN the structure SHALL follow logical, intuitive organization patterns
6. WHEN reading class/struct definitions THEN member names SHALL be self-documenting
7. WHEN encountering algorithms THEN comments SHALL explain the high-level approach and key steps
