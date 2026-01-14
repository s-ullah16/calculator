class Evaluators:
    def evaluate(self, node):
        if node is None:
            return 0
        if hasattr(node, 'value'):
            return node.value
        left_val = self.evaluate(node.left)
        right_val = self.evaluate(node.right)
        if node.operator == '+':
            return left_val + right_val
        elif node.operator == '-':
            return left_val - right_val
        elif node.operator == '*':
            return left_val * right_val
        elif node.operator == '/':
            return left_val / right_val
        elif node.operator == '~':  # unary minus
            return -right_val
        else:
            return 0
