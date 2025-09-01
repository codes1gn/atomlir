cmake_minimum_required(VERSION 3.16)
project(AtomIR-CPP VERSION 1.0.0 LANGUAGES CXX)

# Set C++ standard
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Compiler flags
set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -Wall -Wextra -Werror")
set(CMAKE_CXX_FLAGS_DEBUG "-g -O0")
set(CMAKE_CXX_FLAGS_RELEASE "-O3 -DNDEBUG")

# Include directories
include_directories(include)

# Core IR library
add_library(AtomIR-Core
    lib/IR/Module.cpp
    lib/IR/Function.cpp
    lib/IR/Operation.cpp
    lib/IR/Block.cpp
    lib/IR/Value.cpp
    lib/IR/Type.cpp
    lib/IR/Attribute.cpp
    lib/Parser/Lexer.cpp
    lib/Parser/Parser.cpp
    lib/Printer/Printer.cpp
    lib/Pass/PassManager.cpp
    lib/Pass/Pass.cpp
)

# Dialect libraries
add_library(AtomIR-Dialects
    lib/Dialects/Func/FuncDialect.cpp
    lib/Dialects/Func/FuncOps.cpp
    lib/Dialects/Arith/ArithDialect.cpp
    lib/Dialects/Arith/ArithOps.cpp
    lib/Dialects/Linalg/LinalgDialect.cpp
    lib/Dialects/Linalg/LinalgOps.cpp
    lib/Dialects/Linalg/LinalgPasses.cpp
)

target_link_libraries(AtomIR-Dialects AtomIR-Core)

# Main optimizer tool
add_executable(atomlir-opt-cpp
    tools/atomlir-opt-cpp/main.cpp
)

target_link_libraries(atomlir-opt-cpp AtomIR-Core AtomIR-Dialects)

# Set output directory for binaries
set_target_properties(atomlir-opt-cpp PROPERTIES
    RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/tools
)

# Test executable
add_executable(test_lexer
    tests/test_lexer.cpp
)

target_link_libraries(test_lexer AtomIR-Core)

# Set output directory for test binaries
set_target_properties(test_lexer PROPERTIES
    RUNTIME_OUTPUT_DIRECTORY ${CMAKE_BINARY_DIR}/tests
)

# Install targets
install(TARGETS atomlir-opt-cpp DESTINATION bin)
install(DIRECTORY include/ DESTINATION include)