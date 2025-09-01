use atomlir::ir::types::*;
use atomlir::ir::attribute::*;
use atomlir::ir::value::*;
use atomlir::ir::operation::*;
use atomlir::ir::block::*;

#[test]
fn test_operation_and_block() {
    // Test Operation creation
    let mut op = Operation::new("arith.add".to_string());
    println!("Created operation: {}", op);
    
    // Test adding operands and results
    let i32_type = Type::i32();
    
    // Add operands (using IDs for now)
    op.add_operand(0); // %lhs
    op.add_operand(1); // %rhs
    
    // Add a result
    let _result = op.add_result(i32_type.clone(), Some("%result".to_string()));
    
    println!("Operation with operands and result: {}", op);
    println!("Number of operands: {}", op.num_operands());
    println!("Number of results: {}", op.num_results());
    
    // Test attributes
    op.set_attribute("test_attr".to_string(), Attribute::integer(42));
    println!("Operation with attribute: {}", op);
    
    // Test Block creation
    let mut block = Block::new(Some("test_block".to_string()));
    println!("Created block: {}", block);
    
    // Add operation to block
    let _op_ref = block.append_operation(op);
    println!("Block with operation: {}", block);
    println!("Block operations count: {}", block.num_operations());
    
    // Test verification
    assert!(block.verify(), "Block verification failed");
    
    println!("All Rust Operation and Block tests passed!");
}