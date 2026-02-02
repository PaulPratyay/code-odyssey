import random
import database_names
import hangman_art

print(hangman_art.logo)

chosen_database = random.choice(database_names.database_list)

print(chosen_database)

db_len = len(chosen_database)

lives = 6

placeholder = ""

for i in range(db_len):
    placeholder += "_"

print("Guess the word: " + placeholder)

hangman_over = False
bucket = []

while not hangman_over:
    print(f"****************************{lives}/6 LIVES LEFT****************************")
    guess_db = input("Guess a letter: ").lower()

    if guess_db in bucket:
        print(f"You have already guessed the letter {guess_db}")

    display = ""

    for letter in chosen_database:
        if letter == guess_db:
            display += letter
            bucket.append(guess_db)
        elif letter in bucket:
            display += letter
        else:
            display += "_"

    print(display)

    if "_" not in display:
        hangman_over = True
        print("You won")

    if guess_db not in chosen_database:
        lives -= 1
        print(f"{guess_db} is not in the word. You lost a life.")
        if lives == 0:
            hangman_over = True
            print(f"The correct word was {chosen_database}. You lose")

    print(hangman_art.stages[lives])
