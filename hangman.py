import random

words = ["python","data","code","alpha"]
word = random.choice(words)

guessed = ""
tries = 6

while tries > 0:
    failed = 0

    for letter in word:
        if letter in guessed:
            print(letter,end=" ")
        else:
            print("_",end=" ")
            failed += 1

    print()

    if failed == 0:
        print("You won!")
        break

    guess = input("Guess a letter: ")
    guessed += guess

    if guess not in word:
        tries -= 1
        print("Wrong guess. Tries left:", tries)

if tries == 0:
    print("You lost. Word was:", word)