import random ### Random Library

def GuessGame():
    answer = random.randint(1, 50) ### Generates a random number
    attempts = 7

    print("Welcome to the guessing game")
    print("You have 7 attempts to guess the number between 1 and 50")
    name = input("What is your name: ")

    while attempts > 0: #### Attempts left until zero
        try:
            guess = int(input(f"Hello {name}, please make a guess: "))
        except:
            print("Please enter a valid number.")
            continue

        if guess > answer: ### Too Big
            print("Sorry number is too big")
            attempts -= 1
        elif guess < answer: ### Too small
            print("Sorry number is too small")
            attempts -= 1
        else:                           #### Correct Guess
            print("Ding ding you win!")
            break

        print(f"You have {attempts} attempts left.")

    if attempts == 0: #### End of Game
        print("Sorry get out of here you loser -- Mario")
        print(f"The answer was {answer}")

GuessGame()
