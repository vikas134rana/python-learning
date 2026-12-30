# Lesson 9: Tuples and Sets
# Run this file with:  python3 ex09_tuples_sets.py
# (No hints — try from memory!)

# TODO 1: Create a tuple named `user` with ("Vikas", 33, "India").
# Unpack it into 3 variables (name, age, country) and print a sentence using them.
user = ("Vikas", 33, "India")
name, age, country = user
print(f"my name is {name}. I am {age} years old and lives in {country}")

# TODO 2: Remove duplicates from this list using a set, and print the unique numbers.
numbers = [1, 2, 2, 3, 4, 4, 4, 5]
my_set = set(numbers)
print(my_set)


# TODO 3: Create an empty set named `tags`, add "python" and "java" to it,
# then print the set and its type (to verify it's a set, NOT a dict!).
tags = set()
tags.add("python")
tags.add("java")
print(tags)
print(type(tags))


# TODO 4: Given two sets of skills below, print:
#   - all combined skills (union)
#   - skills in BOTH sets (intersection)
#   - skills ONLY in `backend` (difference)
backend = {"java", "python", "sql", "docker"}
frontend = {"html", "css", "javascript", "python"}

print(backend | frontend)
print(backend & frontend)
print(backend - frontend)