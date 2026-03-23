"""Comprehensive tests for the Calculator class."""

import math
import pytest
from calculator import Calculator
from calculator.core import CalculatorError


@pytest.fixture
def calc():
    return Calculator()


# ── Basic arithmetic ─────────────────────────────────────────────────────────


class TestAddition:
    def test_positive_numbers(self, calc):
        assert calc.add(2, 3) == 5

    def test_negative_numbers(self, calc):
        assert calc.add(-1, -1) == -2

    def test_mixed_signs(self, calc):
        assert calc.add(-1, 5) == 4

    def test_floats(self, calc):
        assert calc.add(1.5, 2.5) == 4.0

    def test_zero(self, calc):
        assert calc.add(0, 0) == 0


class TestSubtraction:
    def test_positive_numbers(self, calc):
        assert calc.subtract(10, 3) == 7

    def test_result_negative(self, calc):
        assert calc.subtract(3, 10) == -7

    def test_floats(self, calc):
        assert calc.subtract(5.5, 2.5) == 3.0


class TestMultiplication:
    def test_positive_numbers(self, calc):
        assert calc.multiply(4, 5) == 20

    def test_by_zero(self, calc):
        assert calc.multiply(100, 0) == 0

    def test_negative_numbers(self, calc):
        assert calc.multiply(-3, -4) == 12

    def test_floats(self, calc):
        assert pytest.approx(calc.multiply(1.1, 2.2)) == 2.42


class TestDivision:
    def test_exact_division(self, calc):
        assert calc.divide(10, 2) == 5

    def test_float_result(self, calc):
        assert calc.divide(7, 2) == 3.5

    def test_negative_divisor(self, calc):
        assert calc.divide(10, -2) == -5

    def test_division_by_zero(self, calc):
        with pytest.raises(CalculatorError, match="Division by zero"):
            calc.divide(1, 0)


class TestModulo:
    def test_basic(self, calc):
        assert calc.modulo(10, 3) == 1

    def test_even_division(self, calc):
        assert calc.modulo(10, 5) == 0

    def test_modulo_by_zero(self, calc):
        with pytest.raises(CalculatorError, match="Modulo by zero"):
            calc.modulo(10, 0)


# ── Power / roots ────────────────────────────────────────────────────────────


class TestPower:
    def test_square(self, calc):
        assert calc.power(3, 2) == 9

    def test_cube(self, calc):
        assert calc.power(2, 3) == 8

    def test_zero_exponent(self, calc):
        assert calc.power(5, 0) == 1

    def test_negative_exponent(self, calc):
        assert calc.power(2, -1) == 0.5


class TestSqrt:
    def test_perfect_square(self, calc):
        assert calc.sqrt(25) == 5

    def test_non_perfect_square(self, calc):
        assert pytest.approx(calc.sqrt(2)) == math.sqrt(2)

    def test_zero(self, calc):
        assert calc.sqrt(0) == 0

    def test_negative_raises(self, calc):
        with pytest.raises(CalculatorError, match="Square root of negative"):
            calc.sqrt(-1)


# ── Percentage ───────────────────────────────────────────────────────────────


class TestPercentage:
    def test_basic(self, calc):
        assert calc.percentage(50) == 0.5

    def test_hundred(self, calc):
        assert calc.percentage(100) == 1.0

    def test_zero(self, calc):
        assert calc.percentage(0) == 0.0


# ── Unary ────────────────────────────────────────────────────────────────────


class TestNegate:
    def test_positive(self, calc):
        assert calc.negate(5) == -5

    def test_negative(self, calc):
        assert calc.negate(-5) == 5

    def test_zero(self, calc):
        assert calc.negate(0) == 0


class TestAbsolute:
    def test_positive(self, calc):
        assert calc.absolute(5) == 5

    def test_negative(self, calc):
        assert calc.absolute(-5) == 5


# ── Scientific ───────────────────────────────────────────────────────────────


class TestFactorial:
    def test_zero(self, calc):
        assert calc.factorial(0) == 1

    def test_five(self, calc):
        assert calc.factorial(5) == 120

    def test_negative_raises(self, calc):
        with pytest.raises(CalculatorError, match="Factorial of negative"):
            calc.factorial(-1)


class TestLog:
    def test_log10(self, calc):
        assert pytest.approx(calc.log(100)) == 2.0

    def test_log2(self, calc):
        assert pytest.approx(calc.log(8, 2)) == 3.0

    def test_non_positive_raises(self, calc):
        with pytest.raises(CalculatorError, match="non-positive"):
            calc.log(0)

    def test_invalid_base(self, calc):
        with pytest.raises(CalculatorError, match="Invalid logarithm base"):
            calc.log(10, 1)


class TestLn:
    def test_e(self, calc):
        assert pytest.approx(calc.ln(math.e)) == 1.0

    def test_one(self, calc):
        assert calc.ln(1) == 0.0

    def test_non_positive_raises(self, calc):
        with pytest.raises(CalculatorError, match="non-positive"):
            calc.ln(-1)


# ── Trigonometric ────────────────────────────────────────────────────────────


class TestTrig:
    def test_sin_zero(self, calc):
        assert calc.sin(0) == 0.0

    def test_cos_zero(self, calc):
        assert calc.cos(0) == 1.0

    def test_tan_zero(self, calc):
        assert calc.tan(0) == 0.0

    def test_sin_pi_half(self, calc):
        assert pytest.approx(calc.sin(math.pi / 2)) == 1.0

    def test_cos_pi(self, calc):
        assert pytest.approx(calc.cos(math.pi)) == -1.0


# ── Memory ───────────────────────────────────────────────────────────────────


class TestMemory:
    def test_store_and_recall(self, calc):
        calc.memory_store(42)
        assert calc.memory_recall() == 42

    def test_add(self, calc):
        calc.memory_store(10)
        calc.memory_add(5)
        assert calc.memory_recall() == 15

    def test_subtract(self, calc):
        calc.memory_store(10)
        calc.memory_subtract(3)
        assert calc.memory_recall() == 7

    def test_clear(self, calc):
        calc.memory_store(99)
        calc.memory_clear()
        assert calc.memory_recall() == 0


# ── History ──────────────────────────────────────────────────────────────────


class TestHistory:
    def test_initially_empty(self, calc):
        assert calc.history == []
        assert calc.last_result is None

    def test_records_operations(self, calc):
        calc.add(1, 2)
        calc.multiply(3, 4)
        assert len(calc.history) == 2
        assert calc.last_result == 12

    def test_clear_history(self, calc):
        calc.add(1, 1)
        calc.clear_history()
        assert calc.history == []


# ── Expression evaluator ─────────────────────────────────────────────────────


class TestEvaluate:
    def test_simple_addition(self, calc):
        assert calc.evaluate("2 + 3") == 5

    def test_parentheses(self, calc):
        assert calc.evaluate("(2 + 3) * 4") == 20

    def test_power(self, calc):
        assert calc.evaluate("2 ** 10") == 1024

    def test_builtin_sqrt(self, calc):
        assert calc.evaluate("sqrt(144)") == 12

    def test_pi_constant(self, calc):
        assert pytest.approx(calc.evaluate("pi")) == math.pi

    def test_division_by_zero(self, calc):
        with pytest.raises(CalculatorError, match="Division by zero"):
            calc.evaluate("1 / 0")

    def test_disallowed_name(self, calc):
        with pytest.raises(CalculatorError, match="Disallowed name"):
            calc.evaluate("__import__('os')")

    def test_invalid_syntax(self, calc):
        with pytest.raises(CalculatorError, match="Invalid expression"):
            calc.evaluate("2 +")
