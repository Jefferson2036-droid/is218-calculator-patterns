"""Command objects: each represents one action the user asked for."""
from calculator.calculation import Calculation


class CalculateCommand:
    """Runs a calculation and records it in history only if it succeeds."""

    def __init__(self, name: str, calculation: Calculation, history: list[str]):
        # Composition: the command holds a calculation and the shared history.
        self.name = name
        self.calculation = calculation
        self.history = history

    def execute(self) -> float:
        # If the calculation raises (for example, divide by zero), the error
        # leaves this method before append() runs, so nothing is recorded.
        result = self.calculation.execute()
        self.history.append(
            f"{self.name} {self.calculation.a} {self.calculation.b} = {result}"
        )
        return result


class HistoryCommand:
    """Returns the saved history without letting the caller change it."""

    def __init__(self, history: list[str]):
        self.history = history

    def execute(self) -> list[str]:
        # Return a copy so appending to or clearing the returned list
        # cannot change the stored history (encapsulation).
        return list(self.history)
