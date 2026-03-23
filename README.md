# Calculator

A full-featured calculator with two interfaces:

- **Web UI** — a modern, responsive calculator built with vanilla HTML / CSS / JS
- **Python module** — a `Calculator` class with arithmetic, scientific, memory, and expression evaluation

## Web Calculator

Open `web/index.html` in any browser. No build step or dependencies required.

**Features:**
- Basic arithmetic (+, −, ×, ÷)
- Percentage and sign toggle
- Calculation history panel
- Full keyboard support (`0-9`, `+-*/`, `Enter`, `Escape`, `Backspace`)
- Responsive design that works on mobile

## Python Module

### Install dependencies

```bash
pip install -r requirements.txt
```

### Quick start

```python
from calculator import Calculator

calc = Calculator()

calc.add(10, 5)         # 15
calc.divide(10, 3)      # 3.333...
calc.sqrt(144)          # 12.0
calc.evaluate("2**10")  # 1024.0

calc.history            # list of (expression, result) tuples
```

### Available operations

| Category    | Methods                                            |
|-------------|----------------------------------------------------|
| Arithmetic  | `add`, `subtract`, `multiply`, `divide`, `modulo`  |
| Power/Roots | `power`, `sqrt`                                    |
| Percentage  | `percentage`                                       |
| Unary       | `negate`, `absolute`                                |
| Scientific  | `factorial`, `log`, `ln`, `sin`, `cos`, `tan`      |
| Memory      | `memory_store`, `memory_recall`, `memory_add`, `memory_subtract`, `memory_clear` |
| Evaluator   | `evaluate` — safely evaluates expression strings   |

### Run tests

```bash
pytest
```
