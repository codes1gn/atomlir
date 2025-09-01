#include "atomlir/Parser/Lexer.h"
#include <cctype>
#include <stdexcept>

namespace atomlir {

Lexer::Lexer(const std::string& input) 
    : input_(input), current_pos_(0), current_line_(1), current_column_(1) {}

Token Lexer::next_token() {
    // If we have a peeked token, return it and clear the cache
    if (peeked_token_) {
        Token token = *peeked_token_;
        peeked_token_.reset();
        return token;
    }
    
    skip_whitespace();
    
    if (is_at_end()) {
        return Token(TokenType::EOF_TOKEN, "", current_location());
    }
    
    SourceLocation token_start = current_location();
    char c = current_char();
    
    // Handle single-character tokens
    switch (c) {
        case '=':
            advance();
            return Token(TokenType::EQUAL, "=", token_start);
        case ':':
            advance();
            return Token(TokenType::COLON, ":", token_start);
        case ',':
            advance();
            return Token(TokenType::COMMA, ",", token_start);
        case '(':
            advance();
            return Token(TokenType::LPAREN, "(", token_start);
        case ')':
            advance();
            return Token(TokenType::RPAREN, ")", token_start);
        case '{':
            advance();
            return Token(TokenType::LBRACE, "{", token_start);
        case '}':
            advance();
            return Token(TokenType::RBRACE, "}", token_start);
        case '<':
            advance();
            return Token(TokenType::LANGLE, "<", token_start);
        case '>':
            advance();
            return Token(TokenType::RANGLE, ">", token_start);
        case '\n':
            advance();
            return Token(TokenType::NEWLINE, "\n", token_start);
    }
    
    // Handle multi-character tokens
    if (c == '-' && current_pos_ + 1 < input_.size() && input_[current_pos_ + 1] == '>') {
        advance();
        advance();
        return Token(TokenType::ARROW, "->", token_start);
    }
    
    if (c == '/' && current_pos_ + 1 < input_.size() && input_[current_pos_ + 1] == '/') {
        return read_comment();
    }
    
    if (c == '%') {
        return read_ssa_value();
    }
    
    if (c == '@' || is_alpha(c)) {
        return read_identifier();
    }
    
    if (is_digit(c) || (c == '-' && current_pos_ + 1 < input_.size() && is_digit(input_[current_pos_ + 1]))) {
        return read_number();
    }
    
    if (c == '"') {
        return read_string();
    }
    
    // Unknown character
    std::string unknown_char(1, c);
    advance();
    return Token(TokenType::UNKNOWN, unknown_char, token_start);
}

Token Lexer::peek_token() {
    if (!peeked_token_) {
        peeked_token_ = std::make_unique<Token>(next_token());
    }
    return *peeked_token_;
}

bool Lexer::is_at_end() const {
    return current_pos_ >= input_.size();
}

SourceLocation Lexer::current_location() const {
    return SourceLocation(current_line_, current_column_, current_pos_);
}

void Lexer::skip_whitespace() {
    while (!is_at_end() && is_whitespace(current_char())) {
        advance();
    }
}

Token Lexer::read_identifier() {
    SourceLocation start = current_location();
    std::string value;
    
    // Handle @ prefix for function names
    if (current_char() == '@') {
        value += current_char();
        advance();
    }
    
    // Read identifier characters
    while (!is_at_end() && (is_alnum(current_char()) || current_char() == '.' || current_char() == '_')) {
        value += current_char();
        advance();
    }
    
    // Check if it's a keyword
    TokenType type = identifier_to_keyword(value);
    if (type == TokenType::IDENTIFIER && value.find('.') != std::string::npos) {
        // This is a dialect.operation identifier
        type = TokenType::IDENTIFIER;
    }
    
    return Token(type, value, start);
}

Token Lexer::read_ssa_value() {
    SourceLocation start = current_location();
    std::string value;
    
    // Consume the %
    value += current_char();
    advance();
    
    // Read the identifier part
    while (!is_at_end() && (is_alnum(current_char()) || current_char() == '_')) {
        value += current_char();
        advance();
    }
    
    return Token(TokenType::SSA_VALUE, value, start);
}

Token Lexer::read_number() {
    SourceLocation start = current_location();
    std::string value;
    bool is_float = false;
    
    // Handle negative sign
    if (current_char() == '-') {
        value += current_char();
        advance();
    }
    
    // Read integer part
    while (!is_at_end() && is_digit(current_char())) {
        value += current_char();
        advance();
    }
    
    // Check for decimal point
    if (!is_at_end() && current_char() == '.') {
        is_float = true;
        value += current_char();
        advance();
        
        // Read fractional part
        while (!is_at_end() && is_digit(current_char())) {
            value += current_char();
            advance();
        }
    }
    
    // Check for exponent
    if (!is_at_end() && (current_char() == 'e' || current_char() == 'E')) {
        is_float = true;
        value += current_char();
        advance();
        
        // Handle exponent sign
        if (!is_at_end() && (current_char() == '+' || current_char() == '-')) {
            value += current_char();
            advance();
        }
        
        // Read exponent digits
        while (!is_at_end() && is_digit(current_char())) {
            value += current_char();
            advance();
        }
    }
    
    TokenType type = is_float ? TokenType::FLOAT : TokenType::INTEGER;
    return Token(type, value, start);
}

Token Lexer::read_string() {
    SourceLocation start = current_location();
    std::string value;
    
    // Consume opening quote
    advance();
    
    while (!is_at_end() && current_char() != '"') {
        if (current_char() == '\\') {
            // Handle escape sequences
            advance();
            if (!is_at_end()) {
                char escaped = current_char();
                switch (escaped) {
                    case 'n': value += '\n'; break;
                    case 't': value += '\t'; break;
                    case 'r': value += '\r'; break;
                    case '\\': value += '\\'; break;
                    case '"': value += '"'; break;
                    default: value += escaped; break;
                }
                advance();
            }
        } else {
            value += current_char();
            advance();
        }
    }
    
    if (!is_at_end()) {
        // Consume closing quote
        advance();
    }
    
    return Token(TokenType::STRING, value, start);
}

Token Lexer::read_comment() {
    SourceLocation start = current_location();
    std::string value;
    
    // Skip the //
    advance();
    advance();
    
    // Read until end of line
    while (!is_at_end() && current_char() != '\n') {
        value += current_char();
        advance();
    }
    
    return Token(TokenType::COMMENT, value, start);
}

char Lexer::current_char() const {
    if (is_at_end()) {
        return '\0';
    }
    return input_[current_pos_];
}

void Lexer::advance() {
    if (!is_at_end()) {
        if (current_char() == '\n') {
            current_line_++;
            current_column_ = 1;
        } else {
            current_column_++;
        }
        current_pos_++;
    }
}

bool Lexer::is_alpha(char c) const {
    return std::isalpha(c) || c == '_';
}

bool Lexer::is_alnum(char c) const {
    return std::isalnum(c) || c == '_';
}

bool Lexer::is_digit(char c) const {
    return std::isdigit(c);
}

bool Lexer::is_whitespace(char c) const {
    return c == ' ' || c == '\t' || c == '\r';
}

TokenType Lexer::identifier_to_keyword(const std::string& identifier) const {
    if (identifier == "func") return TokenType::FUNC;
    if (identifier == "return") return TokenType::RETURN;
    if (identifier == "ins") return TokenType::INS;
    if (identifier == "outs") return TokenType::OUTS;
    return TokenType::IDENTIFIER;
}

} // namespace atomlir