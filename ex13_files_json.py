# Lesson 13: Reading & Writing Files, pathlib.Path, and JSON
# Run this file with:  python3 ex13_files_json.py
# (No hints — try from memory!)

# TODO 1: Write 3 lines of text into a file named "notes.txt":
#   Line 1: Python
#   Line 2: Java
#   Line 3: Go
# (Use utf-8 encoding and make sure the file closes automatically.)
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("Python\nJava\nGo")

# TODO 2: Append one more line to "notes.txt":
#   Line 4: Rust
with open("notes.txt", "a", encoding="utf-8") as f:
    f.write("\nRust")

# TODO 3: Read "notes.txt" line by line and print each line WITHOUT extra blank lines.
with open("notes.txt", "r", encoding="utf-8") as f:
    for lines in f:
        print(lines.strip())


# TODO 4: Using pathlib.Path:
#   - Check if "notes.txt" exists and print True/False
#   - Print its filename stem (without extension) and its suffix (extension)
#   - List all .py files in the current folder (just their names)
from pathlib import Path

p = Path("notes.txt")
print(p.exists())
print(p.stem)
print(p.suffix)

d = Path(".")
for f in d.glob("*.py"):
    print(f)

import json

# TODO 5: Save this dictionary to a file named "profile.json" (indented with 2 spaces):
profile = {"name": "Vikas", "experience": 9, "skills": ["Java", "Python"]}
with open("profile.json", "w", encoding="utf-8") as f:
    json.dump(profile, f, indent=2)

# TODO 6: Read "profile.json" back into a dict,
#   - print the user's name and second skill (Expected: Vikas and Python)
#   - safely read a missing nested key: address -> city, defaulting to "Unknown"
#   - add "SQL" to `skills`, increment `experience` by 1, and save it back to "profile.json"

with open("profile.json", "r", encoding="utf-8") as f:
    profile = json.load(f)

print(profile["name"])
print(profile["skills"][1])
print(profile.get("address", {}).get("city", "Unknown"))
profile["skills"].append("SQL")
profile["experience"] += 1

with open("profile.json", "w", encoding="utf-8") as f:
    json.dump(profile, f, indent=2)


# TODO 7: Parse this broken JSON string safely using error handling,
#   and print "Invalid JSON" if parsing fails.
bad_json = '{"name": "Vikas", broken}'

try:
    json.loads(bad_json)
except json.JSONDecodeError:
    print("Invalid JSON")


# TODO 8: Try to open a file named "does_not_exist.txt" safely,
#   and print "File not found" if it does not exist.
try:
    with open("does_not_exist.txt", "r", encoding="utf-8") as f:
        print(f.name)
except FileNotFoundError:
    print("File not found")
