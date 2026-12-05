"""Read-evaluate-print loop. All input and printing lives here."""
from calculator.calculation import ArithmeticCalculation
from calculator.commands import CalculateCommand, HistoryCommand
from calculator.operations import Operations

# Strategy: each name maps to a function that does the arithmetic.
# Adding an operation means adding one entry here; Calculation and
# CalculateCommand do not change (open/closed).
OPERATIONS = {
    "add": Operations.add,
    "subtract": Operations.subtract,
    "multiply": Operations.multiply,
    "divide": Operations.divide,
}

HELP = "Commands: add, subtract, multiply, divide (two numbers), history, exit"


def handle(line: str, history: list[str]) -> str | None:
    """Turn one line of input into the text to print, or None to quit."""
    parts = line.split()
    if not parts:
        return HELP
    name, args = parts[0].lower(), parts[1:]

    if name == "exit":
        return None
    if name == "history":
        entries = HistoryCommand(history).execute()
        return "\n".join(entries) if entries else "History is empty."
    if name not in OPERATIONS:
        return f"Unknown command: {name}. {HELP}"
    if len(args) != 2:
        return f"Error: {name} needs exactly two numbers."
    try:
        a, b = float(args[0]), float(args[1])
    except ValueError:
        return "Error: please enter valid numbers."

    # Path for "add 5 3": the input chose Operations.add above (strategy) ->
    # ArithmeticCalculation.create() builds the calculation (factory) ->
    # CalculateCommand runs it and saves history (command) -> we print it.
    calculation = ArithmeticCalculation.create(a, b, OPERATIONS[name])
    try:
        result = CalculateCommand(name, calculation, history).execute()
    except ValueError as error:
        return f"Error: {error}"
    return f"Result: {result}"


def main() -> None:
    history: list[str] = []
    print(f"Calculator ready. {HELP}")
    while True:
        try:
            line = input("> ")
        except EOFError:
            print("Goodbye!")
            return
        output = handle(line, history)
        if output is None:
            print("Goodbye!")
            return
        print(output)
