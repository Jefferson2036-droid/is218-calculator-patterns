import pytest

from calculator.operations import Operations


@pytest.mark.parametrize("a,b,expected", [(5, 3, 2), (-5, 3, -8), (0, 0, 0), (2.5, 0.5, 2.0)])
def test_subtract(a, b, expected):
    assert Operations.subtract(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a,b,expected", [(5, 3, 15), (-4, 2.5, -10), (7, 0, 0), (-2, -3, 6)])
def test_multiply(a, b, expected):
    assert Operations.multiply(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a,b,expected", [(6, 3, 2), (-9, 3, -3), (0, 5, 0), (7.5, 2.5, 3)])
def test_divide(a, b, expected):
    assert Operations.divide(a, b) == pytest.approx(expected)


def test_divide_by_zero_raises():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        Operations.divide(5, 0)
