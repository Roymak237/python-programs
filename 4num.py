# Welcome message
print("Hey there! Manipulons 4 chiffres de votre choix.Allez let's go.\n")

# We'll store the user's numbers in this list
numbers = []

# Ask the user to enter 4 numbers, one at a time
for i in range(1, 5):
    while True:
        try:
            # Ask for input and convert it to a float (to handle decimals too)
            num = float(input(f"Enter number {i}: "))
            numbers.append(num)
            break  # Break out of the loop if the input is valid
        except ValueError:
            # If the user enters something that's not a number
            print("cest quoi cette ignorance. Try again!")

# Rearrange the numbers from biggest to smallest
numbers.sort(reverse=True)

# Show the reArranged numbers to the user
print(f"\nHere are your numbers in descending order: {numbers}")

# Add all the numbers together
total = sum(numbers)

# Divide the sum by 2
result = total / 2

# Print the final results nicely
print(f"\nThe total sum of the numbers is: {total}")
print(f"And when we divide that by 2, we get: {result}")
