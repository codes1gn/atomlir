#pragma once

#include "Operation.h"
#include <string>
#include <vector>
#include <memory>
#include <optional>

namespace atomlir {

// Forward declarations
class Function;

/// A basic block containing a sequence of operations
/// 
/// A Block represents a maximal sequence of operations that execute
/// sequentially without any internal control flow. Once execution enters
/// a block, it will execute every operation in that block in order.
///
/// Blocks are fundamental to control flow analysis:
/// - Operations within a block execute sequentially
/// - No internal branches or jumps within a block
/// - Single entry point (first operation)
/// - Single exit point (last operation, typically a terminator)
class Block {
private:
    std::optional<std::string> label_;                      // Optional block label
    std::vector<std::unique_ptr<Operation>> operations_;    // Operations in execution order
    Function* parentFunction_;                              // Function containing this block
    
    // TODO: Add block arguments, predecessors, successors in later tasks

public:
    /// Create a new empty block
    explicit Block(std::optional<std::string> label = std::nullopt);
    
    /// Destructor
    ~Block() = default;
    
    /// Get the block label
    const std::optional<std::string>& getLabel() const { return label_; }
    
    /// Set the block label
    void setLabel(const std::string& label) { label_ = label; }
    
    /// Get the number of operations in this block
    size_t getNumOperations() const { return operations_.size(); }
    
    /// Check if this block is empty
    bool isEmpty() const { return operations_.empty(); }
    
    /// Get all operations in this block
    std::vector<Operation*> getOperations() const;
    
    /// Get an operation by index
    Operation* getOperation(size_t index) const;
    
    /// Add an operation to the end of this block
    Operation* appendOperation(std::unique_ptr<Operation> op);
    
    /// Insert an operation at a specific position
    void insertOperation(size_t index, std::unique_ptr<Operation> op);
    
    /// Remove an operation by index
    std::unique_ptr<Operation> removeOperation(size_t index);
    
    /// Get the parent function
    Function* getParentFunction() const { return parentFunction_; }
    
    /// Set the parent function (should only be called by Function)
    void setParentFunction(Function* func) { parentFunction_ = func; }
    
    /// Verify the structural consistency of this block
    bool verify() const;
    
    /// Get a string representation for debugging
    std::string toString() const;
    
    /// Create a new empty block
    static std::unique_ptr<Block> create(std::optional<std::string> label = std::nullopt);
};

} // namespace atomlir