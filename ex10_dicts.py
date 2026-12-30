# Lesson 10: Dictionaries
# Run this file with:  python3 ex10_dicts.py
# (No hints — try from memory!)

# TODO 1: Create a dictionary named `employee` with:
#   - name: "Vikas"
#   - role: "Java Dev"
#   - years: 9
employee = {"name": "Vikas", "role": "Java Dev", "years": 9}


# TODO 2: Update `role` to "Java + Python Dev", and add a new key `active` set to True.
# Print the updated dictionary.
employee["role"] = "Java + Python Dev"
employee["active"] = True
print(employee)

# TODO 3: Safely look up the key `department` with a default value of "Engineering"
# (without crashing if it doesn't exist), and print it.
print(employee.get("department", "Engineering"))

# TODO 4: Check if the key `years` exists in `employee` and print True/False.
print("years" in employee)

# TODO 5: Loop through `employee` and print each key and value like:
#   name -> Vikas
for k, v in employee.items():
    print(f"{k} -> {v}")

# TODO 6: Word counter (classic interview / real-world pattern!)
# Count how many times each word appears in `words`, store in a dict, and print it.
# Expected: {'python': 3, 'java': 2, 'go': 1}
words = ["python", "java", "python", "go", "java", "python"]
count = dict()
for word in words:
    count[word] = count.get(word, 0) + 1
print(count)
