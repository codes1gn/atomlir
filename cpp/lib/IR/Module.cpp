#include "atomlir/IR/Module.h"
#include <iostream>

namespace atomlir {

std::unique_ptr<Module> Module::parse(const std::string& text) {
    // TODO: Implement parser
    (void)text;
    return std::make_unique<Module>();
}

std::string Module::print() const {
    // TODO: Implement printer
    return "// Empty module\n";
}

bool Module::verify() const {
    // TODO: Implement verification
    return true;
}

void Module::addFunction(std::unique_ptr<Function> func) {
    functions_.push_back(std::move(func));
}

} // namespace atomlir