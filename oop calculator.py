import tkinter as tk
import operator
import re


# ---------------- VALIDATION UTILS ----------------

class ValidationUtils:
    """
    Handles all input validation.
    """

    VALID_PATTERN = re.compile(r"^[0-9+\-*/. ]+$")

    @staticmethod
    def validate_expression(expr: str):
        if not expr:
            raise ValueError("Empty expression")

        if not ValidationUtils.VALID_PATTERN.match(expr):
            raise ValueError("Invalid characters detected")

        if re.search(r"[+\-*/]{2,}", expr):
            raise ValueError("Consecutive operators are not allowed")

        if expr[0] in "+*/" or expr[-1] in "+-*/":
            raise ValueError("Expression cannot start or end with operator")


# ---------------- CALCULATOR Functions ----------------

class Calculatorfunctions:
    """
    Handles all mathematical processing.
   
    """

    def __init__(self):
        self.operators = {
            "+": operator.add,
            "-": operator.sub,
            "*": operator.mul,
            "/": operator.truediv
        }

    def calculate(self, expression: str) -> float:
        ValidationUtils.validate_expression(expression)
        tokens = self._tokenize(expression)
        return self._evaluate(tokens)

    def _tokenize(self, expr: str):
        """
        Converts expression string into list of numbers and operators.
        """
        tokens = []
        number = ""

        for char in expr:
            if char.isdigit() or char == ".":
                number += char
            else:
                if number:
                    tokens.append(float(number))
                    number = ""
                tokens.append(char)

        if number:
            tokens.append(float(number))

        return tokens

    def _evaluate(self, tokens: list):
        """
        Evaluates token list using operator precedence.
        """

        # Handle * and /
        index = 0
        while index < len(tokens):
            token = tokens[index]
            if token in ("*", "/"):
                left = tokens[index - 1]
                right = tokens[index + 1]

                if token == "/" and right == 0:
                    raise ZeroDivisionError

                result = self.operators[token](left, right)
                tokens[index - 1:index + 2] = [result]
                index -= 1
            else:
                index += 1

        # Handle + and -
        result = tokens[0]
        index = 1
        while index < len(tokens):
            op = tokens[index]
            next_value = tokens[index + 1]
            result = self.operators[op](result, next_value)
            index += 2

        return result


# ---------------- GUI ----------------

class CalculatorGUI:
    """
    Handles all GUI logic.
   
    """

    def __init__(self):
        self.engine = Calculatorfunctions()
        self.window = tk.Tk()
        self.window.title("OOP Calculator")
        self.window.geometry("300x400")

        self._create_display()
        self._create_buttons()

    def _create_display(self):
        self.display = tk.Entry(
            self.window,
            width=16,
            font=("Arial", 24),
            bd=5,
            relief=tk.RIDGE,
            justify=tk.RIGHT
        )
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

    def _create_buttons(self):
        self.buttons = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            '0', '.', 'C', '+'
        ]

        row, col = 1, 0
        for value in self.buttons:
            if value == 'C':
                command = self.clear_display
            else:
                command = lambda v=value: self.append_value(v)

            tk.Button(
                self.window,
                text=value,
                width=5,
                height=2,
                font=("Arial", 18),
                command=command
            ).grid(row=row, column=col, padx=5, pady=5)

            col += 1
            if col > 3:
                col = 0
                row += 1

        tk.Button(
            self.window,
            text='=',
            width=5,
            height=2,
            font=("Arial", 18),
            command=self.calculate
        ).grid(row=row, column=0, columnspan=4, padx=5, pady=5, sticky="nsew")

    def append_value(self, value):
        current = self.display.get()
        self.display.delete(0, tk.END)
        self.display.insert(tk.END, current + value)

    def clear_display(self):
        self.display.delete(0, tk.END)

    def calculate(self):
        try:
            expression = self.display.get()
            result = self.engine.calculate(expression)
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, str(result))
        except Exception as error:
            self.display.delete(0, tk.END)
            self.display.insert(tk.END, "Error")

    def run(self):
        self.window.mainloop()


# ---------------- MAIN ----------------

if __name__ == "__main__":
    app = CalculatorGUI()
    app.run()
