# CLI Calculator: Jefferson Rodas

IS218 · CLI Calculator: OOP, Design Patterns, and Testing

> **AI help:** The code, tests, and this README were drafted with an AI assistant (Claude). I set it up from the assignment book, reviewed the files, and ran the calculator and tests.

## Setup, run, and test

```bash
git clone https://github.com/Jefferson2036-droid/is218-calculator-patterns.git
cd is218-calculator-patterns
python3 -m venv .venv
source .venv/bin/activate            # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt

python -m calculator                 # run the calculator
python -m pytest --cov=calculator --cov-report=term-missing --cov-fail-under=100
```

## Example conversation

```text
Calculator ready. Commands: add, subtract, multiply, divide (two numbers), history, exit
> add 5 3
Result: 8.0
> divide 1 0
Error: Cannot divide by zero
> subtract 2.5 -1
Result: 3.5
> power 2 3
Unknown command: power. Commands: add, subtract, multiply, divide (two numbers), history, exit
> history
add 5.0 3.0 = 8.0
subtract 2.5 -1.0 = 3.5
> exit
Goodbye!
```

The failed `divide 1 0` is not in history. Pressing Ctrl+D (end of input) also prints `Goodbye!` and exits.

## Static, class, and instance methods

- **Static:** `Operations.add/subtract/multiply/divide` in `operations.py` only use the two numbers passed in, so they need no `self` or `cls`.
- **Class:** `Calculation.create(cls, a, b, operation)` in `calculation.py` uses `cls` to build an object of whichever class called it, so `ArithmeticCalculation.create(...)` returns an `ArithmeticCalculation`.
- **Instance:** `ArithmeticCalculation.execute(self)` uses the values stored on that one object (`self.a`, `self.b`, `self.operation`). `CalculateCommand.execute` and `HistoryCommand.execute` are instance methods too.

## Factory, Command, and Strategy: tracing `add 5 3`

1. `cli.main()` reads `add 5 3` and passes it to `handle()`.
2. **Strategy:** `handle()` checks that `add` is a key in `OPERATIONS` and selects `Operations.add`. It converts `5` and `3` with `float()`.
3. **Factory:** `ArithmeticCalculation.create(5.0, 3.0, Operations.add)` builds the calculation.
4. **Command:** `CalculateCommand("add", calculation, history).execute()` runs `calculation.execute()`, which returns `8.0`, then appends `add 5.0 3.0 = 8.0` to history.
5. The CLI prints `Result: 8.0`.

## OOP

- **Encapsulation:** a calculation keeps its two numbers and its operation together. `HistoryCommand.execute()` returns `list(self.history)`, a copy, so callers can't change the stored history.
- **Abstraction:** `Calculation` is an ABC whose abstract `execute()` is the promise every calculation must keep. It can't be created directly (tested in `test_abstract_calculation_cannot_be_created`).
- **Inheritance:** `ArithmeticCalculation` inherits `__init__` and the `create()` factory from `Calculation` and only adds `execute()`.
- **Polymorphism:** `CalculateCommand` just calls `calculation.execute()`. Any `Calculation` subclass works there, and the same call runs whichever operation the calculation holds.
- **Composition:** a `CalculateCommand` holds a calculation and the history list; a calculation holds an operation function.

## SOLID

- **Single responsibility:** `operations.py` does math, `calculation.py` holds and runs one calculation, `commands.py` coordinates running and history, and `cli.py` handles input and printing.
- **Open/closed:** to add `power`, write `Operations.power` and add `"power": Operations.power` to `OPERATIONS` in `cli.py`. `Calculation`, `ArithmeticCalculation.execute()` and `CalculateCommand` don't change, because they just call whatever operation they're given. That's also why adding subtract, multiply and divide after the addition example didn't require changing how calculations execute.
- **Liskov substitution:** any calculation used in place of `ArithmeticCalculation` must still return a number from `execute()` or raise a `ValueError` the CLI can show, like divide does.
- **Interface segregation:** calculations only need `execute()`, with no extra methods they'd have to implement.
- **Dependency inversion:** `CalculateCommand` depends on the `Calculation` abstraction, and a calculation receives its operation as a parameter, so addition isn't hard-coded inside either one.

## Tests and GitHub Actions

46 tests cover all four operations (decimals, negatives, zero), division by zero, the factory, the abstract class, swapping operations, the commands and history (success, no entry after failure, empty, order, returned copy), and the CLI (each operation, unknown command, wrong operand counts, invalid numbers, divide by zero, continuing after errors, history, exit, EOF). CLI tests use `monkeypatch` for input and `capsys` for output.

Successful run with 100% line coverage (enforced by `--cov-fail-under=100`): [Calculator tests #1](https://github.com/Jefferson2036-droid/is218-calculator-patterns/actions/runs/47567704173)

## Coverage exclusions

- `Calculation.execute()` in `calculation.py` is the abstract placeholder. It declares the contract and has no behavior to test.
- The `if __name__ == "__main__":` block in `__main__.py` only calls `main()`, which the CLI tests already run. Its import is covered by `test_main_module_imports`.
