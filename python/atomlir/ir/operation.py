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

from typing import List, Dict, Any, Optional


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
    
    Note:
        This is currently a placeholder implementation. The full Operation
        class will be implemented in task 2 when we build the core IR
        data structures.
    """
    
    def __init__(self, operation_name: str = "unknown"):
        """
        Initialize a new Operation.
        
        Args:
            operation_name: Human-readable name for this operation type
                          (e.g., "arith.add", "func.return")
        
        Note:
            This is a placeholder constructor. The full implementation
            will include operands, results, attributes, and more.
        """
        # The name/opcode that identifies what this operation does
        self._operation_name = operation_name
        
        # TODO: In task 2, we'll add:
        # - List of input operands (SSA values this operation reads)
        # - List of result values (SSA values this operation produces)  
        # - Dictionary of attributes (compile-time constant data)
        # - Reference to parent block
        # - Methods for verification, printing, and manipulation
    
    @property
    def operation_name(self) -> str:
        """
        Get the name/opcode of this operation.
        
        Returns:
            String identifying what computation this operation performs
        """
        return self._operation_name
    
    def __str__(self) -> str:
        """
        Get a human-readable string representation of this operation.
        
        Returns:
            String suitable for debugging and logging
        """
        return f"Operation({self._operation_name})"
    
    def __repr__(self) -> str:
        """
        Get a detailed string representation for debugging.
        
        Returns:
            String with full details about this operation
        """
        return f"Operation(name='{self._operation_name}')"