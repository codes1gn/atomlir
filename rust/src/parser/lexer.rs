//! Lexical analysis for IR text format

/// Token types for the AtomIR textual format
#[derive(Debug, Clone, PartialEq)]
pub enum TokenType {
    // Literals and identifiers
    Identifier,     // @function_name, dialect.operation
    SsaValue,       // %0, %arg0, %result
    Integer,        // 42, -17
    Float,          // 3.14, -2.5e10
    String,         // "string literal"
    
    // Operators and punctuation
    Equal,          // =
    Colon,          // :
    Comma,          // ,
    Arrow,          // ->
    LeftParen,      // (
    RightParen,     // )
    LeftBrace,      // {
    RightBrace,     // }
    LeftAngle,      // <
    RightAngle,     // >
    
    // Keywords
    Func,           // func
    Return,         // return
    Ins,            // ins
    Outs,           // outs
    
    // Special tokens
    Newline,        // \n (significant for some parsing contexts)
    Comment,        // // comment text
    Eof,            // End of file
    Unknown,        // Unknown/invalid token
}

/// Source location information for error reporting
#[derive(Debug, Clone, Copy)]
pub struct SourceLocation {
    pub line: usize,
    pub column: usize,
    pub offset: usize,
}

impl SourceLocation {
    pub fn new(line: usize, column: usize, offset: usize) -> Self {
        Self { line, column, offset }
    }
}

impl Default for SourceLocation {
    fn default() -> Self {
        Self::new(1, 1, 0)
    }
}

/// A token with its type, value, and source location
#[derive(Debug, Clone)]
pub struct Token {
    pub token_type: TokenType,
    pub value: String,
    pub location: SourceLocation,
}

impl Token {
    pub fn new(token_type: TokenType, value: String, location: SourceLocation) -> Self {
        Self { token_type, value, location }
    }
}

/// Lexer for tokenizing AtomIR textual format
#[derive(Debug)]
pub struct Lexer {
    input: String,
    current_pos: usize,
    current_line: usize,
    current_column: usize,
    peeked_token: Option<Token>,
}

impl Lexer {
    /// Create a lexer for the given input text
    pub fn new(input: String) -> Self {
        Self {
            input,
            current_pos: 0,
            current_line: 1,
            current_column: 1,
            peeked_token: None,
        }
    }
    
    /// Get the next token from the input
    pub fn next_token(&mut self) -> Token {
        // If we have a peeked token, return it and clear the cache
        if let Some(token) = self.peeked_token.take() {
            return token;
        }
        
        self.skip_whitespace();
        
        if self.is_at_end() {
            return Token::new(TokenType::Eof, String::new(), self.current_location());
        }
        
        let token_start = self.current_location();
        let c = self.current_char();
        
        // Handle single-character tokens
        match c {
            '=' => {
                self.advance();
                Token::new(TokenType::Equal, "=".to_string(), token_start)
            }
            ':' => {
                self.advance();
                Token::new(TokenType::Colon, ":".to_string(), token_start)
            }
            ',' => {
                self.advance();
                Token::new(TokenType::Comma, ",".to_string(), token_start)
            }
            '(' => {
                self.advance();
                Token::new(TokenType::LeftParen, "(".to_string(), token_start)
            }
            ')' => {
                self.advance();
                Token::new(TokenType::RightParen, ")".to_string(), token_start)
            }
            '{' => {
                self.advance();
                Token::new(TokenType::LeftBrace, "{".to_string(), token_start)
            }
            '}' => {
                self.advance();
                Token::new(TokenType::RightBrace, "}".to_string(), token_start)
            }
            '<' => {
                self.advance();
                Token::new(TokenType::LeftAngle, "<".to_string(), token_start)
            }
            '>' => {
                self.advance();
                Token::new(TokenType::RightAngle, ">".to_string(), token_start)
            }
            '\n' => {
                self.advance();
                Token::new(TokenType::Newline, "\n".to_string(), token_start)
            }
            '-' if self.peek_char() == Some('>') => {
                self.advance();
                self.advance();
                Token::new(TokenType::Arrow, "->".to_string(), token_start)
            }
            '/' if self.peek_char() == Some('/') => {
                self.read_comment()
            }
            '%' => self.read_ssa_value(),
            '@' => self.read_identifier(),
            c if c.is_ascii_alphabetic() || c == '_' => self.read_identifier(),
            c if c.is_ascii_digit() || (c == '-' && self.peek_char().map_or(false, |ch| ch.is_ascii_digit())) => {
                self.read_number()
            }
            '"' => self.read_string(),
            _ => {
                let unknown_char = c.to_string();
                self.advance();
                Token::new(TokenType::Unknown, unknown_char, token_start)
            }
        }
    }
    
    /// Peek at the next token without consuming it
    pub fn peek_token(&mut self) -> &Token {
        if self.peeked_token.is_none() {
            self.peeked_token = Some(self.next_token());
        }
        self.peeked_token.as_ref().unwrap()
    }
    
    /// Check if we've reached the end of input
    pub fn is_at_end(&self) -> bool {
        self.current_pos >= self.input.len()
    }
    
    /// Get current source location
    pub fn current_location(&self) -> SourceLocation {
        SourceLocation::new(self.current_line, self.current_column, self.current_pos)
    }
    
