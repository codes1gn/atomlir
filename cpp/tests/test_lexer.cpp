#include "atomlir/Parser/Lexer.h"
#include <cassert>
#include <iostream>
#include <vector>

using namespace atomlir;

void test_basic_tokens() {
    std::cout << "Testing basic tokens..." << std::endl;
    
    Lexer lexer("= : , -> ( ) { } < >");
    
    std::vector<TokenType> expected = {
        TokenType::EQUAL, TokenType::COLON, TokenType::COMMA, TokenType::ARROW,
        TokenType::LPAREN, TokenType::RPAREN, TokenType::LBRACE, TokenType::RBRACE,
        TokenType::LANGLE, TokenType::RANGLE, TokenType::EOF_TOKEN
    };
    
    for (TokenType expected_type : expected) {
        Token token = lexer.next_token();
        assert(token.type == expected_type);
    }
    
    std::cout << "✓ Basic tokens test passed" << std::endl;
}

void test_identifiers_and_keywords() {
    std::cout << "Testing identifiers and keywords..." << std::endl;
    
    Lexer lexer("func return ins outs @function_name dialect.operation");
    
    std::vector<std::pair<TokenType, std::string>> expected = {
        {TokenType::FUNC, "func"},
        {TokenType::RETURN, "return"},
        {TokenType::INS, "ins"},
        {TokenType::OUTS, "outs"},
        {TokenType::IDENTIFIER, "@function_name"},
        {TokenType::IDENTIFIER, "dialect.operation"},
        {TokenType::EOF_TOKEN, ""}
    };
    
    for (auto& [expected_type, expected_value] : expected) {
        Token token = lexer.next_token();
        assert(token.type == expected_type);
        assert(token.value == expected_value);
    }
    
    std::cout << "✓ Identifiers and keywords test passed" << std::endl;
}

void test_ssa_values() {
    std::cout << "Testing SSA values..." << std::endl;
    
    Lexer lexer("%0 %arg0 %result %1");
    
    std::vector<std::string> expected_values = {"%0", "%arg0", "%result", "%1"};
    
    for (const std::string& expected_value : expected_values) {
        Token token = lexer.next_token();
        assert(token.type == TokenType::SSA_VALUE);
        assert(token.value == expected_value);
    }
    
    Token eof_token = lexer.next_token();
    assert(eof_token.type == TokenType::EOF_TOKEN);
    
    std::cout << "✓ SSA values test passed" << std::endl;
}

void test_numbers() {
    std::cout << "Testing numbers..." << std::endl;
    
    Lexer lexer("42 -17 3.14 -2.5e10 1.0e-5");
    
    std::vector<std::pair<TokenType, std::string>> expected = {
        {TokenType::INTEGER, "42"},
        {TokenType::INTEGER, "-17"},
        {TokenType::FLOAT, "3.14"},
        {TokenType::FLOAT, "-2.5e10"},
        {TokenType::FLOAT, "1.0e-5"},
        {TokenType::EOF_TOKEN, ""}
    };
    
    for (auto& [expected_type, expected_value] : expected) {
        Token token = lexer.next_token();
        assert(token.type == expected_type);
        assert(token.value == expected_value);
    }
    
    std::cout << "✓ Numbers test passed" << std::endl;
}

void test_strings() {
    std::cout << "Testing strings..." << std::endl;
    
    Lexer lexer("\"hello world\" \"escaped\\nstring\" \"\"");
    
    std::vector<std::string> expected_values = {"hello world", "escaped\nstring", ""};
    
    for (const std::string& expected_value : expected_values) {
        Token token = lexer.next_token();
        assert(token.type == TokenType::STRING);
        assert(token.value == expected_value);
    }
    
    Token eof_token = lexer.next_token();
    assert(eof_token.type == TokenType::EOF_TOKEN);
    
    std::cout << "✓ Strings test passed" << std::endl;
}

void test_comments() {
    std::cout << "Testing comments..." << std::endl;
    
    Lexer lexer("// This is a comment\n// Another comment");
    
    Token comment1 = lexer.next_token();
    assert(comment1.type == TokenType::COMMENT);
    assert(comment1.value == " This is a comment");
    
    Token newline = lexer.next_token();
    assert(newline.type == TokenType::NEWLINE);
    
    Token comment2 = lexer.next_token();
    assert(comment2.type == TokenType::COMMENT);
    assert(comment2.value == " Another comment");
    
    Token eof_token = lexer.next_token();
    assert(eof_token.type == TokenType::EOF_TOKEN);
    
    std::cout << "✓ Comments test passed" << std::endl;
}

void test_source_locations() {
    std::cout << "Testing source locations..." << std::endl;
    
    Lexer lexer("func\n  %0 = arith.addi");
    
    Token func_token = lexer.next_token();
    assert(func_token.location.line == 1);
    assert(func_token.location.column == 1);
    
    Token newline_token = lexer.next_token();
    assert(newline_token.location.line == 1);
    assert(newline_token.location.column == 5);
    
    Token ssa_token = lexer.next_token();
    assert(ssa_token.location.line == 2);
    assert(ssa_token.location.column == 3);
    
    std::cout << "✓ Source locations test passed" << std::endl;
}

void test_peek_functionality() {
    std::cout << "Testing peek functionality..." << std::endl;
    
    Lexer lexer("func return");
    
    // Peek should return the same token multiple times
    Token peeked1 = lexer.peek_token();
    Token peeked2 = lexer.peek_token();
    assert(peeked1.type == peeked2.type);
    assert(peeked1.value == peeked2.value);
    assert(peeked1.type == TokenType::FUNC);
    
    // Next token should return the peeked token
    Token next = lexer.next_token();
    assert(next.type == peeked1.type);
    assert(next.value == peeked1.value);
    
    // Now we should get the second token
    Token second = lexer.next_token();
    assert(second.type == TokenType::RETURN);
    
    std::cout << "✓ Peek functionality test passed" << std::endl;
}

void test_complex_ir_example() {
    std::cout << "Testing complex IR example..." << std::endl;
    
    std::string ir_text = R"(
func.func @example(%arg0: tensor<4x4xf32>) -> tensor<4x4xf32> {
  %0 = linalg.fill ins(%cst : f32) outs(%arg0 : tensor<4x4xf32>) -> tensor<4x4xf32>
  func.return %0 : tensor<4x4xf32>
}
)";
    
    Lexer lexer(ir_text);
    
    // Just verify we can tokenize the entire example without errors
    std::vector<Token> tokens;
    while (true) {
        Token token = lexer.next_token();
        bool is_eof = (token.type == TokenType::EOF_TOKEN);
        tokens.push_back(token);
        if (is_eof) break;
    }
    
    // Should have a reasonable number of tokens
    assert(tokens.size() > 20);
    
    std::cout << "✓ Complex IR example test passed" << std::endl;
}

int main() {
    std::cout << "Running C++ Lexer Tests" << std::endl;
    std::cout << "======================" << std::endl;
    
    test_basic_tokens();
    test_identifiers_and_keywords();
    test_ssa_values();
    test_numbers();
    test_strings();
    test_comments();
    test_source_locations();
    test_peek_functionality();
    test_complex_ir_example();
    
    std::cout << std::endl << "All C++ lexer tests passed! ✓" << std::endl;
    return 0;
}