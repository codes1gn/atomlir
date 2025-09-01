"""
AtomIR Block - A Sequence of Operations with Control Flow

This module defines the Block class, which represents a basic block in the
control flow graph. A Block is a sequence of operations that execute
sequentially without any internal control flow - once you enter a block,
you execute all its operations in order until you reach the end.

Blocks are fundamental to control flow analysis and optimization. They
provide the granularity at which many compiler analyses operate, since
within a block, execution is guaranteed to be sequential.

Key properties of blocks:
- Operations execute in sequential order
- No internal branches or jumps
- Single entry point (the first operation)
- Single exit point (the last operation, usually a terminator)
- May have predecessor and successor blocks in the control flow graph
"""

from typing import List, Optional, Iterator


class Block:
    """
    A basic block containing a sequence of operations.
    
    A Block represents a maximal sequence of operations that execute
    sequentially without any internal control flow. This is a fundamental
    concept in compiler design - once execution enters a block, it will
    execute every operation in that block in order.
    
    Blocks are connected by control flow edges to form a control flow graph:
    - Predecessor blocks can transfer control to this block
    - This block can transfer control to successor blocks
    - The last operation in a block is typically a "terminator" that
      determines which successor block(s) to execute next
    
    Example block structure:
        ^entry_block:
          %0 = arith.constant 42 : i32
          %1 = arith.add %arg0, %0 : i32
          %2 = arith.cmp slt, %1, %arg1 : i32
          cf.cond_br %2, ^true_block, ^false_block
    
    Note:
        This is currently a placeholder implementation. The full Block
        class will be implemented in task 2 when we build the core IR
        data structures.
    """
    
    def __init__(self, block_label: Optional[str] = None):
        """
        Initialize a new empty Block.
        
        Args:
            block_label: Optional human-readable label for this block
                        (e.g., "entry", "loop_header", "exit")
        """
        # Human-readable label for this block (used in textual IR)
        self._block_label = block_label
        
        # Sequential list of operations in this block
        # Operations execute in the order they appear in this list
        self._operation_sequence: List['Operation'] = []
        
        # TODO: In task 2, we'll add:
        # - List of block arguments (SSA values passed from predecessors)
        # - References to predecessor and successor blocks
        # - Parent function or region that contains this block
        # - Methods for inserting, removing, and reordering operations
        # - Terminator operation validation
    
    @property
    def block_label(self) -> Optional[str]:
        """
        Get the human-readable label for this block.
        
        Returns:
            String label if set, None if this block has no label
        """
        return self._block_label
    
    @property
    def operation_count(self) -> int:
        """
        Get the number of operations in this block.
        
        Returns:
            Integer count of operations currently in this block
        """
        return len(self._operation_sequence)
    
    @property
    def is_empty(self) -> bool:
        """
        Check if this block contains any operations.
        
        Returns:
            True if the block has no operations, False otherwise
        """
        return len(self._operation_sequence) == 0
    
    def append_operation(self, operation_to_add: 'Operation') -> None:
        """
        Add an operation to the end of this block.
        
        The operation will be executed after all currently existing
        operations in this block.
        
        Args:
            operation_to_add: The Operation to append to this block
        """
        self._operation_sequence.append(operation_to_add)
    
    def get_operations(self) -> List['Operation']:
        """
        Get a copy of all operations in this block.
        
        Returns a new list containing all operations in execution order.
        Modifying the returned list will not affect the block's internal state.
        
        Returns:
            List of Operation objects in execution order
        """
        return self._operation_sequence.copy()
    
    def __str__(self) -> str:
        """
        Get a human-readable string representation of this block.
        
        Returns:
            String suitable for debugging and logging
        """
        label_part = f"'{self._block_label}'" if self._block_label else "unlabeled"
        return f"Block({label_part}, {self.operation_count} operations)"
    
    def __repr__(self) -> str:
        """
        Get a detailed string representation for debugging.
        
        Returns:
            String with full details about this block
        """
        return f"Block(label={self._block_label!r}, operations={self.operation_count})"


# Forward declaration for Operation class
# This will be fully implemented in the operation.py module
class Operation:
    """Placeholder for Operation class - defined in operation.py"""
    pass