from art import wel
import random

print(wel)

def random_guessing_game():
    secret_no = random.randint(1,101)

    attempts = 0
    max_attempts = 10

    name= input("Enter your name : ")
    print(f"Welcome {name} to the Guess Number Game")
    print(f"Guess the number between 1 to 100")
    print(f"You have {max_attempts} number of attempts. Good luck!\n")

    while attempts<max_attempts:
        try:
            guess = int(input("Enter number : "))
            attempts+=1
        except ValueError:
            print(f"Please type a number!")
            continue
        
        if guess<0 or guess>100:
            print(f"Please type number between 1 to 100")
            continue
        if guess < secret_no:
            print(f"Too small.\nYou used {attempts}/{max_attempts}.")
        elif guess > secret_no:
            print(f"Too big!\nYou used {attempts}/{max_attempts}.")
        elif guess == secret_no:
            print(f"Weldone {name}. You did it in {attempts}/{max_attempts} attempts.")
            break
        
    else: 
        print(f"Game over. The number was {secret_no}")

if __name__ =="__main__":
    random_guessing_game()
            
        
   


