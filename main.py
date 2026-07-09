import random

# Generate a random number
secret_number = random.randint(1, 100)
attempts = 5

print("🎮 Welcome to the Number Guessing Game!")
print("Guess the number between 1 and 100.")
print("You have 5 chances.")

while attempts > 0:
    print(f"\nRemaining Attempts: {attempts}")
    choice = input("Enter your guess or type 'hint': ").strip().lower()

    if choice == "hint":
        lower = max(1, secret_number - 10)
        upper = min(100, secret_number + 10)
        print(f"💡 Hint: The number lies between {lower} and {upper}.")
        continue

    try:
        guess = int(choice)

        if guess == secret_number:
            print("🎉 Congratulations! You guessed the correct number.")
            break
        elif guess > secret_number:
            print("📉 Your guess is greater than the actual number.")
        else:
            print("📈 Your guess is less than the actual number.")

        attempts -= 1

    except ValueError:
        print("❌ Please enter a valid number or type 'hint'.")

if attempts == 0:
    print(f"\n😢 Game Over! The correct number was {secret_number}.")
