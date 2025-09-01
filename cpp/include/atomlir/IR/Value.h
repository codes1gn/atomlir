#pragma once

#include "Type.h"
#include <memory>
#include <string>
#include <set>
#include <optional>

namespace atomlir {

// Forward declarations
class Operation;

/// Represents an SSA value in the IR
/// 
/// In SSA (Static Single Assignment) form, every value is defined exactly once
/// and can be used multiple times. Values are the primary way that data flows
/// between operations in the IR.
///
/// Key concepts:
/// - Definition: The operation that produces/defines this value
/// - Uses: The set of operations that consume this value as input  
/// - Type: The data type of this value (e.g., i32, f64, tensor<4x4xf32>)
/// - SSA Name: The textual identifier for this value (e.g., %0, %result)
class Value {
private:
    std::shared_ptr<Type> type_;
    std::optional<std::string> ssaName_;
    Operation* definingOp_;  // The operation that defines this value
    std::set<Operation*> users_;  // Operations that use this value

public:
    /// Create a new SSA value
    /// @param type The data type of this value
    /// @param ssaName Optional SSA name for textual representation
    explicit Value(std::shared_ptr<Type> type, std::optional<std::string> ssaName = std::nullopt)
        : type_(std::move(type)), ssaName_(ssaName), definingOp_(nullptr) {}
    
    /// Get the data type of this value
    std::shared_ptr<Type> getType() const { return type_; }
    
    /// Get the SSA name of this value (e.g., "%0", "%result")
    const std::optional<std::string>& getSSAName() const { return ssaName_; }
    
    /// Set the SSA name of this value
    void setSSAName(const std::string& name) { ssaName_ = name; }
    
    /// Get the operation that defines this value
    Operation* getDefiningOp() const { return definingOp_; }
    
    /// Set the operation that defines this value
    /// This should only be called by Operation when creating results
    void setDefiningOp(Operation* op) { definingOp_ = op; }
    
    /// Get the number of operations that use this value
    size_t getNumUses() const { return users_.size(); }
    
    /// Check if this value has no uses (is dead)
    bool hasNoUses() const { return users_.empty(); }
    
    /// Check if this value has exactly one use
    bool hasSingleUse() const { return users_.size() == 1; }
    
    /// Get all operations that use this value
    const std::set<Operation*>& getUsers() const { return users_; }
    
    /// Add a user of this value
    /// This should only be called by Operation when adding operands
    void addUser(Operation* user) { users_.insert(user); }
    
    /// Remove a user of this value
    /// This should only be called by Operation when removing operands
    void removeUser(Operation* user) { users_.erase(user); }
    
    /// Replace all uses of this value with another value
    /// This is a fundamental SSA transformation operation
    void replaceAllUsesWith(Value* newValue);
    
    /// Get a string representation for debugging
    std::string toString() const {
        std::string name = ssaName_ ? *ssaName_ : "unnamed";
        return name + " : " + type_->toString();
    }
};

} // namespace atomlir