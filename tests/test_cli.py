import importlib

import pytest

from calculator import cli


def run(monkeypatch, capsys, lines):
    """Feed lines to the CLI; raising EOFError after the last one."""
    inputs = iter(lines)

    def fake_input(_prompt):
        try:
            return next(inputs)
        except StopIteration:
            raise EOFError

    monkeypatch.setattr("builtins.input", fake_input)
    cli.main()
    return capsys.readouterr().out


def test_add_prints_result_then_exit(monkeypatch, capsys):
    out = run(monkeypatch, capsys, ["add 5 3", "exit"])
    assert "Result: 8.0" in out
    assert out.strip().endswith("Goodbye!")


@pytest.mark.parametrize(
    "line,expected",
    [("subtract 5 3", "Result: 2.0"), ("multiply -2 2.5", "Result: -5.0"), ("divide 6 3", "Result: 2.0")],
)
def test_each_operation(monkeypatch, capsys, line, expected):
    assert expected in run(monkeypatch, capsys, [line, "exit"])


def test_command_name_is_case_insensitive(monkeypatch, capsys):
    assert "Result: 8.0" in run(monkeypatch, capsys, ["ADD 5 3", "exit"])


def test_unknown_command(monkeypatch, capsys):
    assert "Unknown command: power" in run(monkeypatch, capsys, ["power 2 3", "exit"])


@pytest.mark.parametrize("line", ["add 5", "add 1 2 3", "add"])
def test_wrong_number_of_operands(monkeypatch, capsys, line):
    assert "needs exactly two numbers" in run(monkeypatch, capsys, [line, "exit"])


def test_invalid_number(monkeypatch, capsys):
    assert "valid numbers" in run(monkeypatch, capsys, ["add five 3", "exit"])


def test_divide_by_zero_message(monkeypatch, capsys):
    assert "Error: Cannot divide by zero" in run(monkeypatch, capsys, ["divide 4 0", "exit"])


def test_blank_line_shows_help(monkeypatch, capsys):
    assert "Commands:" in run(monkeypatch, capsys, ["", "exit"])


def test_keeps_running_after_errors(monkeypatch, capsys):
    out = run(monkeypatch, capsys, ["divide 1 0", "bogus", "add x y", "add 2 2", "exit"])
    assert "Result: 4.0" in out


def test_history_shows_only_successes_in_order(monkeypatch, capsys):
    out = run(monkeypatch, capsys, ["add 1 2", "divide 1 0", "subtract 5 1", "history", "exit"])
    assert "add 1.0 2.0 = 3.0\nsubtract 5.0 1.0 = 4.0" in out
    assert "divide 1.0 0.0 =" not in out


def test_empty_history(monkeypatch, capsys):
    assert "History is empty." in run(monkeypatch, capsys, ["history", "exit"])


def test_eof_ends_cleanly(monkeypatch, capsys):
    out = run(monkeypatch, capsys, ["add 1 1"])
    assert "Result: 2.0" in out
    assert out.strip().endswith("Goodbye!")


def test_main_module_imports():
    module = importlib.import_module("calculator.__main__")
    assert module.main is cli.main
