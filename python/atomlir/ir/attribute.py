"""Attribute system for compile-time data"""

from abc import ABC, abstractmethod
from typing import List


class Attribute(ABC):
    """Base class for compile-time constant data attached to operations"""
    
    @abstractmethod
    def __str__(self) -> str:
        """Get a string representation of this attribute"""
        pass
    
    def is_integer(self) -> bool:
        """Check if this is an integer attribute"""
        return False
    
    def is_float(self) -> bool:
        """Check if this is a float attribute"""
        return False
    
    def is_string(self) -> bool:
        """Check if this is a string attribute"""
        return False
    
    def is_array(self) -> bool:
        """Check if this is an array attribute"""
        return False
    
    @staticmethod
    def integer(value: int) -> 'IntegerAttr':
        """Create an integer attribute"""
        return IntegerAttr(value)
    
    @staticmethod
    def float(value: float) -> 'FloatAttr':
        """Create a float attribute"""
        return FloatAttr(value)
    
    @staticmethod
    def string(value: str) -> 'StringAttr':
        """Create a string attribute"""
        return StringAttr(value)
    
    @staticmethod
    def array(values: List['Attribute']) -> 'ArrayAttr':
        """Create an array attribute"""
        return ArrayAttr(values)


class IntegerAttr(Attribute):
    """Integer attribute for compile-time integer constants"""
    
    def __init__(self, value: int):
        """Create a new integer attribute"""
        self.value = value
    
    def get_value(self) -> int:
        """Get the integer value"""
        return self.value
    
    def __str__(self) -> str:
        return str(self.value)
    
    def is_integer(self) -> bool:
        return True
    
    def __eq__(self, other) -> bool:
        return isinstance(other, IntegerAttr) and self.value == other.value
    
    def __hash__(self) -> int:
        return hash(('integer_attr', self.value))


class FloatAttr(Attribute):
    """Float attribute for compile-time floating-point constants"""
    
    def __init__(self, value: float):
        """Create a new float attribute"""
        self.value = value
    
    def get_value(self) -> float:
        """Get the float value"""
        return self.value
    
    def __str__(self) -> str:
        return str(self.value)
    
    def is_float(self) -> bool:
        return True
    
    def __eq__(self, other) -> bool:
        return isinstance(other, FloatAttr) and self.value == other.value
    
    def __hash__(self) -> int:
        return hash(('float_attr', self.value))


class StringAttr(Attribute):
    """String attribute for string literals and identifiers"""
    
    def __init__(self, value: str):
        """Create a new string attribute"""
        self.value = value
    
    def get_value(self) -> str:
        """Get the string value"""
        return self.value
    
    def __str__(self) -> str:
        return f'"{self.value}"'
    
    def is_string(self) -> bool:
        return True
    
    def __eq__(self, other) -> bool:
        return isinstance(other, StringAttr) and self.value == other.value
    
    def __hash__(self) -> int:
        return hash(('string_attr', self.value))


class ArrayAttr(Attribute):
    """Array attribute containing a list of other attributes"""
    
    def __init__(self, values: List[Attribute]):
        """Create a new array attribute"""
        self.values = values
    
    def get_values(self) -> List[Attribute]:
        """Get the array values"""
        return self.values
    
    def __len__(self) -> int:
        """Get the number of elements in the array"""
        return len(self.values)
    
    def __getitem__(self, index: int) -> Attribute:
        """Get an element by index"""
        return self.values[index]
    
    def __str__(self) -> str:
        return "[" + ", ".join(str(v) for v in self.values) + "]"
    
    def is_array(self) -> bool:
        return True
    
    def __eq__(self, other) -> bool:
        return isinstance(other, ArrayAttr) and self.values == other.values
    
    def __hash__(self) -> int:
        return hash(('array_attr', tuple(self.values)))