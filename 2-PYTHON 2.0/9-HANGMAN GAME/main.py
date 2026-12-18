import random

def hangman():
    words = ["python", "hangman", "developer", "algorithm", "jetlearn", "variable"]
    word_to_guess = random.choice(words)
    guessed_word = ["_"] * len(word_to_guess)
    
    max_attempts = 6
    attempts = 0
    guessed_letters = []

    print("Welcome to Hangman! Guess the word one letter at a time.")
    print("Word: " + " ".join(guessed_word))

    while attempts < max_attempts and "_" in guessed_word:
        guess = input("\nEnter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try again.")
            continue

        guessed_letters.append(guess)

        if guess in word_to_guess:
            print("Good guess! '{}' is in the word.".format(guess))
            for i in range(len(word_to_guess)):
                if word_to_guess[i] == guess:
                    guessed_word[i] = guess
        else:
            attempts += 1
            print("Wrong guess! You have {} attempts left.".format(max_attempts - attempts))

        print("Word: "+ " ".join(guessed_word))
        print("Guessed letters:" +  ", ".join(guessed_letters))

    if "_" not in guessed_word:
        print("\nCongratulations! You guessed the word: "+ word_to_guess)
    else:
        print("\nGame Over! The word was: "+ word_to_guess)

hangman()