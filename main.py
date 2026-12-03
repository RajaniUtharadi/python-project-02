import random
import string
from collections import Counter
def guessing_game():
    print("\n--- NUMBER GUESSING GAME ---")

    secret_number = random.randint(1, 100)
    attempts = 5
    score = 100

    while attempts > 0:
        try:
            guess = int(input("Guess a number (1-100): "))

            if guess < 1 or guess > 100:
                print("Enter a number between 1 and 100.")
                continue

            attempts -= 1

            if guess == secret_number:
                print("Congratulations! Correct guess!")
                print("Your score:", score)
                return

            elif guess > secret_number:
                print("Too High!")

            else:
                print("Too Low!")

            score -= 20
            print("Attempts remaining:", attempts)

        except ValueError:
            print("Please enter a valid number.")

    print("Game Over!")
    print("Correct number was:", secret_number)
    print("Your score: 0")

# Word Frequency Counter
def count_words():
    print("\n--- WORD FREQUENCY COUNTER ---")

    filename = input("Enter text filename: ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read().lower()

        # Remove punctuation
        text = text.translate(
            str.maketrans("", "", string.punctuation)
        )

        # Split text into words
        words = text.split()

        # Count word frequencies
        word_counts = Counter(words)

        print("\nTotal words:", len(words))
        print("Unique words:", len(word_counts))

        print("\nTop 10 Most Common Words")
        print("------------------------")

        for word, count in word_counts.most_common(10):
            print(f"{word:<15} {count:>5}")

        if not words:
            print("The file is empty.")

    except FileNotFoundError:
        print("File not found! Please check the filename.")

# Main Menu
def main():
    while True:
        print("\n===== PYTHON PROJECT 02 =====")
        print("1. Number Guessing Game")
        print("2. Word Frequency Counter")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            guessing_game()

        elif choice == "2":
            count_words()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Try again.")


# Start the program
if __name__ == "__main__":
    main()

