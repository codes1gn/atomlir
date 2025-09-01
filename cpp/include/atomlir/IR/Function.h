#pragma once

#include <string>

namespace atomlir {

/// Function representation in IR
class Function {
public:
    Function() = default;
    ~Function() = default;

    // Non-copyable but movable
    Function(const Function&) = delete;
    Function& operator=(const Function&) = delete;
    Function(Function&&) = default;
    Function& operator=(Function&&) = default;

    // TODO: Implement in later tasks
};

/// Global value representation
class GlobalValue {
public:
    GlobalValue() = default;
    ~GlobalValue() = default;

    // Non-copyable but movable
    GlobalValue(const GlobalValue&) = delete;
    GlobalValue& operator=(const GlobalValue&) = delete;
    GlobalValue(GlobalValue&&) = default;
    GlobalValue& operator=(GlobalValue&&) = default;

    // TODO: Implement in later tasks
};

} // namespace atomlir