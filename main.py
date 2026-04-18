class Linter:
    def __init__(self, code):
        self.code = code
        self.errors = []

    def check_indentation(self):
        for i, line in enumerate(self.code.split('\n')):
            if len(line) - len(line.lstrip()) % 4 != 0:
                self.errors.append(f'Indentation error at line {i+1}')

    def check_syntax(self):
        try:
            compile(self.code, '<string>', 'exec')
        except SyntaxError as e:
            self.errors.append(f'Syntax error: {e}')

    def check_unused_variables(self):
        import ast
        tree = ast.parse(self.code)
        used_names = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load):
                used_names.add(node.id)
        defined_names = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
                defined_names.add(node.id)
        unused_names = defined_names - used_names
        for name in unused_names:
            self.errors.append(f'Unused variable: {name}')

    def run(self):
        self.check_indentation()
        self.check_syntax()
        self.check_unused_variables()
        return self.errors

def main():
    code = """
for i in range(10):
    print(i)
"""
    linter = Linter(code)
    errors = linter.run()
    for error in errors:
        print(error)

if __name__ == '__main__':
    main()