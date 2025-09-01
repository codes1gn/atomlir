//! Pass infrastructure for IR transformations

pub mod pass_manager;
pub mod pass;

pub use pass_manager::*;
pub use pass::*;