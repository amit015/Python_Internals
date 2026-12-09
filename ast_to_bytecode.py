import dis
import ast

code = """ 
def calculate(x: int) -> int:
    unused = 10 * 20
    msg = "Hello, World!"
    return x + (2 + 3)
"""

tree = ast.parse(code, filename="sample.py", mode="exec")

code_obj = compile(tree, filename="sample.py", mode="exec")

print("--- Top-Level Module Bytecode ---")
dis.dis(code_obj)

print("\n--- Inside calculate() Bytecode ---")
func_code_obj = code_obj.co_consts[0]  # The compiled FunctionDef code object
dis.dis(func_code_obj)

""" The `dis` module is used to disassemble the compiled code object into human-readable bytecode instructions. 
The `compile` function takes the AST and compiles it into a code object, which can then be executed or analyzed.
 The bytecode for the top-level module and the `calculate` function is printed separately for clarity."""
