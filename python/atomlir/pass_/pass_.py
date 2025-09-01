"""Base pass class and implementations"""

from abc import ABC, abstractmethod


class Pass(ABC):
    """Base class for all transformation passes"""
    
    @abstractmethod
    def name(self) -> str:
        """Get pass name"""
        pass
    
    @abstractmethod
    def run(self, module) -> bool:
        """Run pass on module, return True if modified"""
        pass