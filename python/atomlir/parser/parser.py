"""Recursive descent parser for IR"""


class Parser:
    """Parser for converting text to IR"""
    
    def __init__(self, text: str):
        self.text = text
        # TODO: Implement in later tasks