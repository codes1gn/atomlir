#include "atomlir/IR/Block.h"
#include <sstream>

namespace atomlir {

Block::Block(std::optional<std::string> label) 
    : label_(label), parentFunction_(nullptr) {
}

std::vector<Operation*> Block::getOperations() const {
    std::vector<Operation*> ops;
    for (const auto& op : operations_) {
        ops.push_back(op.get());
    }
    return ops;
}

Operation* Block::getOperation(size_t index) const {
    if (index >= operations_.size()) {
        return nullptr;
    }
    return operations_[index].get();
}

Operation* Block::appendOperation(std::unique_ptr<Operation> op) {
    if (op) {
        op->setParentBlock(this);
        Operation* opPtr = op.get();
        operations_.push_back(std::move(op));
        return opPtr;
    }
    return nullptr;
}

void Block::insertOperation(size_t index, std::unique_ptr<Operation> op) {
    if (op && index <= operations_.size()) {
        op->setParentBlock(this);
        operations_.insert(operations_.begin() + index, std::move(op));
    }
}

std::unique_ptr<Operation> Block::removeOperation(size_t index) {
    if (index >= operations_.size()) {
        return nullptr;
    }
    
    auto op = std::move(operations_[index]);
    operations_.erase(operations_.begin() + index);
    op->setParentBlock(nullptr);
    return op;
}

bool Block::verify() const {
    // Basic structural verification
    // TODO: Add more sophisticated verification in later tasks
    
    // Check that all operations have this block as their parent
    for (const auto& op : operations_) {
        if (op->getParentBlock() != this) {
            return false;
        }
        
        // Verify each operation
        if (!op->verify()) {
            return false;
        }
    }
    
    return true;
}

std::string Block::toString() const {
    std::ostringstream oss;
    
    // Print block label if it exists
    if (label_) {
        oss << "^" << *label_ << ":\n";
    } else {
        oss << "^block:\n";
    }
    
    // Print operations
    for (const auto& op : operations_) {
        oss << "  " << op->toString() << "\n";
    }
    
    return oss.str();
}

std::unique_ptr<Block> Block::create(std::optional<std::string> label) {
    return std::make_unique<Block>(label);
}

} // namespace atomlir