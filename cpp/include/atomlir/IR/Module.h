#pragma once

#include <memory>
#include <string>
#include <vector>
#include "Function.h"

namespace atomlir {

/// Top-level container for IR functions and global data
class Module {
public:
    Module() = default;
    ~Module() = default;

    // Non-copyable but movable
    Module(const Module&) = delete;
    Module& operator=(const Module&) = delete;
    Module(Module&&) = default;
    Module& operator=(Module&&) = default;

    /// Parse module from textual IR format
    static std::unique_ptr<Module> parse(const std::string& text);

    /// Print module to textual IR format
    std::string print() const;

    /// Verify module structure and semantics
    bool verify() const;

    /// Add function to module
    void addFunction(std::unique_ptr<Function> func);

    /// Get functions in module
    const std::vector<std::unique_ptr<Function>>& getFunctions() const { return functions_; }

private:
    std::vector<std::unique_ptr<Function>> functions_;
    std::vector<std::unique_ptr<GlobalValue>> globals_;
};

} // namespace atomlir