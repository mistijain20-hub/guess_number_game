from art import wel
import random

print(wel)

def random_guessing_game():
    secret_no = random.randint(1,101)

    attempts = 0
    max_attempts = 10

    print(f"Welcome to the Guess Number Game")
    print(f"Guess the number between 1 to 100")
    print(f"You have {max_attempts} number of attempts. Good luck!\n")

    while attempts<max_attempts:
        guess = int(input("Enter number : "))
        attempts+=1

        if guess < secret_no:
            print(f"Too small.\nYou used {attempts}/{max_attempts}.")
        elif guess > secret_no:
            print(f"Too big!\nYou used {attempts}/{max_attempts}.")
        elif guess == secret_no:
            print(f"Correct it. You did it in {attempts}/{max_attempts}")
            break
        
        else:
            print(f"Game over. The number was {secret_no}")

if __name__ =="__main__":
    random_guessing_game()
            
        
   


