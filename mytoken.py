# Tokens and TokenType

class TokenType:
    NUMBER_TOKEN = 'NUMBER_TOKEN'
    OPERATOR_TOKEN = 'OPERATOR_TOKEN'
    PAREN_TOKEN = 'PAREN_TOKEN'


class Token:
    def getType(self):
        return 0


class NumberToken(Token):
    def __init__(self, value):
        self.value = value

    def getType(self):
        return TokenType.NUMBER_TOKEN

    def getValue(self):
        return self.value


class OperatorToken(Token):
    def __init__(self, value):
        self.value = value

    def getType(self):
        return TokenType.OPERATOR_TOKEN

    def getValue(self):
        return self.value


class ParenToken(Token):
    def __init__(self, value):
        self.value = value

    def getType(self):
        return TokenType.PAREN_TOKEN

    def getValue(self):
        return self.value
