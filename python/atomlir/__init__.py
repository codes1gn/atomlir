"""
AtomIR - A minimalist intermediate representation framework

This package provides a complete IR infrastructure with parsing, printing,
transformation passes, and built-in dialects for educational compiler development.
"""

from .ir import *
from .parser import *
from .printer import *
from .pass_ import *

__version__ = "1.0.0"
__author__ = "AtomIR Contributors"