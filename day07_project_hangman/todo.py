# Step 1

# TODO-1 - Randomly choose a database from the database_list and assign it to a variable called chosen_database. Then print it.

# TODO-2 - Ask the user to guess a letter and assign their answer to a variable called guess. Make guess lowercase.

# TODO-3 - Check if the letter the user guessed (guess) is one of the letters in the chosen_word. Print "Right" if it
#  is, "Wrong" if it's not.

#  Step 2

# TODO-1: Create a "placeholder" with the same number of blanks as the chosen_word

# TODO-2: Create a "display" that puts the guess letter in the right positions and _ in the rest of the string.

# Step 3

# TODO - 1
# Use a while loop to let the user guess again.
# The loop should only stop once the user has guessed all the letters in the chosen_word.
# At that point display has no more blanks ("_"). Then you can tell the user they've won.

# TODO - 2

# Update the for loop so that previous guesses are added to the display String.
# At the moment, when the user makes a new guess, the previous guess gets replaced by a "_". We need to fix that by updating the for loop.

# Step 4

# TODO-1: - Create a variable called 'lives' to keep track of the number of lives left.
#  Set 'lives' to equal 6.

# TODO-2: - If guess is not a letter in the chosen_word, Then reduce 'lives' by 1.
#  If lives goes down to 0 then the game should stop and it should print "You lose."

# TODO-3: - print the ASCII art from 'stages'
#  that corresponds to the current number of 'lives' the user has remaining.

# Step 5

# TODO-1:Update the database list to use the database_list from hangman_words.py

# TODO-2:Update the code to use the stages from the file hangman_art.py

# TODO-3:Import the logo from hangman_art.py and print it at the start of the game.

# TODO-4: If the user has entered a letter they've already guessed, print the letter and let them know.
#  We should not deduct a life for this.
#  e.g. You've already guessed a

# TODO-5:If the letter is not in the chosen_word, print out the letter and let them know it's not in the word.
#  e.g. You guessed d, that's not in the word. You lose a life.

#TODO-6: Update the code below to tell the user how many lives they have left.
#  print("****************************<???>/6 LIVES LEFT****************************")

# TODO 7: Update the print statement to give the user the correct word they were trying to guess.
#  e.g. IT WAS <Correct Word>! YOU LOSE