use atomlir::ir::module::*;

#[test]
fn test_module() {
    // Test Module creation
    let mut module = Module::new();
    println!("Created module: {}", module);
    
    // Test empty module properties
    assert!(module.is_empty(), "New module should be empty");
    assert_eq!(module.function_count(), 0, "New module should have no functions");
    assert_eq!(module.global_symbol_count(), 0, "New module should have no globals");
    
    // Test adding functions and globals (using placeholder classes)
    let func = Function {};
    let global_val = GlobalValue {};
    
    module.add_function_definition(func);
    module.add_global_value(global_val);
    
    println!("Module after adding function and global: {}", module);
    assert!(!module.is_empty(), "Module should not be empty after adding items");
    assert_eq!(module.function_count(), 1, "Module should have 1 function");
    assert_eq!(module.global_symbol_count(), 1, "Module should have 1 global");
    
    // Test textual format
    let textual = module.to_textual_format();
    println!("Module textual format:\n{}", textual);
    
    // Test verification
    assert!(module.verify_structural_integrity().is_ok(), "Module verification should pass");
    
    // Test parsing (placeholder)
    let parsed_module = Module::parse_from_text("// test IR").unwrap();
    println!("Parsed module: {}", parsed_module);
    
    println!("All Rust Module tests passed!");
}