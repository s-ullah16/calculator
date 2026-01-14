class NumberExpressionTree:
    def __init__(self, value):
        self.value = value


class OperatorExpressionTree:
    def __init__(self, operator, left, right):
        self.operator = operator
        self.left = left
        self.right = right
