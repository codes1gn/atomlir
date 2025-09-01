use atomlir::parser::lexer::{Lexer, TokenType};

#[test]
fn test_basic_tokens() {
    let mut lexer = Lexer::new("= : , -> ( ) { } < >".to_string());
    
    let expected = vec![
        TokenType::Equal, TokenType::Colon, TokenType::Comma, TokenType::Arrow,
        TokenType::LeftParen, TokenType::RightParen, TokenType::LeftBrace, TokenType::RightBrace,
        TokenType::LeftAngle, TokenType::RightAngle, TokenType::Eof
    ];
    
    for expected_type in expected {
        let token = lexer.next_token();
        assert_eq!(token.token_type, expected_type);
    }
}

#[test]
fn test_identifiers_and_keywords() {
    let mut lexer = Lexer::new("func return ins outs @function_name dialect.operation".to_string());
    
    let expected = vec![
        (TokenType::Func, "func"),
        (TokenType::Return, "return"),
        (TokenType::Ins, "ins"),
        (TokenType::Outs, "outs"),
        (TokenType::Identifier, "@function_name"),
        (TokenType::Identifier, "dialect.operation"),
        (TokenType::Eof, "")
    ];
    
    for (expected_type, expected_value) in expected {
        let token = lexer.next_token();
        assert_eq!(token.token_type, expected_type);
        assert_eq!(token.value, expected_value);
    }
}

#[test]
fn test_ssa_values() {
    let mut lexer = Lexer::new("%0 %arg0 %result %1".to_string());
    
    let expected_values = vec!["%0", "%arg0", "%result", "%1"];
    
    for expected_value in expected_values {
        let token = lexer.next_token();
        assert_eq!(token.token_type, TokenType::SsaValue);
        assert_eq!(token.value, expected_value);
    }
    
    let eof_token = lexer.next_token();
    assert_eq!(eof_token.token_type, TokenType::Eof);
}

#[test]
fn test_numbers() {
    let mut lexer = Lexer::new("42 -17 3.14 -2.5e10 1.0e-5".to_string());
    
    let expected = vec![
        (TokenType::Integer, "42"),
        (TokenType::Integer, "-17"),
        (TokenType::Float, "3.14"),
        (TokenType::Float, "-2.5e10"),
        (TokenType::Float, "1.0e-5"),
        (TokenType::Eof, "")
    ];
    
    for (expected_type, expected_value) in expected {
        let token = lexer.next_token();
        assert_eq!(token.token_type, expected_type);
        assert_eq!(token.value, expected_value);
    }
}

#[test]
fn test_strings() {
    let mut lexer = Lexer::new(r#""hello world" "escaped\nstring" """#.to_string());
    
    let expected_values = vec!["hello world", "escaped\nstring", ""];
    
    for expected_value in expected_values {
        let token = lexer.next_token();
        assert_eq!(token.token_type, TokenType::String);
        assert_eq!(token.value, expected_value);
    }
    
    let eof_token = lexer.next_token();
    assert_eq!(eof_token.token_type, TokenType::Eof);
}

#[test]
fn test_comments() {
    let mut lexer = Lexer::new("// This is a comment\n// Another comment".to_string());
    
    let comment1 = lexer.next_token();
    assert_eq!(comment1.token_type, TokenType::Comment);
    assert_eq!(comment1.value, " This is a comment");
    
    let newline = lexer.next_token();
    assert_eq!(newline.token_type, TokenType::Newline);
    
    let comment2 = lexer.next_token();
    assert_eq!(comment2.token_type, TokenType::Comment);
    assert_eq!(comment2.value, " Another comment");
    
    let eof_token = lexer.next_token();
    assert_eq!(eof_token.token_type, TokenType::Eof);
}

#[test]
fn test_source_locations() {
    let mut lexer = Lexer::new("func\n  %0 = arith.addi".to_string());
    
    let func_token = lexer.next_token();
    assert_eq!(func_token.location.line, 1);
    assert_eq!(func_token.location.column, 1);
    
    let newline_token = lexer.next_token();
    assert_eq!(newline_token.location.line, 1);
    assert_eq!(newline_token.location.column, 5);
    
    let ssa_token = lexer.next_token();
    assert_eq!(ssa_token.location.line, 2);
    assert_eq!(ssa_token.location.column, 3);
}

#[test]
fn test_peek_functionality() {
    let mut lexer = Lexer::new("func return".to_string());
    
    // Peek should return the same token multiple times
    let peeked1 = lexer.peek_token().clone();
    let peeked2 = lexer.peek_token().clone();
    assert_eq!(peeked1.token_type, peeked2.token_type);
    assert_eq!(peeked1.value, peeked2.value);
    assert_eq!(peeked1.token_type, TokenType::Func);
    
    // Next token should return the peeked token
    let next = lexer.next_token();
    assert_eq!(next.token_type, peeked1.token_type);
    assert_eq!(next.value, peeked1.value);
    
    // Now we should get the second token
    let second = lexer.next_token();
    assert_eq!(second.token_type, TokenType::Return);
}

#[test]
fn test_complex_ir_example() {
    let ir_text = r#"
func.func @example(%arg0: tensor<4x4xf32>) -> tensor<4x4xf32> {
  %0 = linalg.fill ins(%cst : f32) outs(%arg0 : tensor<4x4xf32>) -> tensor<4x4xf32>
  func.return %0 : tensor<4x4xf32>
}
"#;
    
    let mut lexer = Lexer::new(ir_text.to_string());
    
    // Just verify we can tokenize the entire example without errors
    let mut tokens = Vec::new();
    loop {
        let token = lexer.next_token();
        let is_eof = token.token_type == TokenType::Eof;
        tokens.push(token);
        if is_eof {
            break;
        }
    }
    
    // Should have a reasonable number of tokens
    assert!(tokens.len() > 20);
}