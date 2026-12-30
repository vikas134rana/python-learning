# Lesson 16: *args, **kwargs & Simple Decorators
# Run this file with:  python3 ex16_args_decorators.py
# (No hints — try from memory!)


# TODO 1: Write a function `multiply_all(*args)` that multiplies all given numbers
#   and returns the result. (If no numbers are given, return 1.)
# Test by printing multiply_all(2, 3, 4) -> 24 and multiply_all(5, 10) -> 50.
def multiply_all(*args):
    if not args:
        return 1
    prod = 1
    for n in args:
        prod *= n
    return prod


print(multiply_all(2, 3, 4))
print(multiply_all(5, 10))


# TODO 2: Write a function `build_profile(name, **kwargs)` that returns a dictionary
#   containing "name": name PLUS all extra keyword arguments passed in.
# Test by printing build_profile("Vikas", role="dev", city="Bengaluru")
# (Expected: {'name': 'Vikas', 'role': 'dev', 'city': 'Bengaluru'})
def build_profile(name, **kwargs):
    profile = {"name": name}
    for k, v in kwargs.items():
        profile[k] = v
    return profile


print(build_profile("Vikas", role="dev", city="Bengaluru"))

# TODO 3: Write a simple decorator `announce` that:
#   - prints "Starting..." before calling the wrapped function
#   - calls the function with ANY arguments it receives
#   - prints "Finished!" after calling the function
#   - returns the original function's return value
#
# Apply `@announce` to a function `add(a, b)` that returns a + b,
# then call `print(add(3, 5))` and verify it prints Starting..., Finished!, and 8.


def announce(func):
    def wrapper(*args, **kwargs):
        print("Starting...")
        result = func(*args, **kwargs)
        print("Finished!")
        return result

    return wrapper


@announce
def add(a, b):
    return a + b


print(add(2, 4))
