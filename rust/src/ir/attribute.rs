//! Attribute system for compile-time data

use std::fmt;

/// Compile-time constant data attached to operations
#[derive(Debug, Clone, PartialEq)]
pub enum Attribute {
    /// Integer attribute for compile-time integer constants
    Integer(IntegerAttr),
    /// Float attribute for compile-time floating-point constants
    Float(FloatAttr),
    /// String attribute for string literals and identifiers
    String(StringAttr),
    /// Array attribute containing a list of other attributes
    Array(ArrayAttr),
}

impl Attribute {
    /// Check if this is an integer attribute
    pub fn is_integer(&self) -> bool {
        matches!(self, Attribute::Integer(_))
    }
    
    /// Check if this is a float attribute
    pub fn is_float(&self) -> bool {
        matches!(self, Attribute::Float(_))
    }
    
    /// Check if this is a string attribute
    pub fn is_string(&self) -> bool {
        matches!(self, Attribute::String(_))
    }
    
    /// Check if this is an array attribute
    pub fn is_array(&self) -> bool {
        matches!(self, Attribute::Array(_))
    }
    
    /// Create an integer attribute
    pub fn integer(value: i64) -> Self {
        Attribute::Integer(IntegerAttr::new(value))
    }
    
    /// Create a float attribute
    pub fn float(value: f64) -> Self {
        Attribute::Float(FloatAttr::new(value))
    }
    
    /// Create a string attribute
    pub fn string(value: String) -> Self {
        Attribute::String(StringAttr::new(value))
    }
    
    /// Create an array attribute
    pub fn array(values: Vec<Attribute>) -> Self {
        Attribute::Array(ArrayAttr::new(values))
    }
}

impl fmt::Display for Attribute {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Attribute::Integer(attr) => write!(f, "{}", attr),
            Attribute::Float(attr) => write!(f, "{}", attr),
            Attribute::String(attr) => write!(f, "{}", attr),
            Attribute::Array(attr) => write!(f, "{}", attr),
        }
    }
}

/// Integer attribute for compile-time integer constants
#[derive(Debug, Clone, PartialEq)]
pub struct IntegerAttr {
    value: i64,
}

impl IntegerAttr {
    /// Create a new integer attribute
    pub fn new(value: i64) -> Self {
        Self { value }
    }
    
    /// Get the integer value
    pub fn value(&self) -> i64 {
        self.value
    }
}

impl fmt::Display for IntegerAttr {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{}", self.value)
    }
}

/// Float attribute for compile-time floating-point constants
#[derive(Debug, Clone, PartialEq)]
pub struct FloatAttr {
    value: f64,
}

impl FloatAttr {
    /// Create a new float attribute
    pub fn new(value: f64) -> Self {
        Self { value }
    }
    
    /// Get the float value
    pub fn value(&self) -> f64 {
        self.value
    }
}

impl fmt::Display for FloatAttr {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "{}", self.value)
    }
}

/// String attribute for string literals and identifiers
#[derive(Debug, Clone, PartialEq)]
pub struct StringAttr {
    value: String,
}

impl StringAttr {
    /// Create a new string attribute
    pub fn new(value: String) -> Self {
        Self { value }
    }
    
    /// Get the string value
    pub fn value(&self) -> &str {
        &self.value
    }
}

impl fmt::Display for StringAttr {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "\"{}\"", self.value)
    }
}

/// Array attribute containing a list of other attributes
#[derive(Debug, Clone, PartialEq)]
pub struct ArrayAttr {
    values: Vec<Attribute>,
}

impl ArrayAttr {
    /// Create a new array attribute
    pub fn new(values: Vec<Attribute>) -> Self {
        Self { values }
    }
    
    /// Get the array values
    pub fn values(&self) -> &[Attribute] {
        &self.values
    }
    
    /// Get the number of elements in the array
    pub fn len(&self) -> usize {
        self.values.len()
    }
    
    /// Check if the array is empty
    pub fn is_empty(&self) -> bool {
        self.values.is_empty()
    }
    
    /// Get an element by index
    pub fn get(&self, index: usize) -> Option<&Attribute> {
        self.values.get(index)
    }
}

impl fmt::Display for ArrayAttr {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(f, "[")?;
        for (i, value) in self.values.iter().enumerate() {
            if i > 0 {
                write!(f, ", ")?;
            }
            write!(f, "{}", value)?;
        }
        write!(f, "]")
    }
}