import io
import tokenize

code = """def calculate(x: int) -> int:
    unused = 10 * 20
    msg = "Hello, World!"
    return x + (2 + 3)
"""

for tok in tokenize.generate_tokens(io.StringIO(code).readline):
    print(f"{tokenize.tok_name[tok.type]:<10} | {tok.string!r:<12} | line {tok.start[0]}")


""" Cpythons's lexer (parser/tokeniser.c) will read the sorce code byte by byte (decoding UTF-8)
 and changes into stream of tokens.  
 INDENT for start of code block 
 DEDENT for end of code block
 NEWLINE for end of line
 The lexer will ignore comments and whitespace.
 NAME for identifiers (function names, variable names, etc.) and reserved keywords (def, return, etc.)
 STRING for string literals
 OP for operators (+, -, *, /, etc.)
 lexer will also generate an ENDMARKER token at the end of the source code.
 Number for numeric literals (integers, floats, etc.)"""