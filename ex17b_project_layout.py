# Lesson 17B: Hands-On Virtual Environment (.venv) & Package Layout
# (No hints — try from memory / notes!)
#
# TODO 1: Create and activate a virtual environment in this folder:
#   - create a venv named `.venv`
#   - activate it (macOS/Linux)
#   - check `which python` and `python --version` (notice `python` works now!)
#
# TODO 2: Create a mini Python package inside this folder:
#   mini_app/
#     __init__.py          (can be empty!)
#     greeter.py           (define a function `hello(name: str) -> str` that returns f"Hello, {name}!")
#     calc.py              (define a function `double(n: int) -> int` that returns n * 2)
#
# TODO 3: Import `hello` and `double` from your `mini_app` package right here below,
#   and call them inside the `__main__` guard so:
#     - printing `hello("Vikas")` gives "Hello, Vikas!"
#     - printing `double(21)` gives 42

from mini_app import calc, greeter
print(greeter.hello("Vikas"))
print(calc.double(21))
#
# TODO 4: Run this file using `python ex17b_project_layout.py` (inside your active `.venv`).
#   (Bonus: create a tiny `pyproject.toml` with `[project]`, `name = "mini-app"`,
#    `version = "0.1.0"`, `requires-python = ">=3.11"`.)
#
# Write your code for TODO 3 below:
