# Basic Usage Examples

## Simple Function Definition

```atmlir
func.func @add_example(%arg0: i32, %arg1: i32) -> i32 {
  %result = arith.addi %arg0, %arg1 : i32
  func.return %result : i32
}
```

## Matrix Multiplication

```atmlir
func.func @matmul(%lhs: tensor<4x8xf32>, %rhs: tensor<8x4xf32>) -> tensor<4x4xf32> {
  %empty = tensor.empty() : tensor<4x4xf32>
  %result = linalg.matmul ins(%lhs, %rhs : tensor<4x8xf32>, tensor<8x4xf32>) 
                          outs(%empty : tensor<4x4xf32>) -> tensor<4x4xf32>
  func.return %result : tensor<4x4xf32>
}
```

## Running Optimization Passes

```bash
atomlir-opt input.atmlir -pass-pipeline="func(linalg-canonicalize),dce"
```