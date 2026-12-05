import random

def play_game():
    secret_number = random.randint(1, 50)
    attempts = 0
    print("Welcome to the Number Guessing Game!")
    print("I am thinking of a number between 1 and 50.")

    while True:
        guess = input("\nEnter your guess: ")
        
        # Ensure the user typed a valid number
        if not guess.isdigit():
            print("Please enter a valid whole number.")
            continue

        guess = int(guess)
        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
            break

if __name__ == "__main__":
    play_game()
