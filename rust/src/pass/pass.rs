//! Base pass trait and implementations

/// Base trait for all transformation passes
pub trait Pass {
    // TODO: Implement in later tasks
    fn name(&self) -> &str;
}