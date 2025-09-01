#pragma once

#include <memory>
#include <string>
#include <vector>

namespace atomlir {

/// Base class for compile-time constant data attached to operations
class Attribute {
public:
    virtual ~Attribute() = default;
    
    /// Get a string representation of this attribute
    virtual std::string toString() const = 0;
    
    /// Check if this is an integer attribute
    virtual bool isInteger() const { return false; }
    
    /// Check if this is a float attribute
    virtual bool isFloat() const { return false; }
    
    /// Check if this is a string attribute
    virtual bool isString() const { return false; }
    
    /// Check if this is an array attribute
    virtual bool isArray() const { return false; }
};

/// Integer attribute for compile-time integer constants
class IntegerAttr : public Attribute {
private:
    int64_t value_;

public:
    explicit IntegerAttr(int64_t value) : value_(value) {}
    
    int64_t getValue() const { return value_; }
    
    std::string toString() const override {
        return std::to_string(value_);
    }
    
    bool isInteger() const override { return true; }
};

/// Float attribute for compile-time floating-point constants
class FloatAttr : public Attribute {
private:
    double value_;

public:
    explicit FloatAttr(double value) : value_(value) {}
    
    double getValue() const { return value_; }
    
    std::string toString() const override {
        return std::to_string(value_);
    }
    
    bool isFloat() const override { return true; }
};

/// String attribute for string literals and identifiers
class StringAttr : public Attribute {
private:
    std::string value_;

public:
    explicit StringAttr(std::string value) : value_(std::move(value)) {}
    
    const std::string& getValue() const { return value_; }
    
    std::string toString() const override {
        return "\"" + value_ + "\"";
    }
    
    bool isString() const override { return true; }
};

/// Array attribute containing a list of other attributes
class ArrayAttr : public Attribute {
private:
    std::vector<std::shared_ptr<Attribute>> values_;

public:
    explicit ArrayAttr(std::vector<std::shared_ptr<Attribute>> values)
        : values_(std::move(values)) {}
    
    const std::vector<std::shared_ptr<Attribute>>& getValues() const { return values_; }
    
    size_t size() const { return values_.size(); }
    
    std::shared_ptr<Attribute> operator[](size_t index) const {
        return values_[index];
    }
    
    std::string toString() const override {
        std::string result = "[";
        for (size_t i = 0; i < values_.size(); ++i) {
            if (i > 0) result += ", ";
            result += values_[i]->toString();
        }
        result += "]";
        return result;
    }
    
    bool isArray() const override { return true; }
};

} // namespace atomlir