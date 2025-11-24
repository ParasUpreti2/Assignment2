# Program to check whether a number is even or odd

# Taking integer input from the user
number = int(input("Enter a number: "))

# Checking if number is even or odd using if-else
if number % 2 == 0:
    print(f"{number} is an even number")
else:
    print(f"{number} is an odd number")

# task 2

# Program to calculate the sum of integers from 1 to 50

total_sum = 0  # variable to store total sum

# Using a for loop to iterate from 1 to 50
for i in range(1, 51):
    total_sum += i   # adding each value to total_sum

# Displaying the final result
print("The sum of the numbers from 1 to 50 is", total_sum)
