import ast
import dis
import io
import tokenize

code = """def sum():
    a = 10
    b = 20
    return a + b
"""

for tok in tokenize.generate_tokens(io.StringIO(code).readline):
    print(f"{tokenize.tok_name[tok.type]:<10} | {tok.string!r:<12} | line {tok.start[0]}")

tree = ast.parse(code, filename="sample.py", mode="exec")
print(ast.dump(tree, indent=2))

code_obj = compile(tree, filename="sample.py", mode="exec")

print("--- Top-Level Module Bytecode ---")
print(code_obj.co_code)
print("--- Disassembled Bytecode ---")
dis.dis(code_obj.co_code)