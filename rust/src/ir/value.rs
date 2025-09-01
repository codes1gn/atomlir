//! Value - SSA values with use-def chains

use super::types::Type;
use std::collections::HashSet;
use std::fmt;

/// Represents an SSA value in the IR
/// 
/// In SSA (Static Single Assignment) form, every value is defined exactly once
/// and can be used multiple times. Values are the primary way that data flows
/// between operations in the IR.
///
/// Key concepts:
/// - Definition: The operation that produces/defines this value
/// - Uses: The set of operations that consume this value as input  
/// - Type: The data type of this value (e.g., i32, f64, tensor<4x4xf32>)
/// - SSA Name: The textual identifier for this value (e.g., %0, %result)
#[derive(Debug)]
pub struct Value {
    /// The data type of this value
    value_type: Type,
    /// Optional SSA name for textual representation
    ssa_name: Option<String>,
    /// The operation that defines this value (will be set when we implement Operation)
    defining_op: Option<usize>, // Using ID instead of reference for now
    /// Operations that use this value (will be set when we implement Operation)
    users: HashSet<usize>, // Using IDs instead of references for now
}

impl Value {
    /// Create a new SSA value
    pub fn new(value_type: Type, ssa_name: Option<String>) -> Self {
        Self {
            value_type,
            ssa_name,
            defining_op: None,
            users: HashSet::new(),
        }
    }
    
    /// Get the data type of this value
    pub fn value_type(&self) -> &Type {
        &self.value_type
    }
    
    /// Get the SSA name of this value (e.g., "%0", "%result")
    pub fn ssa_name(&self) -> Option<&str> {
        self.ssa_name.as_deref()
    }
    
    /// Set the SSA name of this value
    pub fn set_ssa_name(&mut self, name: String) {
        self.ssa_name = Some(name);
    }
    
    /// Get the operation that defines this value
    pub fn defining_op(&self) -> Option<usize> {
        self.defining_op
    }
    
    /// Set the operation that defines this value
    /// This should only be called by Operation when creating results
    pub fn set_defining_op(&mut self, op_id: usize) {
        self.defining_op = Some(op_id);
    }
    
    /// Get the number of operations that use this value
    pub fn num_uses(&self) -> usize {
        self.users.len()
    }
    
    /// Check if this value has no uses (is dead)
    pub fn has_no_uses(&self) -> bool {
        self.users.is_empty()
    }
    
    /// Check if this value has exactly one use
    pub fn has_single_use(&self) -> bool {
        self.users.len() == 1
    }
    
    /// Get all operations that use this value
    pub fn users(&self) -> &HashSet<usize> {
        &self.users
    }
    
    /// Add a user of this value
    /// This should only be called by Operation when adding operands
    pub fn add_user(&mut self, user_id: usize) {
        self.users.insert(user_id);
    }
    
    /// Remove a user of this value
    /// This should only be called by Operation when removing operands
    pub fn remove_user(&mut self, user_id: usize) {
        self.users.remove(&user_id);
    }
    
    /// Replace all uses of this value with another value
    /// This is a fundamental SSA transformation operation
    /// Note: Full implementation will require Operation integration
    pub fn replace_all_uses_with(&mut self, _new_value: &mut Value) {
        // TODO: Implement when Operation is available
        // For now, just clear users
        self.users.clear();
    }
}

impl fmt::Display for Value {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        let name = self.ssa_name.as_deref().unwrap_or("unnamed");
        write!(f, "{} : {}", name, self.value_type)
    }
}