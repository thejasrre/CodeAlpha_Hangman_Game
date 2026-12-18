import random
import time

word_hints = {
    "python": "A popular programming language",
    "coding": "Writing instructions for computers",
    "laptop": "A portable computer",
    "program": "A set of computer instructions",
    "developer": "A person who creates software"
}

player_name = input("Enter your name: ")

while True:

    secret_word = random.choice(list(word_hints.keys()))
    hint = word_hints[secret_word]

    guessed_letters = []
    attempts = 6
    score = 0

    start_time = time.time()

    print("\n================================")
    print("Welcome to Hangman Game,", player_name)
    print("================================")
    print("Hint:", hint)
    print("Let's play Hangman!")

    while attempts > 0:

        display_word = ""

        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter
            else:
                display_word += "_"

        print("\nWord:", display_word)
        print("Attempts left:", attempts)
        print("Guessed letters:", guessed_letters)

        if "_" not in display_word:
            print("Congratulations! You won!")
            break

        guess = input("Guess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed this letter!")

        elif guess in secret_word:
            guessed_letters.append(guess)
            score += 10
            print("Correct guess! +10 points")

        else:
            attempts -= 1
            score -= 5
            guessed_letters.append(guess)
            print("Wrong guess! -5 points")

    if attempts == 0:
        print("Game Over!")
        print("The word was:", secret_word)

    end_time = time.time()
    total_time = round(end_time - start_time)

    if "_" not in display_word:
        result = "YOU WON!"
    else:
        result = "YOU LOST!"

    print("\n================================")
    print("          GAME RESULT")
    print("================================")
    print("Player:", player_name)
    print("Result:", result)
    print("Final Score:", score)
    print("Time Taken:", total_time, "seconds")
    print("================================")

    play_again = input("\nDo you want to play again? (yes/no): ").lower().strip()

    if play_again != "yes":
        print("\nThank you for playing,", player_name)
        print("Game closed!")
        break