# Python Internals

Small, runnable examples for exploring how CPython processes Python source code:
from tokenization and parsing through to bytecode generation and disassembly.

## Project structure

```text
.
├── .github/
│   └── PULL_REQUEST_TEMPLATE.md
├── ast_to_bytecode.py
├── pvm_execution.py
├── source_code_to_tokens.py
├── tokens_to_ast.py
└── README.md
```

## Examples

| File | What it demonstrates |
| --- | --- |
| `source_code_to_tokens.py` | Tokenizes a source snippet with Python's `tokenize` module. |
| `tokens_to_ast.py` | Parses source into an abstract syntax tree and prints the tree. |
| `ast_to_bytecode.py` | Compiles an AST and disassembles the resulting code objects. |
| `pvm_execution.py` | Shows tokenization, AST construction, compilation, and bytecode inspection together. |

These are standalone learning examples. Each script contains its own sample
source code and prints its output to the terminal.

## Requirements

- Python 3.9 or newer
- No third-party packages

## Run an example

From the project directory, run any script with Python:

```powershell
python source_code_to_tokens.py
python tokens_to_ast.py
python ast_to_bytecode.py
python pvm_execution.py
```

The exact bytecode output can vary between Python versions because CPython's
bytecode format is an implementation detail.

## Learning path

1. Start with `source_code_to_tokens.py` to see the lexical tokens produced
   from source.
2. Run `tokens_to_ast.py` to inspect the syntax tree built from source.
3. Use `ast_to_bytecode.py` to see how an AST is compiled and disassembled.
4. Compare the stages in `pvm_execution.py`.