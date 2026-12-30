# Lesson 12: Error Handling (try / except / else / finally & raise)
# Run this file with:  python3 ex12_exceptions.py
# (No hints — try from memory!)

# TODO 1: Write a function `safe_divide(a, b)` that returns a / b.
#   - If dividing by zero occurs, return None and print "Cannot divide by zero"
#   - Test it by printing safe_divide(10, 2) and safe_divide(10, 0)


def safe_divide(a, b):
    if b == 0:
        print("Cannot divide by zero")
        return None
    return a / b

print(safe_divide(10,2))
print(safe_divide(10, 0))

# TODO 2: Write a function `to_int(text)` that converts `text` to an integer.
#   - If conversion succeeds, print "Converted successfully" (use the right block!)
#     and return the integer.
#   - If conversion fails (invalid text), print "Invalid number" and return -1.
#   - Always print "Attempt finished" whether it succeeded or failed.
#   - Test it with "42" and "abc", printing the returned values.

def to_int(text):
    try:
        num = int(text)
    except ValueError:
        print("Invalid number")
        return -1
    else:
        print("Converted successfully")
        return num
    finally:
        print("Attempt finished")
        
print(to_int("42"))
print(to_int("abc"))

# TODO 3: Write a function `check_age(age)` that raises a ValueError
#   with message "Age cannot be negative" if age < 0, otherwise returns age.
#   Call check_age(-5) inside error handling, catch the error, and print its message.

def check_age(age):
    if age < 0:
        raise ValueError("Age cannot be negative")
    else:
        return age

try:
    check_age(-5)
except ValueError as e:
    print(e)
