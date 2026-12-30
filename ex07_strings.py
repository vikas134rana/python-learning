# Lesson 7: Strings (indexing, slicing & common methods)
# Run this file with:  python3 ex07_strings.py
# (No hints — try from memory!)

text = "  Python is Awesome  "

# TODO 1: Clean leading and trailing spaces, convert to lowercase, and print it.
#   (Expected: "python is awesome")
text = text.strip().lower()
print(text)

# TODO 2: Print the length of the cleaned string (after stripping spaces).
#   (Expected: 17)
print(len(text))


# TODO 3: From the cleaned string, print:
#   - the first character
#   - the last character
#   - only the word "Python" using slicing
#   - the string reversed
print(text[0])
print(text[-1])
print(text[0:6])
print(text[::-1])

# TODO 4: Check if the word "Awesome" is inside the cleaned string and print True/False.
print("Awesome" in text)

# TODO 5: Split the cleaned string into words, then join them back with "-" between them and print.
#   (Expected: "Python-is-Awesome")
words = text.split(" ")
print("-".join(words))
