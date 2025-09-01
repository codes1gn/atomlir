# AtomIR Multi-Implementation Project

## Vision
Create a minimalist, educational IR framework implemented across multiple programming languages to demonstrate compiler design patterns and language-specific trade-offs without heavyweight dependencies.

## Core Principles
- **Minimalist**: Implement only essential IR components - no bloat, no unnecessary abstractions
- **Self-contained**: Zero external dependencies (no LLVM/MLIR) - builds anywhere
- **Educational**: Clear, readable code that highlights language design trade-offs
- **Consistent**: Identical semantics and behavior across all language implementations
- **Testable**: Comprehensive validation through unified FileCheck-based testing
- **Humanized**: Code should be immediately readable and understandable by humans, with descriptive names, comprehensive comments, and clear structure that follows natural thought patterns

## Primary Goals
1. **Core IR Framework**: Parser, printer, pass manager, and basic dialects in C++, Rust, and Python
2. **Dialect Demonstration**: Full Linalg dialect implementation showing tensor operations across languages
3. **Unified Testing**: Built-in FileCheck engine ensuring cross-language consistency
4. **Zero Dependencies**: Completely self-contained implementations that build without external IR frameworks

## Success Criteria
- All three language implementations pass identical test suites
- Each implementation builds with standard language toolchains only
- Linalg dialect demonstrates real tensor operations (matmul, add, fill) with optimization passes
- FileCheck engine validates output consistency across languages
- Code serves as educational reference for IR design patterns

## Non-Goals
- Production-grade performance optimization
- JIT compilation or machine code generation  
- Complex type systems or advanced language features
- External toolchain integration
