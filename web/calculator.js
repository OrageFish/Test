(() => {
  "use strict";

  // ── State ───────────────────────────────────────────────────────
  let currentInput = "0";
  let previousInput = "";
  let operator = null;
  let shouldResetDisplay = false;
  let history = [];

  // ── DOM refs ────────────────────────────────────────────────────
  const $result = document.getElementById("result");
  const $expression = document.getElementById("expression");
  const $historyPanel = document.getElementById("historyPanel");
  const $historyList = document.getElementById("historyList");
  const $historyBtn = document.getElementById("historyBtn");

  // ── Helpers ─────────────────────────────────────────────────────

  function formatNumber(n) {
    const num = parseFloat(n);
    if (isNaN(num)) return "Error";
    if (Number.isInteger(num) && Math.abs(num) < 1e15) return num.toLocaleString("en-US");
    if (Math.abs(num) < 0.0001 || Math.abs(num) >= 1e15) return num.toExponential(6);
    return parseFloat(num.toPrecision(12)).toLocaleString("en-US", { maximumFractionDigits: 10 });
  }

  function updateDisplay() {
    $result.textContent = formatNumber(currentInput);
  }

  function flashResult() {
    $result.classList.add("flash");
    setTimeout(() => $result.classList.remove("flash"), 120);
  }

  const OP_SYMBOLS = { "+": "+", "-": "−", "*": "×", "/": "÷" };

  function updateExpression(text) {
    $expression.textContent = text || "";
  }

  // ── Calculator logic ────────────────────────────────────────────

  function calculate(a, b, op) {
    const x = parseFloat(a);
    const y = parseFloat(b);
    switch (op) {
      case "+": return x + y;
      case "-": return x - y;
      case "*": return x * y;
      case "/": return y === 0 ? "Error" : x / y;
      default:  return y;
    }
  }

  function addHistoryEntry(expr, result) {
    history.unshift({ expr, result });
    if (history.length > 50) history.pop();
    renderHistory();
  }

  function renderHistory() {
    $historyList.innerHTML = history
      .map(
        (h) =>
          `<li><span>${h.expr}</span><span class="hist-result">${formatNumber(h.result)}</span></li>`
      )
      .join("");
  }

  // ── Button actions ──────────────────────────────────────────────

  function handleNumber(value) {
    if (shouldResetDisplay) {
      currentInput = value;
      shouldResetDisplay = false;
    } else {
      currentInput = currentInput === "0" ? value : currentInput + value;
    }
    updateDisplay();
  }

  function handleDecimal() {
    if (shouldResetDisplay) {
      currentInput = "0.";
      shouldResetDisplay = false;
    } else if (!currentInput.includes(".")) {
      currentInput += ".";
    }
    updateDisplay();
  }

  function handleOperator(op) {
    if (operator && !shouldResetDisplay) {
      const result = calculate(previousInput, currentInput, operator);
      if (result === "Error") {
        currentInput = "0";
        previousInput = "";
        operator = null;
        $result.textContent = "Error";
        updateExpression("");
        return;
      }
      currentInput = String(result);
    }
    previousInput = currentInput;
    operator = op;
    shouldResetDisplay = true;
    updateExpression(`${formatNumber(previousInput)} ${OP_SYMBOLS[op]}`);
    updateDisplay();
  }

  function handleEquals() {
    if (!operator) return;
    const expr = `${formatNumber(previousInput)} ${OP_SYMBOLS[operator]} ${formatNumber(currentInput)}`;
    const result = calculate(previousInput, currentInput, operator);
    if (result === "Error") {
      currentInput = "0";
      previousInput = "";
      operator = null;
      $result.textContent = "Error";
      updateExpression("");
      return;
    }
    addHistoryEntry(expr, result);
    updateExpression(`${expr} =`);
    currentInput = String(result);
    previousInput = "";
    operator = null;
    shouldResetDisplay = true;
    updateDisplay();
    flashResult();
  }

  function handleClear() {
    currentInput = "0";
    previousInput = "";
    operator = null;
    shouldResetDisplay = false;
    updateDisplay();
    updateExpression("");
  }

  function handleNegate() {
    if (currentInput === "0") return;
    currentInput = String(-parseFloat(currentInput));
    updateDisplay();
  }

  function handlePercent() {
    currentInput = String(parseFloat(currentInput) / 100);
    updateDisplay();
  }

  function handleBackspace() {
    if (shouldResetDisplay) return;
    currentInput = currentInput.length > 1 ? currentInput.slice(0, -1) : "0";
    updateDisplay();
  }

  // ── Event: button clicks ────────────────────────────────────────

  document.querySelector(".buttons").addEventListener("click", (e) => {
    const btn = e.target.closest(".btn");
    if (!btn) return;

    const action = btn.dataset.action;
    const value = btn.dataset.value;

    switch (action) {
      case "number":   handleNumber(value); break;
      case "decimal":  handleDecimal(); break;
      case "operator": handleOperator(value); break;
      case "equals":   handleEquals(); break;
      case "clear":    handleClear(); break;
      case "negate":   handleNegate(); break;
      case "percent":  handlePercent(); break;
    }
  });

  // ── Event: keyboard support ─────────────────────────────────────

  document.addEventListener("keydown", (e) => {
    if (e.key >= "0" && e.key <= "9") handleNumber(e.key);
    else if (e.key === ".") handleDecimal();
    else if (e.key === "+" || e.key === "-") handleOperator(e.key);
    else if (e.key === "*") handleOperator("*");
    else if (e.key === "/") { e.preventDefault(); handleOperator("/"); }
    else if (e.key === "Enter" || e.key === "=") handleEquals();
    else if (e.key === "Escape") handleClear();
    else if (e.key === "Backspace") handleBackspace();
    else if (e.key === "%") handlePercent();
  });

  // ── Event: history toggle ───────────────────────────────────────

  $historyBtn.addEventListener("click", () => {
    $historyPanel.classList.toggle("open");
    $historyBtn.textContent = $historyPanel.classList.contains("open")
      ? "History ▴"
      : "History ▾";
  });
})();
