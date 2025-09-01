#pragma once

/**
 * AtomIR Module - The Top-Level Container for IR Programs
 * 
 * This header defines the Module class, which serves as the root container
 * for all IR constructs in an AtomIR program. A Module contains functions,
 * global values, and provides the primary interface for parsing, printing,
 * and validating IR code.
 * 
 * The Module acts as the entry point for most IR operations and maintains
 * the global scope and symbol table for the entire program.
 * 
 * Key responsibilities:
 * - Managing function definitions and their lifetimes
 * - Maintaining global symbol table for constants and variables
 * - Providing parsing interface from textual IR to in-memory representation
 * - Providing printing interface from in-memory representation to textual IR
 * - Validating structural integrity and semantic correctness
 */

#include <memory>
#include <string>
#include <vector>
#include <map>
#include <optional>
#include "Function.h"
#include "Block.h"

namespace atomlir {

/**
 * The top-level container for an AtomIR program.
 * 
 * A Module represents a complete compilation unit and contains:
 * - Function definitions that can be called and optimized
 * - Global values and constants accessible throughout the program
 * - Module-level metadata and attributes
 * 
 * The Module provides the main interface for:
 * - Parsing textual IR into in-memory representation
 * - Converting in-memory IR back to textual format
 * - Validating the structural integrity of the IR
 * - Managing the global symbol table
 * 
 * Design principles:
 * - Non-copyable to prevent accidental expensive copies
 * - Movable to allow efficient transfer of ownership
 * - RAII-compliant with automatic resource management
 * - Exception-safe with strong exception guarantees
 * 
 * Example usage:
 *   // Create an empty module
 *   auto module = std::make_unique<Module>();
 *   
 *   // Parse from text
 *   auto parsed_module = Module::parseFromText(ir_source_code);
 *   
 *   // Convert back to text
 *   std::string textual_ir = module->toTextualFormat();
 */
class Module {
public:
    /**
     * Initialize an empty Module.
     * 
     * Creates a new Module with no functions or global values.
     * The module is ready to have functions and globals added to it.
     */
    Module() = default;
    
    /**
     * Destructor - automatically cleans up all contained functions and globals.
     */
    ~Module() = default;

    // Prevent accidental copying (modules can be large and expensive to copy)
    Module(const Module&) = delete;
    Module& operator=(const Module&) = delete;
    
    // Allow efficient moving (transfer ownership without copying)
    Module(Module&&) = default;
    Module& operator=(Module&&) = default;

    /**
     * Parse a Module from textual AtomIR format.
     * 
     * Takes a string containing AtomIR source code and converts it into
     * an in-memory Module representation. This is the primary way to
     * load IR from files or strings.
     * 
     * @param textual_ir_source String containing valid AtomIR source code
     * @return Unique pointer to a new Module containing the parsed IR constructs
     * @throws ParseError If the input contains invalid IR syntax
     * 
     * Note: This method is currently a placeholder and will be implemented
     *       when the parser infrastructure is complete.
     */
    static std::unique_ptr<Module> parseFromText(const std::string& textual_ir_source);
    
    /// Legacy method name for compatibility - delegates to parseFromText
    static std::unique_ptr<Module> parse(const std::string& text) {
        return parseFromText(text);
    }

    /**
     * Convert this Module to textual AtomIR format.
     * 
     * Generates a human-readable string representation of this Module
     * that can be written to files, displayed to users, or parsed
     * back into a Module.
     * 
     * @return String containing the textual representation of this Module
     * 
     * Note: This method is currently a placeholder and will be implemented
     *       when the printer infrastructure is complete.
     */
    std::string toTextualFormat() const;
    
    /// Legacy method name for compatibility - delegates to toTextualFormat
    std::string print() const {
        return toTextualFormat();
    }

    /**
     * Verify that this Module is structurally sound and semantically valid.
     * 
     * Performs comprehensive validation including:
     * - All SSA values are properly defined before use
     * - Function signatures match their call sites
     * - Type consistency throughout the IR
     * - No dangling references or undefined symbols
     * 
     * @return true if the Module passes all validation checks, false otherwise
     * 
     * Note: This method is currently a placeholder and will be implemented
     *       when the verification infrastructure is complete.
     */
    bool verifyStructuralIntegrity() const;
    
    /// Legacy method name for compatibility - delegates to verifyStructuralIntegrity
    bool verify() const {
        return verifyStructuralIntegrity();
    }

    /**
     * Add a function definition to this Module.
     * 
     * Registers a new function in this Module's symbol table, making it
     * available for calls from other functions and for optimization passes.
     * 
     * @param function_to_add Unique pointer to the Function to add to this Module
     * 
     * Note: The function name must be unique within this Module's namespace.
     *       Ownership of the function is transferred to the Module.
     */
    void addFunctionDefinition(std::unique_ptr<Function> function_to_add);
    
    /**
     * Add a global value to this Module.
     * 
     * @param global_value Unique pointer to the GlobalValue to add
     */
    void addGlobalValue(std::unique_ptr<GlobalValue> global_value);

    /**
     * Get all function definitions in this Module.
     * 
     * Returns a const reference to the internal vector of functions.
     * This allows efficient iteration without copying.
     * 
     * @return Const reference to vector of Function unique pointers
     */
    const std::vector<std::unique_ptr<Function>>& getFunctionDefinitions() const { 
        return function_definitions_; 
    }
    
    /**
     * Get all global values in this Module.
     * 
     * @return Const reference to vector of GlobalValue unique pointers
     */
    const std::vector<std::unique_ptr<GlobalValue>>& getGlobalValues() const {
        return global_symbol_table_;
    }
    
    /**
     * Get a function by index.
     * 
     * @param index The index of the function to retrieve
     * @return Pointer to the Function, or nullptr if index is out of bounds
     */
    Function* getFunction(size_t index) const;
    
    /**
     * Get a global value by index.
     * 
     * @param index The index of the global value to retrieve
     * @return Pointer to the GlobalValue, or nullptr if index is out of bounds
     */
    GlobalValue* getGlobalValue(size_t index) const;
    
    /**
     * Get the number of functions defined in this Module.
     * 
     * @return Integer count of function definitions
     */
    size_t getFunctionCount() const { 
        return function_definitions_.size(); 
    }
    
    /**
     * Get the number of global symbols defined in this Module.
     * 
     * @return Integer count of global values (constants, variables, etc.)
     */
    size_t getGlobalSymbolCount() const { 
        return global_symbol_table_.size(); 
    }
    
    /**
     * Check if this module is empty (no functions or globals).
     * 
     * @return True if the module contains no functions or global values
     */
    bool isEmpty() const {
        return function_definitions_.empty() && global_symbol_table_.empty();
    }
    
    /**
     * Get a string representation for debugging.
     * 
     * @return String suitable for debugging and logging
     */
    std::string toString() const;
    
    /**
     * Create a new empty module.
     * 
     * @return Unique pointer to a new Module
     */
    static std::unique_ptr<Module> create();

private:
    /// Vector of all function definitions in this module
    /// Functions are the primary executable units in AtomIR
    std::vector<std::unique_ptr<Function>> function_definitions_;
    
    /// Vector of global values (constants, variables, etc.)
    /// Global values have module-wide scope and lifetime
    std::vector<std::unique_ptr<GlobalValue>> global_symbol_table_;
};

} // namespace atomlir