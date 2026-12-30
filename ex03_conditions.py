# Lesson 3: Conditions (if, elif, else) & Indentation
# Run this file with:  python3 ex03_conditions.py
# (No hints — try from memory!)

# TODO 1: Temperature check
# Given temperature, print:
#   - "Hot" if temperature is 30 or more
#   - "Warm" if temperature is 20 or more (but less than 30)
#   - "Cold" otherwise
temperature = 24

if temperature > 30:
    print("Hot")
elif temperature > 20:
    print("warm")
else:
    print("Cold")


# TODO 2: Even or Odd
# Given number, print "Even" if it is divisible by 2, otherwise print "Odd"
number = 17
if number%2==0:
    print("Even")
else:
    print("Odd")


# TODO 3: Movie entry check
# A person can enter if:
#   - they are at least 18 AND have a ticket  -> print "Allowed"
#   - otherwise if they are under 18 AND with a parent -> print "Allowed with parent"
#   - otherwise -> print "Denied"
age = 15
has_ticket = False
with_parent = True

if age >= 18 and has_ticket:
    print("Allowed")
elif age < 18 and with_parent:    
    print("Allowed with parent")
else:    
    print("Denied")

