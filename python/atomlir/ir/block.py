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

from typing import List, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .operation import Operation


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
    """
    
    def __init__(self, label: Optional[str] = None):
        """
        Initialize a new empty Block.
        
        Args:
            label: Optional human-readable label for this block
                  (e.g., "entry", "loop_header", "exit")
        """
        # Human-readable label for this block (used in textual IR)
        self._label = label
        
        # Sequential list of operations in this block
        # Operations execute in the order they appear in this list
        self._operations: List['Operation'] = []
        
        # Parent function that contains this block
        # TODO: Will be set when Function is implemented
        self._parent_function = None
    
    def get_label(self) -> Optional[str]:
        """
        Get the human-readable label for this block.
        
        Returns:
            String label if set, None if this block has no label
        """
        return self._label
    
    def set_label(self, label: str) -> None:
        """
        Set the block label.
        
        Args:
            label: The new label for this block
        """
        self._label = label
    
    def get_num_operations(self) -> int:
        """
        Get the number of operations in this block.
        
        Returns:
            Integer count of operations currently in this block
        """
        return len(self._operations)
    
    def is_empty(self) -> bool:
        """
        Check if this block contains any operations.
        
        Returns:
            True if the block has no operations, False otherwise
        """
        return len(self._operations) == 0
    
    def get_operations(self) -> List['Operation']:
        """
        Get a copy of all operations in this block.
        
        Returns a new list containing all operations in execution order.
        Modifying the returned list will not affect the block's internal state.
        
        Returns:
            List of Operation objects in execution order
        """
        return self._operations.copy()
    
    def get_operation(self, index: int) -> Optional['Operation']:
        """
        Get an operation by index.
        
        Args:
            index: The index of the operation to retrieve
            
        Returns:
            The Operation at the given index, or None if index is out of bounds
        """
        if 0 <= index < len(self._operations):
            return self._operations[index]
        return None
    
    def append_operation(self, operation: 'Operation') -> 'Operation':
        """
        Add an operation to the end of this block.
        
        The operation will be executed after all currently existing
        operations in this block.
        
        Args:
            operation: The Operation to append to this block
            
        Returns:
            The operation that was added
        """
        if operation:
            operation.set_parent_block(self)
            self._operations.append(operation)
        return operation
    
    def insert_operation(self, index: int, operation: 'Operation') -> None:
        """
        Insert an operation at a specific position.
        
        Args:
            index: The position to insert at
            operation: The Operation to insert
        """
        if operation and 0 <= index <= len(self._operations):
            operation.set_parent_block(self)
            self._operations.insert(index, operation)
    
    def remove_operation(self, index: int) -> Optional['Operation']:
        """
        Remove an operation by index.
        
        Args:
            index: The index of the operation to remove
            
        Returns:
            The removed Operation, or None if index is out of bounds
        """
        if 0 <= index < len(self._operations):
            operation = self._operations.pop(index)
            operation.set_parent_block(None)
            return operation
        return None
    
    def get_parent_function(self):
        """
        Get the parent function.
        
        Returns:
            The Function that contains this block, or None if not set
        """
        return self._parent_function
    
    def set_parent_function(self, func) -> None:
        """
        Set the parent function (should only be called by Function).
        
        Args:
            func: The Function that contains this block
        """
        self._parent_function = func
    
    def verify(self) -> bool:
        """
        Verify the structural consistency of this block.
        
        Returns:
            True if the block is structurally valid, False otherwise
        """
        # Basic structural verification
        # TODO: Add more sophisticated verification in later tasks
        
        # Check that all operations have this block as their parent
        for operation in self._operations:
            if operation.get_parent_block() is not self:
                return False
            
            # Verify each operation
            if not operation.verify():
                return False
        
        return True
    
    def __str__(self) -> str:
        """
        Get a string representation of this block.
        
        Returns:
            String representation suitable for textual IR
        """
        lines = []
        
        # Print block label
        if self._label:
            lines.append(f"^{self._label}:")
        else:
            lines.append("^block:")
        
        # Print operations
        for operation in self._operations:
            lines.append(f"  {operation}")
        
        return "\n".join(lines)
    
    def __repr__(self) -> str:
        """
        Get a detailed string representation for debugging.
        
        Returns:
            String with full details about this block
        """
        return (f"Block(label={self._label!r}, "
                f"operations={len(self._operations)})")
    
    # Legacy property accessors for backward compatibility
    @property
    def block_label(self) -> Optional[str]:
        """Legacy property accessor for label"""
        return self.get_label()
    
    @property
    def operation_count(self) -> int:
        """Legacy property accessor for operation count"""
        return self.get_num_operations()
    
    @staticmethod
    def create(label: Optional[str] = None) -> 'Block':
        """
        Create a new empty block.
        
        Args:
            label: Optional label for the block
            
        Returns:
            A new Block instance
        """
        return Block(label)