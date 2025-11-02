import random

def number_guessing_game():
    print("Welcome to the Number Guessing Game!")
    
    # Difficulty selection
    print("\nSelect difficulty:") #test
    print("1. Easy (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard (1-200, 5 attempts)")
    
    while True:
        try:
            difficulty = int(input("Enter your choice (1-3): "))
            if difficulty in [1, 2, 3]:
                break
            else:
                print("Please enter 1, 2, or 3.")
        except ValueError:
            print("Please enter a valid number!")
    
    # Set game parameters based on difficulty
    if difficulty == 1:
        max_number = 50
        max_attempts = 10
    elif difficulty == 2:
        max_number = 100
        max_attempts = 7
    else:
        max_number = 200
        max_attempts = 5
    
    # Generate random number
    secret_number = random.randint(1, max_number)
    
    print(f"\nI'm thinking of a number between 1 and {max_number}.")
    print(f"You have {max_attempts} attempts to guess it.")
    
    # Game logic
    attempts = 0
    while attempts < max_attempts:
        try:
            guess = int(input("\nEnter your guess: "))
            attempts += 1
            
            if guess == secret_number:
                print(f"🎉 Congratulations! You guessed it in {attempts} attempts!")
                break
            elif guess < secret_number:
                print("📈 Too low!")
            else:
                print("📉 Too high!")
            
            # Show remaining attempts
            remaining = max_attempts - attempts
            if remaining > 0:
                print(f"Attempts remaining: {remaining}")
            else:
                print(f"\n💀 Game over! The number was {secret_number}.")
                
        except ValueError:
            print("❌ Please enter a valid number!")
    
    # Play again option
    play_again = input("\nWould you like to play again? (y/n): ").lower()
    if play_again == 'y':
        number_guessing_game()
    else:
        print("Thanks for playing!")

# Start the game
if __name__ == "__main__":
    number_guessing_game()