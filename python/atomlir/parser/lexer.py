"""Lexical analysis for IR text format"""

from enum import Enum
from dataclasses import dataclass
from typing import Optional


class TokenType(Enum):
    """Token types for the AtomIR textual format"""
    # Literals and identifiers
    IDENTIFIER = "IDENTIFIER"       # @function_name, dialect.operation
    SSA_VALUE = "SSA_VALUE"         # %0, %arg0, %result
    INTEGER = "INTEGER"             # 42, -17
    FLOAT = "FLOAT"                 # 3.14, -2.5e10
    STRING = "STRING"               # "string literal"
    
    # Operators and punctuation
    EQUAL = "EQUAL"                 # =
    COLON = "COLON"                 # :
    COMMA = "COMMA"                 # ,
    ARROW = "ARROW"                 # ->
    LPAREN = "LPAREN"               # (
    RPAREN = "RPAREN"               # )
    LBRACE = "LBRACE"               # {
    RBRACE = "RBRACE"               # }
    LANGLE = "LANGLE"               # <
    RANGLE = "RANGLE"               # >
    
    # Keywords
    FUNC = "FUNC"                   # func
    RETURN = "RETURN"               # return
    INS = "INS"                     # ins
    OUTS = "OUTS"                   # outs
    
    # Special tokens
    NEWLINE = "NEWLINE"             # \n (significant for some parsing contexts)
    COMMENT = "COMMENT"             # // comment text
    EOF = "EOF"                     # End of file
    UNKNOWN = "UNKNOWN"             # Unknown/invalid token


@dataclass
class SourceLocation:
    """Source location information for error reporting"""
    line: int = 1
    column: int = 1
    offset: int = 0


@dataclass
class Token:
    """A token with its type, value, and source location"""
    token_type: TokenType
    value: str
    location: SourceLocation


