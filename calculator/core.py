"""Core calculator module with arithmetic and scientific operations."""

import math
from typing import List, Tuple, Optional


class CalculatorError(Exception):
    """Custom exception for calculator errors."""
    pass


class Calculator:
    """A full-featured calculator supporting basic arithmetic, memory, and history.

    Supports standard operations (+, -, *, /), exponentiation, roots,
    percentages, and maintains a history of all evaluated expressions.
    """

    def __init__(self) -> None:
        self._history: List[Tuple[str, float]] = []
        self._memory: float = 0.0

    @property
    def history(self) -> List[Tuple[str, float]]:
        return list(self._history)

    @property
    def last_result(self) -> Optional[float]:
        return self._history[-1][1] if self._history else None

    def _record(self, expression: str, result: float) -> float:
        self._history.append((expression, result))
        return result

    def clear_history(self) -> None:
        self._history.clear()

    # ── Basic arithmetic ─────────────────────────────────────────────

    def add(self, a: float, b: float) -> float:
        return self._record(f"{a} + {b}", a + b)

    def subtract(self, a: float, b: float) -> float:
        return self._record(f"{a} - {b}", a - b)

    def multiply(self, a: float, b: float) -> float:
        return self._record(f"{a} × {b}", a * b)

    def divide(self, a: float, b: float) -> float:
        if b == 0:
            raise CalculatorError("Division by zero")
        return self._record(f"{a} ÷ {b}", a / b)

    def modulo(self, a: float, b: float) -> float:
        if b == 0:
            raise CalculatorError("Modulo by zero")
        return self._record(f"{a} mod {b}", a % b)

    # ── Power / roots ────────────────────────────────────────────────

    def power(self, base: float, exponent: float) -> float:
        return self._record(f"{base} ^ {exponent}", base ** exponent)

    def sqrt(self, value: float) -> float:
        if value < 0:
            raise CalculatorError("Square root of negative number")
        return self._record(f"√{value}", math.sqrt(value))

    # ── Percentage ───────────────────────────────────────────────────

    def percentage(self, value: float) -> float:
        """Convert a number to its percentage (divide by 100)."""
        return self._record(f"{value}%", value / 100)

    # ── Unary ────────────────────────────────────────────────────────

    def negate(self, value: float) -> float:
        return self._record(f"negate({value})", -value)

    def absolute(self, value: float) -> float:
        return self._record(f"|{value}|", abs(value))

    # ── Scientific ───────────────────────────────────────────────────

    def factorial(self, n: int) -> int:
        if n < 0:
            raise CalculatorError("Factorial of negative number")
        if not isinstance(n, int):
            raise CalculatorError("Factorial requires an integer")
        result = math.factorial(n)
        return self._record(f"{n}!", result)

    def log(self, value: float, base: float = 10) -> float:
        if value <= 0:
            raise CalculatorError("Logarithm of non-positive number")
        if base <= 0 or base == 1:
            raise CalculatorError("Invalid logarithm base")
        return self._record(f"log{base}({value})", math.log(value, base))

    def ln(self, value: float) -> float:
        if value <= 0:
            raise CalculatorError("Natural log of non-positive number")
        return self._record(f"ln({value})", math.log(value))

    # ── Trigonometric (radians) ──────────────────────────────────────

    def sin(self, value: float) -> float:
        return self._record(f"sin({value})", math.sin(value))

    def cos(self, value: float) -> float:
        return self._record(f"cos({value})", math.cos(value))

    def tan(self, value: float) -> float:
        return self._record(f"tan({value})", math.tan(value))

    # ── Memory ───────────────────────────────────────────────────────

    def memory_store(self, value: float) -> None:
        self._memory = value

    def memory_recall(self) -> float:
        return self._memory

    def memory_add(self, value: float) -> None:
        self._memory += value

    def memory_subtract(self, value: float) -> None:
        self._memory -= value

    def memory_clear(self) -> None:
        self._memory = 0.0

    # ── Expression evaluator ─────────────────────────────────────────

    def evaluate(self, expression: str) -> float:
        """Safely evaluate a mathematical expression string.

        Supports +, -, *, /, **, %, and parentheses using Python syntax.
        Only allows numeric literals and math operators for safety.
        """
        allowed_names = {
            "abs": abs,
            "round": round,
            "sqrt": math.sqrt,
            "sin": math.sin,
            "cos": math.cos,
            "tan": math.tan,
            "log": math.log10,
            "ln": math.log,
            "pi": math.pi,
            "e": math.e,
        }

        try:
            code = compile(expression, "<calculator>", "eval")
            for name in code.co_names:
                if name not in allowed_names:
                    raise CalculatorError(f"Disallowed name: {name}")
            result = eval(code, {"__builtins__": {}}, allowed_names)
            return self._record(expression, float(result))
        except CalculatorError:
            raise
        except ZeroDivisionError:
            raise CalculatorError("Division by zero")
        except Exception as exc:
            raise CalculatorError(f"Invalid expression: {exc}") from exc
