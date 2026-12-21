import ast
tree = ast.parse("x.__class__")
print(ast.dump(tree, indent=2))
print(ast.dump(ast.parse("from random import _os")))
