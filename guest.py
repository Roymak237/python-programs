# Secret number
secret_number = 7

# Ask the user to guess the number
guess = int(input("Guess the secret number (between 1 and 10): "))

# Use if...elif...else to check the guess
if guess == secret_number:
    print("🎉 Correct! You guessed the secret number.")
elif guess < secret_number:
    print("Too low! Try a higher number.")
else:
    print("Too high! Try a lower number.")
print (secret_number)