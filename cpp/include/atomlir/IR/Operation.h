#pragma once

#include "Value.h"
#include "Attribute.h"
#include <string>
#include <vector>
#include <map>
#include <memory>

namespace atomlir {

// Forward declarations
class Block;

/// Base class for all IR operations
/// 
/// An Operation represents a single instruction or computation in the IR.
/// It encapsulates the opcode, operands, results, and attributes needed
/// to understand and execute that computation.
///
/// Operations follow SSA form:
/// - Each operation can produce zero or more result values
/// - Each operation consumes zero or more operand values
/// - Values are defined exactly once and used zero or more times
class Operation {
private:
    std::string opcode_;                                    // Operation name (e.g., "arith.add")
    std::vector<Value*> operands_;                          // Input SSA values
    std::vector<std::unique_ptr<Value>> results_;           // Output SSA values
    std::map<std::string, std::shared_ptr<Attribute>> attributes_; // Compile-time data
    Block* parentBlock_;                                    // Block containing this operation

public:
    /// Create a new operation with the given opcode
    explicit Operation(const std::string& opcode);
    
    /// Destructor
    virtual ~Operation() = default;
    
    /// Get the opcode/name of this operation
    const std::string& getOpcode() const { return opcode_; }
    
    /// Get the operands (input values) of this operation
    const std::vector<Value*>& getOperands() const { return operands_; }
    
    /// Get the results (output values) of this operation
    std::vector<Value*> getResults() const;
    
    /// Get the number of operands
    size_t getNumOperands() const { return operands_.size(); }
    
    /// Get the number of results
    size_t getNumResults() const { return results_.size(); }
    
    /// Get an operand by index
    Value* getOperand(size_t index) const;
    
    /// Get a result by index
    Value* getResult(size_t index) const;
    
    /// Add an operand to this operation
    void addOperand(Value* operand);
    
    /// Add a result to this operation
    Value* addResult(std::shared_ptr<Type> type, const std::string& ssaName = "");
    
    /// Replace an operand with a new value
    void replaceOperand(Value* oldValue, Value* newValue);
    
    /// Get all attributes
    const std::map<std::string, std::shared_ptr<Attribute>>& getAttributes() const { return attributes_; }
    
    /// Get an attribute by name
    std::shared_ptr<Attribute> getAttribute(const std::string& name) const;
    
    /// Set an attribute
    void setAttribute(const std::string& name, std::shared_ptr<Attribute> attr);
    
    /// Check if an attribute exists
    bool hasAttribute(const std::string& name) const;
    
    /// Get the parent block
    Block* getParentBlock() const { return parentBlock_; }
    
    /// Set the parent block (should only be called by Block)
    void setParentBlock(Block* block) { parentBlock_ = block; }
    
    /// Verify the structural consistency of this operation
    virtual bool verify() const;
    
    /// Get a string representation for debugging
    std::string toString() const;
    
    /// Create a new operation with the given opcode
    static std::unique_ptr<Operation> create(const std::string& opcode);
};

} // namespace atomlir