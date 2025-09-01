#include "atomlir/IR/Value.h"

namespace atomlir {

void Value::replaceAllUsesWith(Value* newValue) {
    // TODO: Full implementation will require Operation integration
    // For now, just clear users - this will be completed in task 2.2
    (void)newValue; // Suppress unused parameter warning
    users_.clear();
}

} // namespace atomlir