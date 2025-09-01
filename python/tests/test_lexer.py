#!/usr/bin/env python3
"""Tests for the AtomIR lexer"""

import unittest
import sys
import os

# Add the parent directory to the path so we can import atomlir
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from atomlir.parser.lexer import Lexer, TokenType, Token


class TestLexer(unittest.TestCase):
    """Test cases for the AtomIR lexer"""
    
    def test_basic_tokens(self):
        """Test basic punctuation and operator tokens"""
        lexer = Lexer("= : , -> ( ) { } < >")
        
        expected = [
            TokenType.EQUAL, TokenType.COLON, TokenType.COMMA, TokenType.ARROW,
            TokenType.LPAREN, TokenType.RPAREN, TokenType.LBRACE, TokenType.RBRACE,
            TokenType.LANGLE, TokenType.RANGLE, TokenType.EOF
        ]
        
        for expected_type in expected:
            token = lexer.next_token()
            self.assertEqual(token.token_type, expected_type)
    
    def test_identifiers_and_keywords(self):
        """Test identifier and keyword recognition"""
        lexer = Lexer("func return ins outs @function_name dialect.operation")
        
        expected = [
            (TokenType.FUNC, "func"),
            (TokenType.RETURN, "return"),
            (TokenType.INS, "ins"),
            (TokenType.OUTS, "outs"),
            (TokenType.IDENTIFIER, "@function_name"),
            (TokenType.IDENTIFIER, "dialect.operation"),
            (TokenType.EOF, "")
        ]
        
        for expected_type, expected_value in expected:
            token = lexer.next_token()
            self.assertEqual(token.token_type, expected_type)
            self.assertEqual(token.value, expected_value)
    
    def test_ssa_values(self):
        """Test SSA value name recognition"""
        lexer = Lexer("%0 %arg0 %result %1")
        
        expected_values = ["%0", "%arg0", "%result", "%1"]
        
        for expected_value in expected_values:
            token = lexer.next_token()
            self.assertEqual(token.token_type, TokenType.SSA_VALUE)
            self.assertEqual(token.value, expected_value)
        
        eof_token = lexer.next_token()
        self.assertEqual(eof_token.token_type, TokenType.EOF)
    
    def test_numbers(self):
        """Test numeric literal recognition"""
        lexer = Lexer("42 -17 3.14 -2.5e10 1.0e-5")
        
        expected = [
            (TokenType.INTEGER, "42"),
            (TokenType.INTEGER, "-17"),
            (TokenType.FLOAT, "3.14"),
            (TokenType.FLOAT, "-2.5e10"),
            (TokenType.FLOAT, "1.0e-5"),
            (TokenType.EOF, "")
        ]
        
        for expected_type, expected_value in expected:
            token = lexer.next_token()
            self.assertEqual(token.token_type, expected_type)
            self.assertEqual(token.value, expected_value)
    
    def test_strings(self):
        """Test string literal recognition"""
        lexer = Lexer('"hello world" "escaped\\nstring" ""')
        
        expected_values = ["hello world", "escaped\nstring", ""]
        
        for expected_value in expected_values:
            token = lexer.next_token()
            self.assertEqual(token.token_type, TokenType.STRING)
            self.assertEqual(token.value, expected_value)
        
        eof_token = lexer.next_token()
        self.assertEqual(eof_token.token_type, TokenType.EOF)
    
    def test_comments(self):
        """Test comment recognition"""
        lexer = Lexer("// This is a comment\n// Another comment")
        
        comment1 = lexer.next_token()
        self.assertEqual(comment1.token_type, TokenType.COMMENT)
        self.assertEqual(comment1.value, " This is a comment")
        
        newline = lexer.next_token()
        self.assertEqual(newline.token_type, TokenType.NEWLINE)
        
        comment2 = lexer.next_token()
        self.assertEqual(comment2.token_type, TokenType.COMMENT)
        self.assertEqual(comment2.value, " Another comment")
        
        eof_token = lexer.next_token()
        self.assertEqual(eof_token.token_type, TokenType.EOF)
    
    def test_source_locations(self):
        """Test source location tracking"""
        lexer = Lexer("func\n  %0 = arith.addi")
        
        func_token = lexer.next_token()
        self.assertEqual(func_token.location.line, 1)
        self.assertEqual(func_token.location.column, 1)
        
        newline_token = lexer.next_token()
        self.assertEqual(newline_token.location.line, 1)
        self.assertEqual(newline_token.location.column, 5)
        
        ssa_token = lexer.next_token()
        self.assertEqual(ssa_token.location.line, 2)
        self.assertEqual(ssa_token.location.column, 3)
    
    def test_peek_functionality(self):
        """Test token peeking functionality"""
        lexer = Lexer("func return")
        
        # Peek should return the same token multiple times
        peeked1 = lexer.peek_token()
        peeked2 = lexer.peek_token()
        self.assertEqual(peeked1.token_type, peeked2.token_type)
        self.assertEqual(peeked1.value, peeked2.value)
        self.assertEqual(peeked1.token_type, TokenType.FUNC)
        
        # Next token should return the peeked token
        next_token = lexer.next_token()
        self.assertEqual(next_token.token_type, peeked1.token_type)
        self.assertEqual(next_token.value, peeked1.value)
        
        # Now we should get the second token
        second = lexer.next_token()
        self.assertEqual(second.token_type, TokenType.RETURN)
    
    def test_complex_ir_example(self):
        """Test tokenizing a complex IR example"""
        ir_text = '''
func.func @example(%arg0: tensor<4x4xf32>) -> tensor<4x4xf32> {
  %0 = linalg.fill ins(%cst : f32) outs(%arg0 : tensor<4x4xf32>) -> tensor<4x4xf32>
  func.return %0 : tensor<4x4xf32>
}
'''
        
        lexer = Lexer(ir_text)
        
        # Just verify we can tokenize the entire example without errors
        tokens = []
        while True:
            token = lexer.next_token()
            tokens.append(token)
            if token.token_type == TokenType.EOF:
                break
        
        # Should have a reasonable number of tokens
        self.assertGreater(len(tokens), 20)
    
    def test_whitespace_handling(self):
        """Test that whitespace is properly handled"""
        lexer = Lexer("  func   return  ")
        
        # Should skip whitespace and get tokens directly
        func_token = lexer.next_token()
        self.assertEqual(func_token.token_type, TokenType.FUNC)
        
        return_token = lexer.next_token()
        self.assertEqual(return_token.token_type, TokenType.RETURN)
        
        eof_token = lexer.next_token()
        self.assertEqual(eof_token.token_type, TokenType.EOF)
    
    def test_unknown_tokens(self):
        """Test handling of unknown/invalid characters"""
        lexer = Lexer("func $ return")
        
        func_token = lexer.next_token()
        self.assertEqual(func_token.token_type, TokenType.FUNC)
        
        unknown_token = lexer.next_token()
        self.assertEqual(unknown_token.token_type, TokenType.UNKNOWN)
        self.assertEqual(unknown_token.value, "$")
        
        return_token = lexer.next_token()
        self.assertEqual(return_token.token_type, TokenType.RETURN)


if __name__ == '__main__':
    unittest.main()