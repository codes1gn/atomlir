#pragma once

#include <string>
#include <vector>
#include <memory>

namespace atomlir {

/// Token types for the AtomIR textual format
enum class TokenType {
    // Literals and identifiers
    IDENTIFIER,     // @function_name, dialect.operation
    SSA_VALUE,      // %0, %arg0, %result
    INTEGER,        // 42, -17
    FLOAT,          // 3.14, -2.5e10
    STRING,         // "string literal"
    
    // Operators and punctuation
    EQUAL,          // =
    COLON,          // :
    COMMA,          // ,
    ARROW,          // ->
    LPAREN,         // (
    RPAREN,         // )
    LBRACE,         // {
    RBRACE,         // }
    LANGLE,         // <
    RANGLE,         // >
    
    // Keywords
    FUNC,           // func
    RETURN,         // return
    INS,            // ins
    OUTS,           // outs
    
    // Special tokens
    NEWLINE,        // \n (significant for some parsing contexts)
    COMMENT,        // // comment text
    EOF_TOKEN,      // End of file
    UNKNOWN         // Unknown/invalid token
};

/// Source location information for error reporting
struct SourceLocation {
    size_t line;
    size_t column;
    size_t offset;
    
    SourceLocation(size_t line = 1, size_t column = 1, size_t offset = 0)
        : line(line), column(column), offset(offset) {}
};

/// A token with its type, value, and source location
struct Token {
    TokenType type;
    std::string value;
    SourceLocation location;
    
    Token(TokenType type, const std::string& value, const SourceLocation& location)
        : type(type), value(value), location(location) {}
};

/// Lexer for tokenizing AtomIR textual format
class Lexer {
public:
    /// Create a lexer for the given input text
    explicit Lexer(const std::string& input);
    
    /// Get the next token from the input
    Token next_token();
    
    /// Peek at the next token without consuming it
    Token peek_token();
    
    /// Check if we've reached the end of input
    bool is_at_end() const;
    
    /// Get current source location
    SourceLocation current_location() const;
    
private:
    std::string input_;
    size_t current_pos_;
    size_t current_line_;
    size_t current_column_;
    
    /// Cached next token for peek operations
    mutable std::unique_ptr<Token> peeked_token_;
    
    /// Skip whitespace (except newlines which are significant)
    void skip_whitespace();
    
    /// Read an identifier or keyword
    Token read_identifier();
    
    /// Read an SSA value name (%identifier)
    Token read_ssa_value();
    
    /// Read a numeric literal (integer or float)
    Token read_number();
    
    /// Read a string literal
    Token read_string();
    
    /// Read a comment
    Token read_comment();
    
    /// Get the current character
    char current_char() const;
    
    /// Advance to the next character
    void advance();
    
    /// Check if character is alphabetic or underscore
    bool is_alpha(char c) const;
    
    /// Check if character is alphanumeric or underscore
    bool is_alnum(char c) const;
    
    /// Check if character is a digit
    bool is_digit(char c) const;
    
    /// Check if character is whitespace (excluding newline)
    bool is_whitespace(char c) const;
    
    /// Convert identifier to keyword token type if applicable
    TokenType identifier_to_keyword(const std::string& identifier) const;
};

} // namespace atomlir