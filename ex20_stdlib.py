# Lesson 20: Everyday Standard Library
# Run this file with:  python ex20_stdlib.py
# (No hints — try from memory / notes!)

# TODO 1 (datetime):
#   - Print today's date
#   - Print the date 10 days from today
#   - Parse the string "2026-01-15" into a date/datetime object and print its year
from datetime import date, datetime, timedelta

print(date.today())
print(datetime.today() + timedelta(10))
print(date.strptime("2026-01-15", "%Y-%m-%d").year)

# TODO 2 (Counter):
#   - Count how many times each language appears in `langs`
#   - Print the counts AND the top 2 most common languages
langs = ["python", "java", "python", "go", "python", "java"]
from collections import Counter

count = Counter(langs)
print(count)
print(count.most_common(2))

# TODO 3 (defaultdict):
#   - Group these (role, name) pairs into a dict mapping role -> list of names
#   - Print the grouped result
#   (Expected: {'backend': ['Vikas', 'Rahul'], 'frontend': ['Priya']})
members = [("backend", "Vikas"), ("frontend", "Priya"), ("backend", "Rahul")]
from collections import defaultdict

group = defaultdict(list)
for role, name in members:
    group[role].append(name)

print(group)

# TODO 4 (Decimal):
#   - Print 0.1 + 0.2 using regular floats
#   - Print 0.1 + 0.2 using exact decimal arithmetic (Expected: 0.3)
from decimal import Decimal

print(0.1 + 0.2)
sum = Decimal("0.1") + Decimal("0.2")
print(sum)

# TODO 5 (logging):
#   - Configure logging at INFO level with format "%(levelname)s: %(message)s"
#   - Create a module logger and log one INFO message and one WARNING message
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)

logger.info("info log level test")
logger.warning("warn log level test")


# TODO 6 (re):
#   - Extract all numbers from `text` as a list (Expected: ['42', '2026', '9'])
#   - Replace all digits in "Card: 1234-5678" with "*" and print the masked string
text = "Order 42 placed in 2026 with 9 items"
import re

print(re.findall(r"\d+", text))
print(re.sub(r"\d", "*", "Card: 1234-5678"))
