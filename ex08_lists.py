# Lesson 8: Lists
# Run this file with:  python3 ex08_lists.py
# (No hints — try from memory!)

# TODO 1: Create a list named `scores` with the numbers: 85, 92, 78, 90, 88
scores = [85, 92, 78, 90, 88]

# TODO 2: Add 95 to the end of `scores`, then remove 78 from it.
# Print the updated list and its length.
scores.append(95)
scores.remove(78)
print(scores)
print(len(scores))

# TODO 3: Print the first score, the last score, the highest score,
# the lowest score, and the average score.
print(scores[0])
print(scores[-1])
print(max(scores))
print(min(scores))
print(sum(scores)/len(scores))


# TODO 4: Check if 92 is in `scores` and print True/False.
print(92 in scores)

# TODO 5: Loop through `scores` and print only the scores that are 90 or above.
for score in scores:
    if score >= 90:
        print(score)

# TODO 6: Sort `scores` in ascending order and print the list.
scores.sort()
print(scores)
