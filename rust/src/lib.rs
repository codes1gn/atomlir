//! AtomIR - A minimalist intermediate representation framework
//! 
//! This crate provides a complete IR infrastructure with parsing, printing,
//! transformation passes, and built-in dialects for educational compiler development.

pub mod ir;
pub mod parser;
pub mod printer;
pub mod pass;
pub mod dialects;

pub use ir::*;
pub use parser::*;
pub use printer::*;
pub use pass::*;