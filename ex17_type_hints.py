# Lesson 17: Type Hints & __main__ Guard
# Run this file with:  python3 ex17_type_hints.py
# (No hints — try from memory!)


# TODO 1: Add full type hints (parameters AND return type) to these 3 functions:
#   - `full_name`: takes first (string) and last (string), returns string
#   - `average`: takes nums (list of floats), returns float (return 0.0 if empty)
#   - `find_email`: takes users (dict mapping string -> string) and username (string),
#     returns string OR None (use safe lookup!)
def full_name(first: str, last: str) -> str:
    return first + " " + last


def average(nums: list[float]) -> float:
    if not nums:
        return 0.0
    return sum(nums) / len(nums)


def find_email(users: dict[str, str], username: str) -> str | None:
    return users.get(username)


# TODO 2: Put ALL test print calls inside the entry-point guard so that
#   importing this file from another script prints NOTHING!
#   Test:
#     - full_name("Vikas", "Sharma")
#     - average([10.0, 20.0, 30.0]) and average([])
#     - find_email({"vikas": "v@example.com"}, "vikas")
#     - find_email({"vikas": "v@example.com"}, "unknown")
#
#   Bonus check: also try calling full_name(123, 456) — watch what Python does!

if __name__ == "__main__":
    print(full_name("Vikas", "Sharma"))
    print(average([10.0, 20.0, 30.0]))
    print(average([]))
    print(find_email({"vikas": "v@example.com"}, "vikas"))
    print(find_email({"vikas": "v@example.com"}, "unknown"))
