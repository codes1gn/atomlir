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
    
    Note:
        This is currently a placeholder implementation. The full Value
        class will be implemented in task 2 when we build the core IR
        data structures.
    """
    
    def __init__(self, value_type: Optional['Type'] = None, ssa_name: Optional[str] = None):
        """
        Initialize a new SSA Value.
        
        Args:
            value_type: The data type of this value (e.g., IntegerType, FloatType)
            ssa_name: Optional SSA name for this value (e.g., "%0", "%result")
        """
        # The data type of this value (will be implemented in types.py)
        self._value_type = value_type
        
        # The SSA name used in textual IR (e.g., "%0", "%arg0", "%result")
        self._ssa_name = ssa_name
        
        # The operation that defines/produces this value
        # In SSA form, every value has exactly one definition
        self._defining_operation: Optional['Operation'] = None
        
        # Set of operations that use this value as input
        # This enables efficient def-use chain traversal
        self._using_operations: Set['Operation'] = set()
        
        # TODO: In task 2, we'll add:
        # - Full type system integration
        # - Use-def chain manipulation methods
        # - SSA name generation and management
        # - Value replacement and RAUW (Replace All Uses With)
        # - Type checking and validation
    
    @property
    def value_type(self) -> Optional['Type']:
        """
        Get the data type of this value.
        
        Returns:
            Type object representing the data type, or None if not set
        """
        return self._value_type
    
    @property
    def ssa_name(self) -> Optional[str]:
        """
        Get the SSA name of this value as it appears in textual IR.
        
        Returns:
            String SSA name (e.g., "%0", "%result") or None if not set
        """
        return self._ssa_name
    
    @property
    def defining_operation(self) -> Optional['Operation']:
        """
        Get the operation that defines/produces this value.
        
        In SSA form, every value has exactly one defining operation.
        
        Returns:
            Operation that produces this value, or None if not set
        """
        return self._defining_operation
    
    @property
    def use_count(self) -> int:
        """
        Get the number of operations that use this value.
        
        Returns:
            Integer count of operations that consume this value
        """
        return len(self._using_operations)
    
    @property
    def has_no_uses(self) -> bool:
        """
        Check if this value is unused (dead).
        
        Values with no uses are candidates for dead code elimination.
        
        Returns:
            True if no operations use this value, False otherwise
        """
        return len(self._using_operations) == 0
    
    @property
    def has_single_use(self) -> bool:
        """
        Check if this value has exactly one use.
        
        Single-use values enable certain optimizations like inlining.
        
        Returns:
            True if exactly one operation uses this value, False otherwise
        """
        return len(self._using_operations) == 1
    
    def get_using_operations(self) -> List['Operation']:
        """
        Get all operations that use this value as input.
        
        Returns:
            List of Operation objects that consume this value
        """
        return list(self._using_operations)
    
    def __str__(self) -> str:
        """
        Get a human-readable string representation of this value.
        
        Returns:
            String suitable for debugging and logging
        """
        name_part = self._ssa_name if self._ssa_name else "unnamed"
        type_part = str(self._value_type) if self._value_type else "untyped"
        return f"Value({name_part} : {type_part})"
    
    def __repr__(self) -> str:
        """
        Get a detailed string representation for debugging.
        
        Returns:
            String with full details about this value
        """
        return (f"Value(ssa_name={self._ssa_name!r}, "
                f"type={self._value_type!r}, "
                f"uses={self.use_count})")