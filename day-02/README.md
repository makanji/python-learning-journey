# Day 2 — Python Data Types and Numerical Operations

## Tip Calculator

A Python learning project that calculates a restaurant tip, adds it to the bill and divides the total equally among a group. The original console program is extended into a browser-based Streamlit application.

## Learning objectives

* Use strings, integers, floats and Boolean values.
* Convert console input using `int()` and `float()`.
* Perform arithmetic operations and percentage calculations.
* Round values and format monetary amounts using f-strings.
* Collect numeric input using Streamlit widgets.

## Example

|Input|Value|
|-|-:|
|Original bill|$100.00|
|Tip percentage|12%|
|Number of people|4|
|Tip amount|$12.00|
|Total bill|$112.00|
|Each person's share|$28.00|

The minimum group size is one, preventing division by zero. The individual share is rounded to two decimal places; in some cases, rounding may cause the sum of the displayed shares to differ slightly from the total.

## Project structure

```text
day-02/
├── Day\_two.ipynb       # Add your existing learning notebook
├── app.py              # Streamlit implementation
├── requirements.txt    # External dependency
├── README.md           # Documentation
└── Makefile            # Optional shortcuts (requires GNU Make)
```

## Run locally

Open the Day 2 folder in VS Code, then open a terminal and execute:

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Use `python3` instead of `python` if that is the Python command on your system. Stop the local server with Ctrl+C.

If Make is installed, the optional Makefile provides `make install` and `make run`.

## 

