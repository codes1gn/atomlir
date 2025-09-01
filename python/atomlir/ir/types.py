"""Type system for IR values"""

from abc import ABC, abstractmethod
from typing import List


class Type(ABC):
    """Base type abstraction for all IR values"""
    
    @abstractmethod
    def __str__(self) -> str:
        """Get a string representation of this type"""
        pass
    
    def is_integer(self) -> bool:
        """Check if this is an integer type"""
        return False
    
    def is_float(self) -> bool:
        """Check if this is a float type"""
        return False
    
    def is_tensor(self) -> bool:
        """Check if this is a tensor type"""
        return False
    
    @staticmethod
    def i32() -> 'IntegerType':
        """Create a 32-bit integer type"""
        return IntegerType(32)
    
    @staticmethod
    def i64() -> 'IntegerType':
        """Create a 64-bit integer type"""
        return IntegerType(64)
    
    @staticmethod
    def f32() -> 'FloatType':
        """Create a 32-bit float type"""
        return FloatType(32)
    
    @staticmethod
    def f64() -> 'FloatType':
        """Create a 64-bit float type"""
        return FloatType(64)


class IntegerType(Type):
    """Integer type (i8, i16, i32, i64, etc.)"""
    
    def __init__(self, width: int):
        """Create a new integer type with the specified bit width"""
        self.width = width
    
    def get_width(self) -> int:
        """Get the bit width of this integer type"""
        return self.width
    
    def __str__(self) -> str:
        return f"i{self.width}"
    
    def is_integer(self) -> bool:
        return True
    
    def __eq__(self, other) -> bool:
        return isinstance(other, IntegerType) and self.width == other.width
    
    def __hash__(self) -> int:
        return hash(('integer', self.width))


class FloatType(Type):
    """Floating-point type (f16, f32, f64, etc.)"""
    
    def __init__(self, width: int):
        """Create a new float type with the specified bit width"""
        self.width = width
    
    def get_width(self) -> int:
        """Get the bit width of this float type"""
        return self.width
    
    def __str__(self) -> str:
        return f"f{self.width}"
    
    def is_float(self) -> bool:
        return True
    
    def __eq__(self, other) -> bool:
        return isinstance(other, FloatType) and self.width == other.width
    
    def __hash__(self) -> int:
        return hash(('float', self.width))


class TensorType(Type):
    """Multi-dimensional tensor type"""
    
    def __init__(self, dimensions: List[int], element_type: Type):
        """Create a new tensor type with the specified dimensions and element type"""
        self.dimensions = dimensions
        self.element_type = element_type
    
    def get_dimensions(self) -> List[int]:
        """Get the dimensions of this tensor"""
        return self.dimensions
    
    def get_element_type(self) -> Type:
        """Get the element type of this tensor"""
        return self.element_type
    
    def get_rank(self) -> int:
        """Get the rank (number of dimensions) of this tensor"""
        return len(self.dimensions)
    
    def get_num_elements(self) -> int:
        """Get the total number of elements in this tensor"""
        result = 1
        for dim in self.dimensions:
            result *= dim
        return result
    
    def __str__(self) -> str:
        dims = "x".join(str(d) for d in self.dimensions)
        return f"tensor<{dims}x{self.element_type}>"
    
    def is_tensor(self) -> bool:
        return True
    
    def __eq__(self, other) -> bool:
        return (isinstance(other, TensorType) and 
                self.dimensions == other.dimensions and 
                self.element_type == other.element_type)
    
    def __hash__(self) -> int:
        return hash(('tensor', tuple(self.dimensions), self.element_type))