class Lexer:
    """Lexer for tokenizing AtomIR textual format"""
    
    def __init__(self, input_text: str):
        self.input = input_text
        self.current_pos = 0
        self.current_line = 1
        self.current_column = 1
        self._peeked_token: Optional[Token] = None
    
    def next_token(self) -> Token:
        """Get the next token from the input"""
        # If we have a peeked token, return it and clear the cache
        if self._peeked_token is not None:
            token = self._peeked_token
            self._peeked_token = None
            return token
        
        self._skip_whitespace()
        
        if self._is_at_end():
            return Token(TokenType.EOF, "", self._current_location())
        
        token_start = self._current_location()
        c = self._current_char()
        
        # Handle single-character tokens
        if c == '=':
            self._advance()
            return Token(TokenType.EQUAL, "=", token_start)
        elif c == ':':
            self._advance()
            return Token(TokenType.COLON, ":", token_start)
        elif c == ',':
            self._advance()
            return Token(TokenType.COMMA, ",", token_start)
        elif c == '(':
            self._advance()
            return Token(TokenType.LPAREN, "(", token_start)
        elif c == ')':
            self._advance()
            return Token(TokenType.RPAREN, ")", token_start)
        elif c == '{':
            self._advance()
            return Token(TokenType.LBRACE, "{", token_start)
        elif c == '}':
            self._advance()
            return Token(TokenType.RBRACE, "}", token_start)
        elif c == '<':
            self._advance()
            return Token(TokenType.LANGLE, "<", token_start)
        elif c == '>':
            self._advance()
            return Token(TokenType.RANGLE, ">", token_start)
        elif c == '\n':
            self._advance()
            return Token(TokenType.NEWLINE, "\n", token_start)
        
        # Handle multi-character tokens
        if c == '-' and self._peek_char() == '>':
            self._advance()
            self._advance()
            return Token(TokenType.ARROW, "->", token_start)
        
        if c == '/' and self._peek_char() == '/':
            return self._read_comment()
        
        if c == '%':
            return self._read_ssa_value()
        
        if c == '@' or c.isalpha() or c == '_':
            return self._read_identifier()
        
        if c.isdigit() or (c == '-' and self._peek_char() and self._peek_char().isdigit()):
            return self._read_number()
        
        if c == '"':
            return self._read_string()
        
        # Unknown character
        unknown_char = c
        self._advance()
        return Token(TokenType.UNKNOWN, unknown_char, token_start)
    
    def peek_token(self) -> Token:
        """Peek at the next token without consuming it"""
        if self._peeked_token is None:
            self._peeked_token = self.next_token()
        return self._peeked_token
    
    def is_at_end(self) -> bool:
        """Check if we've reached the end of input"""
        return self._is_at_end()
    
    def current_location(self) -> SourceLocation:
        """Get current source location"""
        return self._current_location()
    
    def _skip_whitespace(self):
        """Skip whitespace (except newlines which are significant)"""
        while not self._is_at_end() and self._is_whitespace(self._current_char()):
            self._advance()
    
    def _read_identifier(self) -> Token:
        """Read an identifier or keyword"""
        start = self._current_location()
        value = ""
        
        # Handle @ prefix for function names
        if self._current_char() == '@':
            value += self._current_char()
            self._advance()
        
        # Read identifier characters
        while (not self._is_at_end() and 
               (self._current_char().isalnum() or self._current_char() in '._')):
            value += self._current_char()
            self._advance()
        
        # Check if it's a keyword
        token_type = self._identifier_to_keyword(value)
        return Token(token_type, value, start)
    
    def _read_ssa_value(self) -> Token:
        """Read an SSA value name (%identifier)"""
        start = self._current_location()
        value = ""
        
        # Consume the %
        value += self._current_char()
        self._advance()
        
        # Read the identifier part
        while not self._is_at_end() and (self._current_char().isalnum() or self._current_char() == '_'):
            value += self._current_char()
            self._advance()
        
        return Token(TokenType.SSA_VALUE, value, start)
    
    def _read_number(self) -> Token:
        """Read a numeric literal (integer or float)"""
        start = self._current_location()
        value = ""
        is_float = False
        
        # Handle negative sign
        if self._current_char() == '-':
            value += self._current_char()
            self._advance()
        
        # Read integer part
        while not self._is_at_end() and self._current_char().isdigit():
            value += self._current_char()
            self._advance()
        
        # Check for decimal point
        if not self._is_at_end() and self._current_char() == '.':
            is_float = True
            value += self._current_char()
            self._advance()
            
            # Read fractional part
            while not self._is_at_end() and self._current_char().isdigit():
                value += self._current_char()
                self._advance()
        
        # Check for exponent
        if not self._is_at_end() and self._current_char().lower() == 'e':
            is_float = True
            value += self._current_char()
            self._advance()
            
            # Handle exponent sign
            if not self._is_at_end() and self._current_char() in '+-':
                value += self._current_char()
                self._advance()
            
            # Read exponent digits
            while not self._is_at_end() and self._current_char().isdigit():
                value += self._current_char()
                self._advance()
        
        token_type = TokenType.FLOAT if is_float else TokenType.INTEGER
        return Token(token_type, value, start)
    
    def _read_string(self) -> Token:
        """Read a string literal"""
        start = self._current_location()
        value = ""
        
        # Consume opening quote
        self._advance()
        
        while not self._is_at_end() and self._current_char() != '"':
            if self._current_char() == '\\':
                # Handle escape sequences
                self._advance()
                if not self._is_at_end():
                    escaped = self._current_char()
                    if escaped == 'n':
                        value += '\n'
                    elif escaped == 't':
                        value += '\t'
                    elif escaped == 'r':
                        value += '\r'
                    elif escaped == '\\':
                        value += '\\'
                    elif escaped == '"':
                        value += '"'
                    else:
                        value += escaped
                    self._advance()
            else:
                value += self._current_char()
                self._advance()
        
        if not self._is_at_end():
            # Consume closing quote
            self._advance()
        
        return Token(TokenType.STRING, value, start)
    
    def _read_comment(self) -> Token:
        """Read a comment"""
        start = self._current_location()
        value = ""
        
        # Skip the //
        self._advance()
        self._advance()
        
        # Read until end of line
        while not self._is_at_end() and self._current_char() != '\n':
            value += self._current_char()
            self._advance()
        
        return Token(TokenType.COMMENT, value, start)
    
    def _current_char(self) -> str:
        """Get the current character"""
        if self._is_at_end():
            return '\0'
        return self.input[self.current_pos]
    
    def _peek_char(self) -> Optional[str]:
        """Peek at the next character"""
        if self.current_pos + 1 >= len(self.input):
            return None
        return self.input[self.current_pos + 1]
    
    def _advance(self):
        """Advance to the next character"""
        if not self._is_at_end():
            if self._current_char() == '\n':
                self.current_line += 1
                self.current_column = 1
            else:
                self.current_column += 1
            self.current_pos += 1
    
    def _is_at_end(self) -> bool:
        """Check if we've reached the end of input"""
        return self.current_pos >= len(self.input)
    
    def _current_location(self) -> SourceLocation:
        """Get current source location"""
        return SourceLocation(self.current_line, self.current_column, self.current_pos)
    
    def _is_whitespace(self, c: str) -> bool:
        """Check if character is whitespace (excluding newline)"""
        return c in ' \t\r'
    
    def _identifier_to_keyword(self, identifier: str) -> TokenType:
        """Convert identifier to keyword token type if applicable"""
        keywords = {
            "func": TokenType.FUNC,
            "return": TokenType.RETURN,
            "ins": TokenType.INS,
            "outs": TokenType.OUTS,
        }
        return keywords.get(identifier, TokenType.IDENTIFIER)