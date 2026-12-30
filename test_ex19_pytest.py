# Lesson 19: pytest (Python's JUnit)
#
# First, install pytest inside your active .venv:
#   source .venv/bin/activate
#   python -m pip install pytest
#
# Run tests with:
#   python -m pytest test_ex19_pytest.py -v
#
# (No hints — try from memory / notes!)

# TODO 1: Import:
#   - pytest
#   - `double` from `mini_app.calc`
#   - `hello` from `mini_app.greeter`
#   - `average` and `find_email` from `ex17_type_hints`
import pytest
from mini_app.calc import double
from mini_app.greeter import hello
from ex17_type_hints import average, find_email


# TODO 2: Write a simple test `test_hello` that checks:
#   - hello("Vikas") returns "Hello, Vikas!"
def test_hello():
    assert hello("Vikas") == "Hello, Vikas!"


# TODO 3: Write a parameterized test `test_double` covering at least 3 cases:
#   (2 -> 4), (0 -> 0), (-3 -> -6)
@pytest.mark.parametrize("n,expected", [(2, 4), (0, 0), (-3, -6)])
def test_double(n, expected):
    assert double(n) == expected


# TODO 4: Write a fixture `users` that returns {"vikas": "v@example.com", "priya": "p@example.com"}.
# Then write two tests that use that fixture:
#   - `test_find_existing_email` (checks "vikas")
#   - `test_find_missing_email` (checks "unknown" returns None)


@pytest.fixture
def users():
    return {"vikas": "v@example.com", "priya": "p@example.com"}


def test_find_existing_email(users):
    assert find_email(users, "vikas") == "v@example.com"


def test_find_missing_email(users):
    assert find_email(users, "unknown") is None


# TODO 5: Write a test `test_invalid_int_raises` that verifies converting "abc" to int
#   raises a ValueError.


def test_invalid_int_raises():
    with pytest.raises(ValueError):
        int("abc")


# TODO 6: Write a test `test_average_empty` that verifies average([]) returns 0.0
#   and average([10.0, 20.0, 30.0]) returns 20.0.
@pytest.mark.parametrize("nums,expected", [([], 0.0), ([10.0, 20.0, 30.0], 20.0)])
def test_average_empty(nums, expected):
    assert average(nums) == expected
