import random
# guessing game
while True:
    print("WELCOME TO MY GUESSING GAME")
    
    secret_number = random.randint(1, 100)
    max_attempts = 10
    game_won = False
    

    atteps_used = 0
    # This is for difficulty level 
   
    print("A ---------  Advanced level")
    print("B ---------  Intermidiate level")
    print("C ---------  Beginners level")
    Difficulty = input("Choose Difficulty level! ")
    if Difficulty.lower() == "a":
        max_attempts = 5
        
            
    elif Difficulty.lower() == "b":
        max_attempts = 7
    elif Difficulty.lower() == "c":
        max_attempts = 10
    else:
        print("Wrong input.")
        continue
        


    print("Guess the number from the range of 1 - 100")
    print(f"You have {max_attempts} attempts to guess the number")
    print(f"You have used {atteps_used} number of trials already.")

    while atteps_used < max_attempts and not game_won:
        guess = int(input("What is your guess? "))
        atteps_used += 1
        attepts_left = max_attempts - atteps_used

        if guess == secret_number:
            print(f"Congratulations! The number was {secret_number}. You got it in {atteps_used} / {max_attempts} attempts.")
            game_won = True
        elif guess > secret_number:
            print("Too high! Try a lower number.")
        else:
            print("Too low! Try a higher number.")
        
        if not game_won:
            print(f"You have used {atteps_used} / {max_attempts} trials. You have {attepts_left} left.")

    if not game_won:
        print(f"Out of guesses! The number was {secret_number}.")

    again = input("Do you want to play again? (yes/no): ")
    if again.strip().lower() == "no":
        print("Thanks for playing! Goodbye.")
        break
    elif again.strip().lower() == "yes":
        print("Starting a new game...\n")
    else:        
        print("Invalid input. Exiting the game.")
       
