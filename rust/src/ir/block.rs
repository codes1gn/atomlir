//! Block - sequence of operations

use super::operation::Operation;
use std::fmt;

/// A basic block containing a sequence of operations
/// 
/// A Block represents a maximal sequence of operations that execute
/// sequentially without any internal control flow. Once execution enters
/// a block, it will execute every operation in that block in order.
///
/// Blocks are fundamental to control flow analysis:
/// - Operations within a block execute sequentially
/// - No internal branches or jumps within a block
/// - Single entry point (first operation)
/// - Single exit point (last operation, typically a terminator)
#[derive(Debug)]
pub struct Block {
    /// Optional block label for textual representation
    label: Option<String>,
    /// Operations in execution order
    operations: Vec<Operation>,
    /// Parent function ID (will be set when Function is implemented)
    parent_function: Option<usize>,
}

impl Block {
    /// Create a new empty block
    pub fn new(label: Option<String>) -> Self {
        Self {
            label,
            operations: Vec::new(),
            parent_function: None,
        }
    }
    
    /// Get the block label
    pub fn label(&self) -> Option<&str> {
        self.label.as_deref()
    }
    
    /// Set the block label
    pub fn set_label(&mut self, label: String) {
        self.label = Some(label);
    }
    
    /// Get the number of operations in this block
    pub fn num_operations(&self) -> usize {
        self.operations.len()
    }
    
    /// Check if this block is empty
    pub fn is_empty(&self) -> bool {
        self.operations.is_empty()
    }
    
    /// Get all operations in this block
    pub fn operations(&self) -> &[Operation] {
        &self.operations
    }
    
    /// Get an operation by index
    pub fn operation(&self, index: usize) -> Option<&Operation> {
        self.operations.get(index)
    }
    
    /// Get a mutable reference to an operation by index
    pub fn operation_mut(&mut self, index: usize) -> Option<&mut Operation> {
        self.operations.get_mut(index)
    }
    
    /// Add an operation to the end of this block
    pub fn append_operation(&mut self, mut op: Operation) -> &Operation {
        // TODO: Set parent block ID when we have proper ID management
        self.operations.push(op);
        self.operations.last().unwrap()
    }
    
    /// Insert an operation at a specific position
    pub fn insert_operation(&mut self, index: usize, mut op: Operation) {
        if index <= self.operations.len() {
            // TODO: Set parent block ID when we have proper ID management
            self.operations.insert(index, op);
        }
    }
    
    /// Remove an operation by index
    pub fn remove_operation(&mut self, index: usize) -> Option<Operation> {
        if index < self.operations.len() {
            let mut op = self.operations.remove(index);
            // TODO: Clear parent block ID when we have proper ID management
            Some(op)
        } else {
            None
        }
    }
    
    /// Get the parent function ID
    pub fn parent_function(&self) -> Option<usize> {
        self.parent_function
    }
    
    /// Set the parent function ID (should only be called by Function)
    pub fn set_parent_function(&mut self, func_id: Option<usize>) {
        self.parent_function = func_id;
    }
    
    /// Verify the structural consistency of this block
    pub fn verify(&self) -> bool {
        // Basic structural verification
        // TODO: Add more sophisticated verification in later tasks
        
        // Verify each operation
        for op in &self.operations {
            if !op.verify() {
                return false;
            }
        }
        
        true
    }
}

impl fmt::Display for Block {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        // Print block label
        if let Some(label) = &self.label {
            writeln!(f, "^{}:", label)?;
        } else {
            writeln!(f, "^block:")?;
        }
        
        // Print operations
        for op in &self.operations {
            writeln!(f, "  {}", op)?;
        }
        
        Ok(())
    }
}