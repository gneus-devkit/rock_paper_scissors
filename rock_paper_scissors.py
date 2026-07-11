import random

def computer_choice():
    return random.choice(['rock', 'paper', 'scissors'])

def game():
    user = 0
    computer = 0
    draw = 0
    
    while True:
        user_choice = input("Rock, Paper, or Scissors?\n").lower().strip()
        computer_play = computer_choice()
        if user_choice == computer_play:
            draw += 1
            print(f"Its a draw!!! Try again.\nWins: {user}\nLosses: {computer}\nDraw: {draw}")
            
        elif (user_choice == "rock" and computer_play == "scissors") or (user_choice == "paper" and computer_play == "rock") or (user_choice =="scissors" and computer_play == "paper"):
            user += 1
            print(f"User Wins!!!\nWins: {user}\nLosses: {computer}\nDraw: {draw}")
        elif user_choice not in ("rock", "paper", "scissors"):
            print("Invalid choice. Please choose again.")
        else:
            computer += 1
            print(f"Computer Wins..\nWins: {user}\nLosses: {computer}\nDraw: {draw}")
        
game()