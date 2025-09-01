"""
AtomIR Operation - The Fundamental Unit of Computation

This module defines the Operation class, which represents individual instructions
or computations in the AtomIR intermediate representation. Operations are the
building blocks of all IR programs and encapsulate everything from simple
arithmetic to complex domain-specific computations.

Every Operation has:
- An opcode that identifies what computation it performs
- Input operands (SSA values it consumes)
- Output results (SSA values it produces)
- Attributes (compile-time constant parameters)
- A parent block that contains it

Operations follow SSA (Static Single Assignment) form, meaning each value
is defined exactly once and used zero or more times.
"""

from typing import List, Dict, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .value import Value
    from .attribute import Attribute
    from .types import Type
    from .block import Block


class Operation:
    """
    The fundamental unit of computation in AtomIR.
    
    An Operation represents a single instruction or computation step in the IR.
    It encapsulates all the information needed to understand and execute
    that computation, including its inputs, outputs, and behavior.
    
    Key concepts:
    - Opcode: Identifies what this operation does (e.g., "arith.add", "func.call")
    - Operands: The SSA values this operation reads as input
    - Results: The SSA values this operation produces as output
    - Attributes: Compile-time constant data (e.g., immediate values, type info)
    - Parent Block: The basic block that contains this operation
    
    Example operations:
        %result = arith.add %lhs, %rhs : i32
        %ptr = memref.load %buffer[%index] : memref<10xi32>
        func.return %value : f32
    """
    
    def __init__(self, opcode: str):
        """
        Initialize a new Operation.
        
        Args:
            opcode: The operation name/opcode (e.g., "arith.add", "func.return")
        """
        # The name/opcode that identifies what this operation does
        self._opcode = opcode
        
        # Input SSA values this operation reads
        self._operands: List['Value'] = []
        
        # Output SSA values this operation produces
        self._results: List['Value'] = []
        
        # Compile-time constant data attached to this operation
        self._attributes: Dict[str, 'Attribute'] = {}
        
        # The basic block that contains this operation
        self._parent_block: Optional['Block'] = None
    
    def get_opcode(self) -> str:
        """
        Get the opcode/name of this operation.
        
        Returns:
            String identifying what computation this operation performs
        """
        return self._opcode
    
    def get_operands(self) -> List['Value']:
        """
        Get the operands (input values) of this operation.
        
        Returns:
            List of Value objects that this operation reads
        """
        return self._operands.copy()
    
    def get_results(self) -> List['Value']:
        """
        Get the results (output values) of this operation.
        
        Returns:
            List of Value objects that this operation produces
        """
        return self._results.copy()
    
    def get_num_operands(self) -> int:
        """Get the number of operands"""
        return len(self._operands)
    
    def get_num_results(self) -> int:
        """Get the number of results"""
        return len(self._results)
    
    def get_operand(self, index: int) -> Optional['Value']:
        """
        Get an operand by index.
        
        Args:
            index: The index of the operand to retrieve
            
        Returns:
            The Value at the given index, or None if index is out of bounds
        """
        if 0 <= index < len(self._operands):
            return self._operands[index]
        return None
    
    def get_result(self, index: int) -> Optional['Value']:
        """
        Get a result by index.
        
        Args:
            index: The index of the result to retrieve
            
        Returns:
            The Value at the given index, or None if index is out of bounds
        """
        if 0 <= index < len(self._results):
            return self._results[index]
        return None
    
    def add_operand(self, operand: 'Value') -> None:
        """
        Add an operand to this operation.
        
        Args:
            operand: The Value to add as an operand
        """
        if operand:
            self._operands.append(operand)
            operand.add_user(self)
    
    def add_result(self, result_type: 'Type', ssa_name: str = "") -> 'Value':
        """
        Add a result to this operation.
        
        Args:
            result_type: The type of the result value
            ssa_name: Optional SSA name for the result
            
        Returns:
            The newly created result Value
        """
        from .value import Value
        
        result = Value(result_type, ssa_name if ssa_name else None)
        result.set_defining_operation(self)
        self._results.append(result)
        return result
    
    def replace_operand(self, old_value: 'Value', new_value: 'Value') -> None:
        """
        Replace an operand with a new value.
        
        Args:
            old_value: The value to replace
            new_value: The new value to use instead
        """
        for i, operand in enumerate(self._operands):
            if operand is old_value:
                # Remove this operation as a user of the old value
                old_value.remove_user(self)
                
                # Update to the new value
                self._operands[i] = new_value
                
                # Add this operation as a user of the new value
                if new_value:
                    new_value.add_user(self)
    
    def get_attributes(self) -> Dict[str, 'Attribute']:
        """
        Get all attributes.
        
        Returns:
            Dictionary mapping attribute names to Attribute objects
        """
        return self._attributes.copy()
    
    def get_attribute(self, name: str) -> Optional['Attribute']:
        """
        Get an attribute by name.
        
        Args:
            name: The name of the attribute to retrieve
            
        Returns:
            The Attribute object, or None if not found
        """
        return self._attributes.get(name)
    
    def set_attribute(self, name: str, attr: 'Attribute') -> None:
        """
        Set an attribute.
        
        Args:
            name: The name of the attribute
            attr: The Attribute object to set
        """
        self._attributes[name] = attr
    
    def has_attribute(self, name: str) -> bool:
        """
        Check if an attribute exists.
        
        Args:
            name: The name of the attribute to check
            
        Returns:
            True if the attribute exists, False otherwise
        """
        return name in self._attributes
    
    def get_parent_block(self) -> Optional['Block']:
        """
        Get the parent block.
        
        Returns:
            The Block that contains this operation, or None if not set
        """
        return self._parent_block
    
    def set_parent_block(self, block: Optional['Block']) -> None:
        """
        Set the parent block (should only be called by Block).
        
        Args:
            block: The Block that contains this operation
        """
        self._parent_block = block
    
    def verify(self) -> bool:
        """
        Verify the structural consistency of this operation.
        
        Returns:
            True if the operation is structurally valid, False otherwise
        """
        # Basic structural verification
        # TODO: Add more sophisticated verification in later tasks
        
        # Check that all operands are valid
        for operand in self._operands:
            if operand is None:
                return False
        
        # Check that all results have this operation as their defining op
        for result in self._results:
            if result.get_defining_operation() is not self:
                return False
        
        return True
    
    def __str__(self) -> str:
        """
        Get a string representation of this operation.
        
        Returns:
            String representation suitable for textual IR
        """
        parts = []
        
        # Print results
        if self._results:
            result_strs = [str(result) for result in self._results]
            parts.append(", ".join(result_strs) + " = ")
        
        # Print opcode
        parts.append(self._opcode)
        
        # Print operands
        if self._operands:
            operand_strs = [str(operand) for operand in self._operands]
            parts.append(" " + ", ".join(operand_strs))
        
        # Print attributes
        if self._attributes:
            attr_strs = [f"{name} = {attr}" for name, attr in self._attributes.items()]
            parts.append(" {" + ", ".join(attr_strs) + "}")
        
        return "".join(parts)
    
    def __repr__(self) -> str:
        """
        Get a detailed string representation for debugging.
        
        Returns:
            String with full details about this operation
        """
        return (f"Operation(opcode='{self._opcode}', "
                f"operands={len(self._operands)}, "
                f"results={len(self._results)}, "
                f"attributes={len(self._attributes)})")
    
    # Legacy property accessors for backward compatibility
    @property
    def operation_name(self) -> str:
        """Legacy property accessor for opcode"""
        return self.get_opcode()
    
    @staticmethod
    def create(opcode: str) -> 'Operation':
        """
        Create a new operation with the given opcode.
        
        Args:
            opcode: The operation name/opcode
            
        Returns:
            A new Operation instance
        """
        return Operation(opcode)