import tkinter as tk
from scanner import Scanner
from parsers import Parsers
from evaluators import Evaluators
from calcExceptions import CalcExceptions

class CalculatorGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Python Calculator")
        self.root.geometry("400x550")
        self.root.resizable(False, False)

        # Display
        self.expression_var = tk.StringVar()
        self.entry = tk.Entry(
            self.root, textvariable=self.expression_var, font=('Arial', 24),
            bd=5, relief='sunken', justify='right'
        )
        self.entry.grid(row=0, column=0, columnspan=4, padx=10, pady=20, ipady=10)

        # Result label
        self.result_label = tk.Label(self.root, text="", font=('Arial', 16), fg='blue')
        self.result_label.grid(row=1, column=0, columnspan=4, padx=10, pady=5)

        # Buttons
        buttons = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['0', '.', '(', '+'],
            ['~', ')', 'C', '=']
        ]

        for r, row in enumerate(buttons, start=2):
            for c, char in enumerate(row):
                btn = tk.Button(
                    self.root, text=char, font=('Arial', 20), width=5, height=2,
                    command=lambda ch=char: self.on_button_click(ch)
                )
                btn.grid(row=r, column=c, padx=5, pady=5)

        self.root.mainloop()

    def on_button_click(self, char):
        if char == 'C':
            self.expression_var.set('')
            self.result_label.config(text='', fg='blue')
        elif char == '=':
            expr = self.expression_var.get()
            if not expr.strip():
                return
            try:
                scanner = Scanner()
                tokens = scanner.parseExpression(expr)
                parser = Parsers()
                expr_tree = parser.parse(tokens)
                evaluator = Evaluators()
                result = evaluator.evaluate(expr_tree)
                self.result_label.config(text=f"Result: {result}", fg='green')
            except CalcExceptions as e:
                self.result_label.config(text=f"Error: {e.message}", fg='red')
            except Exception as e:
                self.result_label.config(text=f"Error: {str(e)}", fg='red')
        else:
            current = self.expression_var.get()
            self.expression_var.set(current + char)


if __name__ == "__main__":
    CalculatorGUI()
