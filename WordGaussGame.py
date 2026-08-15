import random

WORDS = ["apple", "banana", "mango", "orange", "grapes", "papaya"]

def choose_word():
    return random.choice(WORDS)

def display_word(word, guessed):
    return " ".join([letter if letter in guessed else "_" for letter in word])

def play_game():
    word = choose_word()
    guessed = []
    wrong_guesses = 0
    max_attempts = 6

    print("Welcome to Hangman!")
    print("Hint: The word is a fruit.")
    print(f"The word has {len(word)} letters.\n")

    while wrong_guesses < max_attempts:
        print("Word:", display_word(word, guessed))
        print("Guessed letters:", " ".join(guessed))
        print(f"Attempts left: {max_attempts - wrong_guesses}\n")

        if set(word).issubset(set(guessed)):
            print("🎉 Congratulations! You won!")
            print("The fruit was:", word)
            break

        guess = input("Guess a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter one valid letter.\n")
            continue

        if guess in guessed:
            print("You already guessed that letter.\n")
            continue

        guessed.append(guess)

        if guess in word:
            print("✅ Correct guess!\n")
        else:
            wrong_guesses += 1
            print("❌ Wrong guess!\n")

    else:
        print("💀 Game Over!")
        print("The fruit was:", word)

def main():
    while True:
        play_game()
        replay = input("\nDo you want to play again? (y/n): ").lower()
        if replay != "y":
            print("Thanks for playing Hangman! Goodbye 👋")
            break

if __name__ == "__main__":
    main()
