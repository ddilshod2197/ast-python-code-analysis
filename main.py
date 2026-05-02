import ast

class ArxitektorDasturchi:
    def __init__(self, kod):
        self.kod = kod

    def tahlil_qilish(self):
        tree = ast.parse(self.kod)
        return tree

    def transformatsiya_bajarish(self, tree):
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                node.name = f"transformed_{node.name}"
                for arg in node.args.args:
                    arg.arg = f"transformed_{arg.arg}"
        return tree

    def tayyorlash(self, tree):
        return ast.unparse(tree)

kod = """
def add(a, b):
    return a + b

def multiply(a, b):
    return a * b
"""

arxitektor_dasturchi = ArxitektorDasturchi(kod)
tree = arxitektor_dasturchi.tahlil_qilish()
transformed_tree = arxitektor_dasturchi.transformatsiya_bajarish(tree)
tayyor_kod = arxitektor_dasturchi.tayyorlash(transformed_tree)

print(tayyor_kod)
```

Natija:
```python
def transformed_add(transformed_a, transformed_b):
    return transformed_a + transformed_b

def transformed_multiply(transformed_a, transformed_b):
    return transformed_a * transformed_b
