"""Type system for IR values"""

from abc import ABC, abstractmethod


class Type(ABC):
    """Base type abstraction"""
    
    @abstractmethod
    def __str__(self) -> str:
        pass


class IntegerType(Type):
    """Integer type"""
    
    def __init__(self, width: int):
        self.width = width
    
    def __str__(self) -> str:
        return f"i{self.width}"


class FloatType(Type):
    """Floating-point type"""
    
    def __init__(self, width: int):
        self.width = width
    
    def __str__(self) -> str:
        return f"f{self.width}"


class TensorType(Type):
    """Tensor type"""
    
    def __init__(self, dimensions, element_type: Type):
        self.dimensions = dimensions
        self.element_type = element_type
    
    def __str__(self) -> str:
        dims = "x".join(str(d) for d in self.dimensions)
        return f"tensor<{dims}x{self.element_type}>"