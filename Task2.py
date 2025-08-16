# Number Guessing Game
import random

def play():
    print("🎯 I'm thinking of a number between 1 and 100.")
    secret = random.randint(1, 100)
    attempts = 0

    while True:
        guess_str = input("Your guess: ").strip()
        if not guess_str.isdigit():
            print("Please enter a whole number 1–100.")
            continue

        guess = int(guess_str)
        if not 1 <= guess <= 100:
            print("Keep it between 1 and 100!")
            continue

        attempts += 1

        if guess < secret:
            print("Too low! 📉")
        elif guess > secret:
            print("Too high! 📈")
        else:
            print(f"✅ Correct! The number was {secret}. You got it in {attempts} tries.")
            break

def main():
    while True:
        play()
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break

if __name__ == "__main__":
    main()