    /// Skip whitespace (except newlines which are significant)
    fn skip_whitespace(&mut self) {
        while !self.is_at_end() && self.is_whitespace(self.current_char()) {
            self.advance();
        }
    }
    
    /// Read an identifier or keyword
    fn read_identifier(&mut self) -> Token {
        let start = self.current_location();
        let mut value = String::new();
        
        // Handle @ prefix for function names
        if self.current_char() == '@' {
            value.push(self.current_char());
            self.advance();
        }
        
        // Read identifier characters
        while !self.is_at_end() && (self.current_char().is_ascii_alphanumeric() || 
                                   self.current_char() == '.' || self.current_char() == '_') {
            value.push(self.current_char());
            self.advance();
        }
        
        // Check if it's a keyword
        let token_type = self.identifier_to_keyword(&value);
        Token::new(token_type, value, start)
    }
    
    /// Read an SSA value name (%identifier)
    fn read_ssa_value(&mut self) -> Token {
        let start = self.current_location();
        let mut value = String::new();
        
        // Consume the %
        value.push(self.current_char());
        self.advance();
        
        // Read the identifier part
        while !self.is_at_end() && (self.current_char().is_ascii_alphanumeric() || self.current_char() == '_') {
            value.push(self.current_char());
            self.advance();
        }
        
        Token::new(TokenType::SsaValue, value, start)
    }
    
    /// Read a numeric literal (integer or float)
    fn read_number(&mut self) -> Token {
        let start = self.current_location();
        let mut value = String::new();
        let mut is_float = false;
        
        // Handle negative sign
        if self.current_char() == '-' {
            value.push(self.current_char());
            self.advance();
        }
        
        // Read integer part
        while !self.is_at_end() && self.current_char().is_ascii_digit() {
            value.push(self.current_char());
            self.advance();
        }
        
        // Check for decimal point
        if !self.is_at_end() && self.current_char() == '.' {
            is_float = true;
            value.push(self.current_char());
            self.advance();
            
            // Read fractional part
            while !self.is_at_end() && self.current_char().is_ascii_digit() {
                value.push(self.current_char());
                self.advance();
            }
        }
        
        // Check for exponent
        if !self.is_at_end() && (self.current_char() == 'e' || self.current_char() == 'E') {
            is_float = true;
            value.push(self.current_char());
            self.advance();
            
            // Handle exponent sign
            if !self.is_at_end() && (self.current_char() == '+' || self.current_char() == '-') {
                value.push(self.current_char());
                self.advance();
            }
            
            // Read exponent digits
            while !self.is_at_end() && self.current_char().is_ascii_digit() {
                value.push(self.current_char());
                self.advance();
            }
        }
        
        let token_type = if is_float { TokenType::Float } else { TokenType::Integer };
        Token::new(token_type, value, start)
    }
    
    /// Read a string literal
    fn read_string(&mut self) -> Token {
        let start = self.current_location();
        let mut value = String::new();
        
        // Consume opening quote
        self.advance();
        
        while !self.is_at_end() && self.current_char() != '"' {
            if self.current_char() == '\\' {
                // Handle escape sequences
                self.advance();
                if !self.is_at_end() {
                    let escaped = self.current_char();
                    match escaped {
                        'n' => value.push('\n'),
                        't' => value.push('\t'),
                        'r' => value.push('\r'),
                        '\\' => value.push('\\'),
                        '"' => value.push('"'),
                        c => value.push(c),
                    }
                    self.advance();
                }
            } else {
                value.push(self.current_char());
                self.advance();
            }
        }
        
        if !self.is_at_end() {
            // Consume closing quote
            self.advance();
        }
        
        Token::new(TokenType::String, value, start)
    }
    
    /// Read a comment
    fn read_comment(&mut self) -> Token {
        let start = self.current_location();
        let mut value = String::new();
        
        // Skip the //
        self.advance();
        self.advance();
        
        // Read until end of line
        while !self.is_at_end() && self.current_char() != '\n' {
            value.push(self.current_char());
            self.advance();
        }
        
        Token::new(TokenType::Comment, value, start)
    }
    
    /// Get the current character
    fn current_char(&self) -> char {
        if self.is_at_end() {
            '\0'
        } else {
            self.input.chars().nth(self.current_pos).unwrap_or('\0')
        }
    }
    
    /// Peek at the next character
    fn peek_char(&self) -> Option<char> {
        if self.current_pos + 1 >= self.input.len() {
            None
        } else {
            self.input.chars().nth(self.current_pos + 1)
        }
    }
    
    /// Advance to the next character
    fn advance(&mut self) {
        if !self.is_at_end() {
            if self.current_char() == '\n' {
                self.current_line += 1;
                self.current_column = 1;
            } else {
                self.current_column += 1;
            }
            self.current_pos += 1;
        }
    }
    
    /// Check if character is whitespace (excluding newline)
    fn is_whitespace(&self, c: char) -> bool {
        c == ' ' || c == '\t' || c == '\r'
    }
    
    /// Convert identifier to keyword token type if applicable
    fn identifier_to_keyword(&self, identifier: &str) -> TokenType {
        match identifier {
            "func" => TokenType::Func,
            "return" => TokenType::Return,
            "ins" => TokenType::Ins,
            "outs" => TokenType::Outs,
            _ => TokenType::Identifier,
        }
    }
}