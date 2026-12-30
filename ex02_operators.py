# Lesson 2: Basic Operators
# Run this file with:  python3 ex02_operators.py
# (No hints — try from memory!)

a = 15
b = 4

# TODO 1: Print the result of:
#   - adding a and b
print(a+b)

#   - dividing a by b (decimal result)
print(a/b)

#   - whole-number division of a by b
print(a//b)

#   - remainder when a is divided by b
print(a%b)

#   - a to the power of 2
print(a**b)

# TODO 2: Compare a and b — print True/False for:
#   - a is equal to b
print(a==b)

#   - a is greater than b
print(a>b)

# TODO 3: Logical checks
age = 25
has_ticket = True

# Print whether age is at least 18 AND has_ticket is true
print(age>=18 and has_ticket == True)

# Print the opposite of has_ticket
print(not has_ticket)


# TODO 4: Counter
# Start count at 0, increase it by 1 using the shorthand operator, and print it
count = 0
count += 1
print(count)
