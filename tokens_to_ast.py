import ast

code = """ 
def calculate(x: int) -> int:
    unused = 10 * 20
    msg = "Hello, World!"
    return x + (2 + 3)
"""

tree = ast.parse(code, filename="sample.py", mode="exec")
print(ast.dump(tree, indent=2))

""" PEG parser converts the code into an Abstract Syntax Tree (AST) representation. The `ast.parse` function takes the source code as a string and returns the corresponding AST. The `ast.dump` function is then used to print the structure of the AST in a readable format, with indentation for better visualization.
(parser/parser.c) derived from Grammar/python.gram, will read the stream of tokens and convert it into an Abstract Syntax Tree (AST) representation. 
The AST is a hierarchical tree structure that represents the syntactic structure of the source code. Each node in the tree corresponds to a construct in the source code, such as function definitions, variable assignments, expressions, etc. The AST can be traversed and manipulated programmatically, allowing for analysis, transformation, and code generation tasks.
PEG PARSER OUTPUT --  FunctionDef(
      name='calculate',
      args=arguments(
        args=[
          arg(
            arg='x',
            annotation=Name(id='int', ctx=Load()))]),
      body=[
        Assign(
          targets=[
            Name(id='unused', ctx=Store())],
          value=BinOp(
            left=Constant(value=10),
            op=Mult(),
            right=Constant(value=20))),
        Assign(
          targets=[
            Name(id='msg', ctx=Store())],
          value=Constant(value='Hello, World!')),
        Return(
          value=BinOp(
            left=Name(id='x', ctx=Load()),
            op=Add(),
            right=BinOp(
              left=Constant(value=2),
              op=Add(),
              right=Constant(value=3))))],
      returns=Name(id='int', ctx=Load()))])
      """
