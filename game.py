import random

user_score = 0
computer_score = 0

while True:

    user_choice = input("Please choose rock, paper, or scissors: ").lower()

    computer_choice = random.choice(['rock', 'paper', 'scissors'])

    if user_choice == computer_choice:
        print("It's a tie!")
        print("You chose", user_choice, ". Computer chose", computer_choice)

    elif user_choice == 'rock' and computer_choice == 'scissors':
        print("You win! You chose", user_choice, ". Computer chose", computer_choice)
        user_score += 1

    elif user_choice == 'paper' and computer_choice == 'rock':
        print("You win! You chose", user_choice, ". Computer chose", computer_choice)
        user_score += 1

    elif user_choice == 'scissors' and computer_choice == 'paper':
        print("You win! You chose", user_choice, ". Computer chose", computer_choice)
        user_score += 1

    elif user_choice in ['rock', 'paper', 'scissors']:
        print("You lose! You chose", user_choice, ". Computer chose", computer_choice)
        computer_score += 1

    else:
        print("Invalid choice! Please enter rock, paper, or scissors.")


    play_again = input("\nDo you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thanks for playing!")
        print("\nYour score:", user_score)
        print("Computer score:", computer_score)
        break