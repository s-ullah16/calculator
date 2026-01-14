from mytoken import NumberToken, OperatorToken, ParenToken

class Scanner:
    def __init__(self):
        self.operators = '+-*/~'
        self.parentheses = '()'

    def parseExpression(self, expression):
        tokens = []
        i = 0
        while i < len(expression):
            char = expression[i]
            if char.isdigit() or char == '.':
                num_str = char
                i += 1
                while i < len(expression) and (expression[i].isdigit() or expression[i] == '.'):
                    num_str += expression[i]
                    i += 1
                tokens.append(NumberToken(float(num_str)))
            elif char in self.operators:
                tokens.append(OperatorToken(char))
                i += 1
            elif char in self.parentheses:
                tokens.append(ParenToken(char))
                i += 1
            else:
                i += 1  # skip spaces
        return tokens
