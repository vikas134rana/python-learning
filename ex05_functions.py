# Lesson 5: Functions (def, parameters, return, default values)
# Run this file with:  python3 ex05_functions.py
# (No hints — try from memory!)


# TODO 1: Create a function named `add` that takes two numbers and RETURNS their sum.
# Then call it with 10 and 25 and print the result. (Expected: 35)
def add(a, b):
    return a + b


print(add(10, 25))

# TODO 2: Create a function named `is_even` that takes a number
# and RETURNS True if it is even, False otherwise.
# Test it by printing the result for 4 and for 7.


def is_even(num):
    return num % 2 == 0


print(is_even(4))
print(is_even(7))


# TODO 3: Create a function named `greet` that takes `name` and `greeting`.
# `greeting` should default to "Hello" if not provided.
# It should RETURN a string like: "Hello, Vikas!"
# Call it once with only "Vikas", and once with "Vikas" and "Good evening", printing both.
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


print(greet("Vikas"))
print(greet("Vikas", "Good evening"))

# TODO 4: Create a function named `factorial` that takes a positive integer n
# and RETURNS n! (e.g., factorial(5) -> 120).
# Call it with 5 and print the result.


def factorial(num):
    prod = 1
    for i in range(2, num + 1):
        prod *= i
    return prod

print(factorial(5))