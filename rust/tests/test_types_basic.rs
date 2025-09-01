use atomlir::ir::types::*;
use atomlir::ir::attribute::*;
use atomlir::ir::value::*;

#[test]
fn test_types() {
    // Test Type system
    let i32_type = Type::i32();
    let f64_type = Type::f64();
    let tensor_type = Type::Tensor(TensorType::new(vec![4, 4], f64_type.clone()));
    
    println!("i32: {}", i32_type);
    println!("f64: {}", f64_type);
    println!("tensor: {}", tensor_type);
    
    assert!(i32_type.is_integer());
    assert!(f64_type.is_float());
    assert!(tensor_type.is_tensor());
}

#[test]
fn test_attributes() {
    // Test Attribute system
    let int_attr = Attribute::integer(42);
    let float_attr = Attribute::float(3.14);
    let string_attr = Attribute::string("hello".to_string());
    let array_attr = Attribute::array(vec![int_attr.clone(), float_attr.clone()]);
    
    println!("int_attr: {}", int_attr);
    println!("float_attr: {}", float_attr);
    println!("string_attr: {}", string_attr);
    println!("array_attr: {}", array_attr);
    
    assert!(int_attr.is_integer());
    assert!(float_attr.is_float());
    assert!(string_attr.is_string());
    assert!(array_attr.is_array());
}

#[test]
fn test_values() {
    // Test Value system
    let i32_type = Type::i32();
    let value = Value::new(i32_type.clone(), Some("%test".to_string()));
    println!("value: {}", value);
    
    assert_eq!(value.value_type(), &i32_type);
    assert_eq!(value.ssa_name(), Some("%test"));
    assert!(value.has_no_uses());
}