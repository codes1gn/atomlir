//! Type system for IR values

/// Base type abstraction
#[derive(Debug)]
pub enum Type {
    // TODO: Implement type hierarchy in later tasks
    Integer,
    Float,
    Tensor,
}