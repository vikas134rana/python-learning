# Lesson 4: Loops (for, range, while, break, continue)
# Run this file with:  python3 ex04_loops.py
# (No hints — try from memory!)

# TODO 1: Print the numbers 1 to 5 (each on its own line) using a for loop
print("TODO 1:")
for i in range(1,6):
    print(i)


# TODO 2: Print only the even numbers from 2 to 10 (inclusive)
print("TODO 2:")
for i in range(2,11,2):
    print(i)

# TODO 3: Calculate and print the sum of all numbers from 1 to 100
#   (Expected output: 5050)
print("TODO 3:")
sum = 0
for i in range(1,101):
    sum += i
print(sum)


# TODO 4: Countdown with a while loop
# Start at 5, print 5, 4, 3, 2, 1, then print "Go!" after the loop ends
print("TODO 4:")
count = 5
while count > 0:    
    print(count)
    count -= 1
print("Go!")


# TODO 5: Use break and continue
# Loop through numbers 1 to 10:
#   - skip 3 (do not print it)
#   - stop the loop completely when the number reaches 7 (do not print 7 or above)
#   - print all other numbers (Expected: 1, 2, 4, 5, 6)
print("TODO 5:")
for i in range(1,11):
    if i == 3:
        continue
    if i == 7:
        break
    print(i)