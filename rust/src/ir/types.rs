//! Type system for IR values

use std::fmt;

/// Base type abstraction for all IR values
#[derive(Debug, Clone, PartialEq)]
pub enum Type {
    /// Integer type with specified bit width
    Integer(IntegerType),
    /// Floating-point type with specified bit width  
    Float(FloatType),
    /// Multi-dimensional tensor type
    Tensor(TensorType),
}

impl Type {
    /// Check if this is an integer type
    pub fn is_integer(&self) -> bool {
        matches!(self, Type::Integer(_))
    }
    
    /// Check if this is a float type
    pub fn is_float(&self) -> bool {
        matches!(self, Type::Float(_))
    }
    
    /// Check if this is a tensor type
    pub fn is_tensor(&self) -> bool {
        matches!(self, Type::Tensor(_))
    }
    
    /// Create a 32-bit integer type
    pub fn i32() -> Self {
        Type::Integer(IntegerType::new(32))
    }
    
    /// Create a 64-bit integer type
    pub fn i64() -> Self {
        Type::Integer(IntegerType::new(64))
    }
    
    /// Create a 32-bit float type
    pub fn f32() -> Self {
        Type::Float(FloatType::new(32))
    }
    
    /// Create a 64-bit float type
    pub fn f64() -> Self {
        Type::Float(FloatType::new(64))
    }
}

impl fmt::Display for Type {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Type::Integer(int_type) => write!(f, "{}", int_type),
            Type::Float(float_type) => write!(f, "{}", float_type),
            Type::Tensor(tensor_type) => write!(f, "{}", tensor_type),
        }
    }
}

/// Integer type (i8, i16, i32, i64, etc.)
#[derive(Debug, Clone, PartialEq)]
pub struct IntegerType {
    width: u32,
}

impl IntegerType {
    /// Create a new integer type with the specified bit width
    pub fn new(width: u32) -> Self {
        Self { width }
    }
    
    /// Get the bit width of this integer type
    pub fn width(&self) -> u32 {
        self.width
    }
}

impl fmt::Display for IntegerType {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "i{}", self.width)
    }
}

/// Floating-point type (f16, f32, f64, etc.)
#[derive(Debug, Clone, PartialEq)]
pub struct FloatType {
    width: u32,
}

impl FloatType {
    /// Create a new float type with the specified bit width
    pub fn new(width: u32) -> Self {
        Self { width }
    }
    
    /// Get the bit width of this float type
    pub fn width(&self) -> u32 {
        self.width
    }
}

impl fmt::Display for FloatType {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "f{}", self.width)
    }
}

/// Multi-dimensional tensor type
#[derive(Debug, Clone, PartialEq)]
pub struct TensorType {
    dimensions: Vec<i64>,
    element_type: Box<Type>,
}

impl TensorType {
    /// Create a new tensor type with the specified dimensions and element type
    pub fn new(dimensions: Vec<i64>, element_type: Type) -> Self {
        Self {
            dimensions,
            element_type: Box::new(element_type),
        }
    }
    
    /// Get the dimensions of this tensor
    pub fn dimensions(&self) -> &[i64] {
        &self.dimensions
    }
    
    /// Get the element type of this tensor
    pub fn element_type(&self) -> &Type {
        &self.element_type
    }
    
    /// Get the rank (number of dimensions) of this tensor
    pub fn rank(&self) -> usize {
        self.dimensions.len()
    }
    
    /// Get the total number of elements in this tensor
    pub fn num_elements(&self) -> i64 {
        self.dimensions.iter().product()
    }
}

impl fmt::Display for TensorType {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "tensor<")?;
        for (i, dim) in self.dimensions.iter().enumerate() {
            if i > 0 {
                write!(f, "x")?;
            }
            write!(f, "{}", dim)?;
        }
        write!(f, "x{}>", self.element_type)
    }
}