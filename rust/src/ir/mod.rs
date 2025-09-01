//! Core IR data structures and abstractions

pub mod module;
pub mod operation;
pub mod block;
pub mod value;
pub mod types;
pub mod attribute;

pub use module::*;
pub use operation::*;
pub use block::*;
pub use value::*;
pub use types::*;
pub use attribute::*;