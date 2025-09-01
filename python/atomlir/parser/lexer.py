"""Lexical analysis for IR text format"""


class Lexer:
    """Lexer for tokenizing IR text"""
    
    def __init__(self, text: str):
        self.text = text
        # TODO: Implement in later tasks