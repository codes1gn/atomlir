//! Attribute system for compile-time data

/// Compile-time constant data attached to operations
#[derive(Debug)]
pub enum Attribute {
    // TODO: Implement attribute types in later tasks
    Integer(i64),
    Float(f64),
    String(String),
}