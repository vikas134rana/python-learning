# Lesson 11: List & Dict Comprehensions
# Run this file with:  python3 ex11_comprehensions.py
# (No hints — try from memory!)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
words = ["java", "python", "go", "rust", "javascript"]

# TODO 1: Using a list comprehension, create a list of all numbers doubled
# and print it. (Expected: [2, 4, 6, 8, 10, 12, 14, 16, 18, 20])
double_numbers = [n * 2 for n in numbers]
print(double_numbers)


# TODO 2: Using a list comprehension, create a list of ONLY the odd numbers
# from `numbers` and print it. (Expected: [1, 3, 5, 7, 9])
odd_numbers = [n for n in numbers if n % 2 != 0]
print(odd_numbers)

# TODO 3: Using a list comprehension, create a list of the squares of ONLY the even numbers
# from `numbers` and print it. (Expected: [4, 16, 36, 64, 100])
even_numbers = [n * n for n in numbers if n % 2 == 0]
print(even_numbers)

# TODO 4: Using a list comprehension, convert all words longer than 3 characters
# to UPPERCASE and print the list. (Expected: ['JAVA', 'PYTHON', 'RUST', 'JAVASCRIPT'])
upper_words = [w.upper() for w in words if len(w) > 3]
print(upper_words)

# TODO 5: Using a dict comprehension, create a dictionary mapping each word
# in `words` to its length, and print it.
# (Expected: {'java': 4, 'python': 6, 'go': 2, 'rust': 4, 'javascript': 10})
len_words_dict = {w: len(w) for w in words}
print(len_words_dict)
