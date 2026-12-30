# Lesson 6: Imports
# Run this file with:  python3 ex06_imports.py
# (No hints — try from memory!)

# TODO 1: Import the whole `math` module and print:
#   - the square root of 81
#   - the value of pi
import math 
print(math.sqrt(81))
print(math.pi)

# TODO 2: Import ONLY `randint` from the `random` module,
# then print a random integer between 1 and 10 (inclusive).
from random import randint
print(randint(1,10))

# TODO 3: Import the `datetime` module using an alias (like `dt`)
# and print today's date.
import datetime as dt
print(dt.date.today())


# TODO 4: Import `factorial` from your `ex05_functions.py` file,
# call it with 6, and print the result (Expected: 720).
# Watch the output closely — notice what else gets printed!
from ex05_functions import factorial
print(factorial(6))