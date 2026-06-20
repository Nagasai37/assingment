

# Program to count special employee IDs

# Take input from user
n = int(input("Enter the range limit (n): "))

# A number is special if divisible by both 3 and 5 → divisible by 15
count = 0
for i in range(1, n + 1):
    if i % 15 == 0:
        count += 1

print("Number of special employee IDs between 1 and", n, "is:", count)
