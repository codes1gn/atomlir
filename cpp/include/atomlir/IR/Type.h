#pragma once

#include <memory>
#include <string>
#include <vector>

namespace atomlir {

/// Base class for all types in the IR
class Type {
public:
    virtual ~Type() = default;
    
    /// Get a string representation of this type
    virtual std::string toString() const = 0;
    
    /// Check if this is an integer type
    virtual bool isInteger() const { return false; }
    
    /// Check if this is a float type
    virtual bool isFloat() const { return false; }
    
    /// Check if this is a tensor type
    virtual bool isTensor() const { return false; }
};

/// Integer type (i8, i16, i32, i64, etc.)
class IntegerType : public Type {
private:
    unsigned width_;

public:
    explicit IntegerType(unsigned width) : width_(width) {}
    
    unsigned getWidth() const { return width_; }
    
    std::string toString() const override {
        return "i" + std::to_string(width_);
    }
    
    bool isInteger() const override { return true; }
    
    /// Create common integer types
    static std::shared_ptr<IntegerType> get32() {
        return std::make_shared<IntegerType>(32);
    }
    
    static std::shared_ptr<IntegerType> get64() {
        return std::make_shared<IntegerType>(64);
    }
};

/// Floating-point type (f16, f32, f64, etc.)
class FloatType : public Type {
private:
    unsigned width_;

public:
    explicit FloatType(unsigned width) : width_(width) {}
    
    unsigned getWidth() const { return width_; }
    
    std::string toString() const override {
        return "f" + std::to_string(width_);
    }
    
    bool isFloat() const override { return true; }
    
    /// Create common float types
    static std::shared_ptr<FloatType> getF32() {
        return std::make_shared<FloatType>(32);
    }
    
    static std::shared_ptr<FloatType> getF64() {
        return std::make_shared<FloatType>(64);
    }
};

/// Multi-dimensional tensor type
class TensorType : public Type {
private:
    std::vector<int64_t> dimensions_;
    std::shared_ptr<Type> elementType_;

public:
    TensorType(std::vector<int64_t> dimensions, std::shared_ptr<Type> elementType)
        : dimensions_(std::move(dimensions)), elementType_(std::move(elementType)) {}
    
    const std::vector<int64_t>& getDimensions() const { return dimensions_; }
    std::shared_ptr<Type> getElementType() const { return elementType_; }
    
    /// Get the rank (number of dimensions) of this tensor
    size_t getRank() const { return dimensions_.size(); }
    
    /// Get the total number of elements in this tensor
    int64_t getNumElements() const {
        int64_t total = 1;
        for (auto dim : dimensions_) {
            total *= dim;
        }
        return total;
    }
    
    std::string toString() const override {
        std::string result = "tensor<";
        for (size_t i = 0; i < dimensions_.size(); ++i) {
            if (i > 0) result += "x";
            result += std::to_string(dimensions_[i]);
        }
        result += "x" + elementType_->toString() + ">";
        return result;
    }
    
    bool isTensor() const override { return true; }
};

} // namespace atomlir