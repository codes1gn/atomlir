/**
 * AtomIR Module Implementation
 * 
 * This file implements the Module class methods defined in Module.h.
 * The Module serves as the top-level container for IR programs and
 * provides the primary interface for parsing, printing, and validation.
 */

#include "atomlir/IR/Module.h"
#include <sstream>

namespace atomlir {

std::unique_ptr<Module> Module::parseFromText(const std::string& textual_ir_source) {
    // TODO: Implement the actual parser in a future task
    // For now, we suppress the unused parameter warning and return an empty module
    // to maintain API compatibility during development
    (void)textual_ir_source;  // Suppress unused parameter warning
    
    // Create and return an empty module as a placeholder
    // This allows the API to be used even before the parser is implemented
    return std::make_unique<Module>();
}

std::string Module::toTextualFormat() const {
    std::ostringstream oss;
    
    // Print module header
    oss << "// AtomIR Module\n";
    
    // Print global values
    if (!global_symbol_table_.empty()) {
        oss << "\n// Global Values\n";
        for (const auto& global : global_symbol_table_) {
            (void)global; // Suppress unused variable warning
            oss << "// Global value placeholder\n";
        }
    }
    
    // Print functions
    if (!function_definitions_.empty()) {
        oss << "\n// Functions\n";
        for (const auto& func : function_definitions_) {
            (void)func; // Suppress unused variable warning
            oss << "// Function placeholder\n";
        }
    }
    
    // If module is empty, indicate that
    if (isEmpty()) {
        oss << "\n// Empty module\n";
    }
    
    return oss.str();
}

bool Module::verifyStructuralIntegrity() const {
    // Basic structural verification
    // TODO: Implement comprehensive verification in a future task
    
    // Verify all functions
    for (const auto& func : function_definitions_) {
        if (!func) {
            return false; // Null function pointer
        }
        // TODO: Add function verification when Function is fully implemented
    }
    
    // Verify all global values
    for (const auto& global : global_symbol_table_) {
        if (!global) {
            return false; // Null global value pointer
        }
        // TODO: Add global value verification when GlobalValue is fully implemented
    }
    
    return true;
}

void Module::addFunctionDefinition(std::unique_ptr<Function> function_to_add) {
    if (function_to_add) {
        // Transfer ownership of the function to this module
        // The function will be automatically destroyed when the module is destroyed
        function_definitions_.push_back(std::move(function_to_add));
        
        // Note: In the future, we may want to add additional validation here:
        // - Check for duplicate function names
        // - Validate function signatures
        // - Update symbol tables
    }
}

void Module::addGlobalValue(std::unique_ptr<GlobalValue> global_value) {
    if (global_value) {
        global_symbol_table_.push_back(std::move(global_value));
    }
}

Function* Module::getFunction(size_t index) const {
    if (index >= function_definitions_.size()) {
        return nullptr;
    }
    return function_definitions_[index].get();
}

GlobalValue* Module::getGlobalValue(size_t index) const {
    if (index >= global_symbol_table_.size()) {
        return nullptr;
    }
    return global_symbol_table_[index].get();
}

std::string Module::toString() const {
    std::ostringstream oss;
    oss << "Module(functions=" << getFunctionCount() 
        << ", globals=" << getGlobalSymbolCount() << ")";
    return oss.str();
}

std::unique_ptr<Module> Module::create() {
    return std::make_unique<Module>();
}

} // namespace atomlir