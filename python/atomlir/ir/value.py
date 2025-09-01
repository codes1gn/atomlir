"""
AtomIR Value - SSA Values and Use-Def Chains

This module defines the Value class, which represents SSA (Static Single Assignment)
values in the AtomIR intermediate representation. Values are the fundamental way
that data flows through IR programs - they represent computed results that can
be used as inputs to other operations.

SSA form is a key property of AtomIR:
- Every value is defined exactly once (by one operation)
- Every value can be used zero or more times (by other operations)
- This creates a clear def-use relationship that enables powerful optimizations

Values carry type information and maintain use-def chains that track:
- Which operation defined this value (the "def")
- Which operations use this value as input (the "uses")

This information is crucial for many compiler analyses and transformations.
"""

from typing import List, Optional, Set, TYPE_CHECKING

if TYPE_CHECKING:
    from .operation import Operation
    from .types import Type


class Value:
    """
    An SSA value that represents data flowing through the IR.
    
    In SSA (Static Single Assignment) form, every value is defined exactly
    once and can be used multiple times. Values are the primary way that
    data flows between operations in the IR.
    
    Key concepts:
    - Definition: The operation that produces/defines this value
    - Uses: The set of operations that consume this value as input
    - Type: The data type of this value (e.g., i32, f64, tensor<4x4xf32>)
    - SSA Name: The textual identifier for this value (e.g., %0, %result)
    
    Example value usage:
        %input = arith.constant 42 : i32        // %input is defined here
        %doubled = arith.muli %input, 2 : i32   // %input is used here
        %result = arith.add %doubled, %input : i32  // %input used again
    
    The use-def chains enable powerful optimizations:
    - Dead code elimination (values with no uses)
    - Constant propagation (replacing uses with constant values)
    - Common subexpression elimination
    - And many others
    """
    
    def __init__(self, value_type: Optional['Type'] = None, ssa_name: Optional[str] = None):
        """
        Initialize a new SSA Value.
        
        Args:
            value_type: The data type of this value (e.g., IntegerType, FloatType)
            ssa_name: Optional SSA name for this value (e.g., "%0", "%result")
        """
        # The data type of this value
        self._value_type = value_type
        
        # The SSA name used in textual IR (e.g., "%0", "%arg0", "%result")
        self._ssa_name = ssa_name
        
        # The operation that defines/produces this value
        # In SSA form, every value has exactly one definition
        self._defining_operation: Optional['Operation'] = None
        
        # Set of operations that use this value as input
        # This enables efficient def-use chain traversal
        self._using_operations: Set['Operation'] = set()
    
    def get_type(self) -> Optional['Type']:
        """
        Get the data type of this value.
        
        Returns:
            Type object representing the data type, or None if not set
        """
        return self._value_type
    
    def set_type(self, value_type: 'Type') -> None:
        """
        Set the data type of this value.
        
        Args:
            value_type: The new type for this value
        """
        self._value_type = value_type
    
    def get_ssa_name(self) -> Optional[str]:
        """
        Get the SSA name of this value as it appears in textual IR.
        
        Returns:
            String SSA name (e.g., "%0", "%result") or None if not set
        """
        return self._ssa_name
    
    def set_ssa_name(self, name: str) -> None:
        """
        Set the SSA name of this value.
        
        Args:
            name: The new SSA name for this value
        """
        self._ssa_name = name
    
    def get_defining_operation(self) -> Optional['Operation']:
        """
        Get the operation that defines/produces this value.
        
        In SSA form, every value has exactly one defining operation.
        
        Returns:
            Operation that produces this value, or None if not set
        """
        return self._defining_operation
    
    def set_defining_operation(self, op: 'Operation') -> None:
        """
        Set the operation that defines this value.
        This should only be called by Operation when creating results.
        
        Args:
            op: The operation that defines this value
        """
        self._defining_operation = op
    
    def get_num_uses(self) -> int:
        """
        Get the number of operations that use this value.
        
        Returns:
            Integer count of operations that consume this value
        """
        return len(self._using_operations)
    
    def has_no_uses(self) -> bool:
        """
        Check if this value is unused (dead).
        
        Values with no uses are candidates for dead code elimination.
        
        Returns:
            True if no operations use this value, False otherwise
        """
        return len(self._using_operations) == 0
    
    def has_single_use(self) -> bool:
        """
        Check if this value has exactly one use.
        
        Single-use values enable certain optimizations like inlining.
        
        Returns:
            True if exactly one operation uses this value, False otherwise
        """
        return len(self._using_operations) == 1
    
    def get_users(self) -> List['Operation']:
        """
        Get all operations that use this value as input.
        
        Returns:
            List of Operation objects that consume this value
        """
        return list(self._using_operations)
    
    def add_user(self, user: 'Operation') -> None:
        """
        Add a user of this value.
        This should only be called by Operation when adding operands.
        
        Args:
            user: The operation that uses this value
        """
        self._using_operations.add(user)
    
    def remove_user(self, user: 'Operation') -> None:
        """
        Remove a user of this value.
        This should only be called by Operation when removing operands.
        
        Args:
            user: The operation to remove as a user
        """
        self._using_operations.discard(user)
    
    def replace_all_uses_with(self, new_value: 'Value') -> None:
        """
        Replace all uses of this value with another value.
        This is a fundamental SSA transformation operation.
        
        Args:
            new_value: The value to replace this value with
        """
        # Make a copy of users since we'll be modifying the set
        users_copy = list(self._using_operations)
        
        for user in users_copy:
            # Replace this value with new_value in the user operation
            user.replace_operand(self, new_value)
        
        # After replacement, this value should have no users
        self._using_operations.clear()
    
    def __str__(self) -> str:
        """
        Get a human-readable string representation of this value.
        
        Returns:
            String suitable for debugging and logging
        """
        name_part = self._ssa_name if self._ssa_name else "unnamed"
        type_part = str(self._value_type) if self._value_type else "untyped"
        return f"{name_part} : {type_part}"
    
    def __repr__(self) -> str:
        """
        Get a detailed string representation for debugging.
        
        Returns:
            String with full details about this value
        """
        return (f"Value(ssa_name={self._ssa_name!r}, "
                f"type={self._value_type!r}, "
                f"uses={self.get_num_uses()})")
    
    # Legacy property accessors for backward compatibility
    @property
    def value_type(self) -> Optional['Type']:
        """Legacy property accessor for value type"""
        return self.get_type()
    
    @property
    def ssa_name(self) -> Optional[str]:
        """Legacy property accessor for SSA name"""
        return self.get_ssa_name()
    
    @property
    def defining_operation(self) -> Optional['Operation']:
        """Legacy property accessor for defining operation"""
        return self.get_defining_operation()
    
    @property
    def use_count(self) -> int:
        """Legacy property accessor for use count"""
        return self.get_num_uses()