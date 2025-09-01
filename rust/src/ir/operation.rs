//! Operation - base IR instruction abstraction

use super::types::Type;
use super::attribute::Attribute;
use super::value::Value;
use std::collections::HashMap;
use std::fmt;

/// Base abstraction for all IR operations
/// 
/// An Operation represents a single instruction or computation in the IR.
/// It encapsulates the opcode, operands, results, and attributes needed
/// to understand and execute that computation.
///
/// Operations follow SSA form:
/// - Each operation can produce zero or more result values
/// - Each operation consumes zero or more operand values  
/// - Values are defined exactly once and used zero or more times
#[derive(Debug)]
pub struct Operation {
    /// Operation name/opcode (e.g., "arith.add")
    opcode: String,
    /// Input SSA values (operands)
    operands: Vec<usize>, // Using IDs instead of references for now
    /// Output SSA values (results)
    results: Vec<Value>,
    /// Compile-time constant data
    attributes: HashMap<String, Attribute>,
    /// Parent block ID (will be set when Block is implemented)
    parent_block: Option<usize>,
}

impl Operation {
    /// Create a new operation with the given opcode
    pub fn new(opcode: String) -> Self {
        Self {
            opcode,
            operands: Vec::new(),
            results: Vec::new(),
            attributes: HashMap::new(),
            parent_block: None,
        }
    }
    
    /// Get the opcode/name of this operation
    pub fn opcode(&self) -> &str {
        &self.opcode
    }
    
    /// Get the operands (input values) of this operation
    pub fn operands(&self) -> &[usize] {
        &self.operands
    }
    
    /// Get the results (output values) of this operation
    pub fn results(&self) -> &[Value] {
        &self.results
    }
    
    /// Get the number of operands
    pub fn num_operands(&self) -> usize {
        self.operands.len()
    }
    
    /// Get the number of results
    pub fn num_results(&self) -> usize {
        self.results.len()
    }
    
    /// Get an operand by index
    pub fn operand(&self, index: usize) -> Option<usize> {
        self.operands.get(index).copied()
    }
    
    /// Get a result by index
    pub fn result(&self, index: usize) -> Option<&Value> {
        self.results.get(index)
    }
    
    /// Add an operand to this operation
    pub fn add_operand(&mut self, operand_id: usize) {
        self.operands.push(operand_id);
    }
    
    /// Add a result to this operation
    pub fn add_result(&mut self, result_type: Type, ssa_name: Option<String>) -> &Value {
        let mut result = Value::new(result_type, ssa_name);
        // TODO: Set defining operation when we have proper ID management
        self.results.push(result);
        self.results.last().unwrap()
    }
    
    /// Replace an operand with a new value
    pub fn replace_operand(&mut self, old_value_id: usize, new_value_id: usize) {
        for operand in &mut self.operands {
            if *operand == old_value_id {
                *operand = new_value_id;
            }
        }
    }
    
    /// Get all attributes
    pub fn attributes(&self) -> &HashMap<String, Attribute> {
        &self.attributes
    }
    
    /// Get an attribute by name
    pub fn attribute(&self, name: &str) -> Option<&Attribute> {
        self.attributes.get(name)
    }
    
    /// Set an attribute
    pub fn set_attribute(&mut self, name: String, attr: Attribute) {
        self.attributes.insert(name, attr);
    }
    
    /// Check if an attribute exists
    pub fn has_attribute(&self, name: &str) -> bool {
        self.attributes.contains_key(name)
    }
    
    /// Get the parent block ID
    pub fn parent_block(&self) -> Option<usize> {
        self.parent_block
    }
    
    /// Set the parent block ID (should only be called by Block)
    pub fn set_parent_block(&mut self, block_id: Option<usize>) {
        self.parent_block = block_id;
    }
    
    /// Verify the structural consistency of this operation
    pub fn verify(&self) -> bool {
        // Basic structural verification
        // TODO: Add more sophisticated verification in later tasks
        
        // For now, just check that we have valid data structures
        true
    }
}

impl fmt::Display for Operation {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        // Print results
        if !self.results.is_empty() {
            for (i, result) in self.results.iter().enumerate() {
                if i > 0 {
                    write!(f, ", ")?;
                }
                write!(f, "{}", result)?;
            }
            write!(f, " = ")?;
        }
        
        // Print opcode
        write!(f, "{}", self.opcode)?;
        
        // Print operands (as IDs for now)
        if !self.operands.is_empty() {
            write!(f, " ")?;
            for (i, operand_id) in self.operands.iter().enumerate() {
                if i > 0 {
                    write!(f, ", ")?;
                }
                write!(f, "%{}", operand_id)?;
            }
        }
        
        // Print attributes
        if !self.attributes.is_empty() {
            write!(f, " {{")?;
            let mut first = true;
            for (name, attr) in &self.attributes {
                if !first {
                    write!(f, ", ")?;
                }
                write!(f, "{} = {}", name, attr)?;
                first = false;
            }
            write!(f, "}}")?;
        }
        
        Ok(())
    }
}