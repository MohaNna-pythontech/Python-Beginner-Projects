import random


def generate_number():
    return random.randint(1, 100)


def play_game():
    secret_number = generate_number()
    attempts = 0
    while True:
        guess = int(input("Guess the number: "))
        attempts += 1
        if guess < secret_number:
            print("Too low!")
        elif guess > secret_number:
            print("Too high!")
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
            break


def main():
    while True:
        play_game()
        choice = input("Do you want to play again? (yes/no): ").lower()
        if choice != "yes":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
