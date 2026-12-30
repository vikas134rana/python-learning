# Lesson 14: None, Truthy/Falsy Values & == vs is
# Run this file with:  python3 ex14_none_equality.py
# (No hints — try from memory!)

# TODO 1: Compare two separate lists that contain the same values:
a = [10, 20]
b = [10, 20]
# Print whether they have the same VALUE, and whether they are the exact SAME OBJECT in memory.
print(a == b)
print(a is b)

# TODO 2: Write a function `display_price(price)` that prints:
#   - "No price" if price is None
#   - f"Price: {price}" otherwise (NOTE: price of 0 IS a valid price and MUST print "Price: 0"!)
# Test it with None, 0, and 100.


def display_price(price):
    if price is None:
        print("No price")
    else:
        print(f"Price: {price}")


display_price(None)
display_price(0)
display_price(100)


# TODO 3: Write a function `first_or_default(items, default="empty")` that returns:
#   - the first item if `items` is non-empty (write the check the Pythonic way, not len(...))
#   - `default` otherwise
# Test it by printing the result for ["java", "python"] and for [].
def first_or_default(items, default="empty"):
    if items:
        return items[0]
    else:
        return default


print(first_or_default(["java", "python"]))
print(first_or_default([]))

# TODO 4: List aliasing check (classic Java-style reference behavior!)
# Given `x = [1, 2, 3]`, assign `y = x`, append 4 to `y`,
# then print `x`, `y`, and whether `x` and `y` are the exact same object in memory.
x = [1, 2, 3]
y = x
y.append(4)
print(f"x={x}")
print(f"y={y}")
print(f"x=y{x is y}")
