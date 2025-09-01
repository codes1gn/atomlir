# AtomIR Architecture

This document describes the high-level architecture of the AtomIR framework.

## Core Components

### IR Infrastructure
- **Module**: Top-level container for functions and global data
- **Operation**: Base abstraction for all IR instructions
- **Block**: Sequence of operations with control flow
- **Value**: SSA values with use-def chains
- **Type System**: Minimal type hierarchy with dialect extensions

### Dialect System
- **Function Dialect**: Function definitions, calls, returns
- **Arithmetic Dialect**: Basic arithmetic operations
- **Linalg Dialect**: Linear algebra operations with tensor types

### Infrastructure
- **Parser**: Textual IR to in-memory representation
- **Printer**: In-memory IR to textual format
- **Pass Manager**: Transformation pipeline orchestration
- **FileCheck**: Output validation testing engine

## Design Principles

1. **Minimalism**: Only essential components, no unnecessary abstractions
2. **Consistency**: Identical semantics across all language implementations
3. **Extensibility**: Plugin-based dialect system for domain-specific operations
4. **Testability**: Comprehensive validation through FileCheck testing