from parsers import Parsers
from scanner import Scanner
from evaluators import Evaluators
from mytoken import TokenType
from calcExceptions import CalcExceptions

def printTokens(tokens):
    iterator = 0
    expressions = ''
    while iterator < len(tokens):
        token = tokens[iterator]
        if token.getType() == TokenType.NUMBER_TOKEN:
            print("Number:\t\t", end="")
            print(token.getValue())
            expressions += str(token.getValue()) + ' '
        elif token.getType() == TokenType.OPERATOR_TOKEN:
            print("Operator:\t", end="")
            print(token.getValue())
            expressions += str(token.getValue()) + ' '
        elif token.getType() == TokenType.PAREN_TOKEN:
            print("Parenthesis:\t", end="")
            print(token.getValue())
            expressions += str(token.getValue()) + ' '
        iterator += 1
    print("Expression:", expressions)

def main():
    while True:
        print("\nPython Calculator: ")
        user_input = input("Enter Expression (or press enter to quit): ").strip()
        if len(user_input) == 0:
            break
        try:
            scan = Scanner()
            tokens = scan.parseExpression(user_input)
            printTokens(tokens)
            parsers = Parsers()
            expressionTree = parsers.parse(tokens)
            evaluator = Evaluators()  # ← missing in your code
            result = evaluator.evaluate(expressionTree)
            print("Result:", result)
        except CalcExceptions as e:
            print("Error!:", e.message)
        except Exception as e:
            print("Unexpected error:", str(e))


if __name__ == "__main__":
    main()
