import pytest

from calculator.calculation import ArithmeticCalculation
from calculator.commands import CalculateCommand, HistoryCommand
from calculator.operations import Operations


@pytest.mark.parametrize(
    "operation,expected",
    [(Operations.add, 8), (Operations.subtract, 2), (Operations.multiply, 15), (Operations.divide, 5 / 3)],
)
def test_calculation_uses_whichever_operation_it_is_given(operation, expected):
    assert ArithmeticCalculation.create(5, 3, operation).execute() == pytest.approx(expected)


def test_calculate_command_returns_result_and_records_history():
    history = []
    command = CalculateCommand("add", ArithmeticCalculation.create(5, 3, Operations.add), history)
    assert command.execute() == 8
    assert history == ["add 5 3 = 8"]


def test_failed_calculation_is_not_recorded():
    history = []
    command = CalculateCommand("divide", ArithmeticCalculation.create(1, 0, Operations.divide), history)
    with pytest.raises(ValueError):
        command.execute()
    assert history == []


def test_history_command_empty():
    assert HistoryCommand([]).execute() == []


def test_history_command_keeps_order():
    history = []
    CalculateCommand("add", ArithmeticCalculation.create(1, 2, Operations.add), history).execute()
    CalculateCommand("multiply", ArithmeticCalculation.create(2, 4, Operations.multiply), history).execute()
    assert HistoryCommand(history).execute() == ["add 1 2 = 3", "multiply 2 4 = 8"]


def test_history_command_returns_a_copy():
    history = ["add 1 2 = 3"]
    returned = HistoryCommand(history).execute()
    returned.append("fake entry")
    returned.clear()
    assert history == ["add 1 2 = 3"]
