"""Attribute system for compile-time data"""

from abc import ABC, abstractmethod
from typing import Any, List


class Attribute(ABC):
    """Base class for compile-time constant data"""
    
    @abstractmethod
    def __str__(self) -> str:
        pass


class IntegerAttr(Attribute):
    """Integer attribute"""
    
    def __init__(self, value: int):
        self.value = value
    
    def __str__(self) -> str:
        return str(self.value)


class FloatAttr(Attribute):
    """Float attribute"""
    
    def __init__(self, value: float):
        self.value = value
    
    def __str__(self) -> str:
        return str(self.value)


class StringAttr(Attribute):
    """String attribute"""
    
    def __init__(self, value: str):
        self.value = value
    
    def __str__(self) -> str:
        return f'"{self.value}"'


class ArrayAttr(Attribute):
    """Array attribute"""
    
    def __init__(self, values: List[Attribute]):
        self.values = values
    
    def __str__(self) -> str:
        return "[" + ", ".join(str(v) for v in self.values) + "]"