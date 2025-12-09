import random

def main():
    guessing_game()

def guessing_game():
    # Generate random number between 1 and 20
    secret_number = random.randint(1, 20)
    max_attempts = 5
    attempts = 0
    
    print("Welcome to the Number Guessing Game!")
    print("Enter a number between 1 and 20.")
    print(f"You have {max_attempts} attempts to guess it.\n")
    
    while attempts < max_attempts:
        try:
            guess = int(input(f"Attempt {attempts + 1} - Enter your guess: "))
            
            attempts += 1
            
            # Check the guess
            if guess < secret_number:
                print("Too low!\n")
            elif guess > secret_number:
                print("Too high!\n")
            else:
                print(f"Correct! You guessed it in {attempts} attempt(s)!")
                return
                
        except ValueError:
            print("Invalid input! Please enter a valid number.\n")
            continue
        except Exception as e:
            print(f"An error occurred: {e}\n")
            continue
    
    print(f"Sorry! You've used all {max_attempts} attempts.")
    print(f"The correct number was: {secret_number}")

main()