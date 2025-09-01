#include "atomlir/IR/Operation.h"
#include "atomlir/IR/Block.h"
#include <sstream>

namespace atomlir {

Operation::Operation(const std::string& opcode) 
    : opcode_(opcode), parentBlock_(nullptr) {
}

std::vector<Value*> Operation::getResults() const {
    std::vector<Value*> results;
    for (const auto& result : results_) {
        results.push_back(result.get());
    }
    return results;
}

Value* Operation::getOperand(size_t index) const {
    if (index >= operands_.size()) {
        return nullptr;
    }
    return operands_[index];
}

Value* Operation::getResult(size_t index) const {
    if (index >= results_.size()) {
        return nullptr;
    }
    return results_[index].get();
}

void Operation::addOperand(Value* operand) {
    if (operand) {
        operands_.push_back(operand);
        operand->addUser(this);
    }
}

Value* Operation::addResult(std::shared_ptr<Type> type, const std::string& ssaName) {
    auto result = std::make_unique<Value>(type, ssaName.empty() ? std::nullopt : std::optional<std::string>(ssaName));
    result->setDefiningOp(this);
    Value* resultPtr = result.get();
    results_.push_back(std::move(result));
    return resultPtr;
}

void Operation::replaceOperand(Value* oldValue, Value* newValue) {
    for (size_t i = 0; i < operands_.size(); ++i) {
        if (operands_[i] == oldValue) {
            // Remove this operation as a user of the old value
            oldValue->removeUser(this);
            
            // Update to the new value
            operands_[i] = newValue;
            
            // Add this operation as a user of the new value
            if (newValue) {
                newValue->addUser(this);
            }
        }
    }
}

std::shared_ptr<Attribute> Operation::getAttribute(const std::string& name) const {
    auto it = attributes_.find(name);
    return (it != attributes_.end()) ? it->second : nullptr;
}

void Operation::setAttribute(const std::string& name, std::shared_ptr<Attribute> attr) {
    attributes_[name] = attr;
}

bool Operation::hasAttribute(const std::string& name) const {
    return attributes_.find(name) != attributes_.end();
}

bool Operation::verify() const {
    // Basic structural verification
    // TODO: Add more sophisticated verification in later tasks
    
    // Check that all operands are valid
    for (const Value* operand : operands_) {
        if (!operand) {
            return false;
        }
    }
    
    // Check that all results have this operation as their defining op
    for (const auto& result : results_) {
        if (result->getDefiningOp() != this) {
            return false;
        }
    }
    
    return true;
}

std::string Operation::toString() const {
    std::ostringstream oss;
    
    // Print results
    if (!results_.empty()) {
        for (size_t i = 0; i < results_.size(); ++i) {
            if (i > 0) oss << ", ";
            oss << results_[i]->toString();
        }
        oss << " = ";
    }
    
    // Print opcode
    oss << opcode_;
    
    // Print operands
    if (!operands_.empty()) {
        oss << " ";
        for (size_t i = 0; i < operands_.size(); ++i) {
            if (i > 0) oss << ", ";
            oss << operands_[i]->toString();
        }
    }
    
    // Print attributes
    if (!attributes_.empty()) {
        oss << " {";
        bool first = true;
        for (const auto& [name, attr] : attributes_) {
            if (!first) oss << ", ";
            oss << name << " = " << attr->toString();
            first = false;
        }
        oss << "}";
    }
    
    return oss.str();
}

std::unique_ptr<Operation> Operation::create(const std::string& opcode) {
    return std::make_unique<Operation>(opcode);
}

} // namespace atomlir