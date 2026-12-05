"""Arithmetic operations used as interchangeable strategies."""


class Operations:
    """Static methods: each one needs only the numbers it is given."""

    @staticmethod
    def add(a: float, b: float) -> float:
        # This method uses only a and b. No object state is needed.
        return a + b

    @staticmethod
    def subtract(a: float, b: float) -> float:
        return a - b

    @staticmethod
    def multiply(a: float, b: float) -> float:
        return a * b

    @staticmethod
    def divide(a: float, b: float) -> float:
        # Division by zero is a user error; the CLI catches ValueError
        # and shows this message instead of crashing.
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
