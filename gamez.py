import random
import time
wins = 0

def show_menu():
    print("Choose a game:")
    print("1. Number Guesser")
    print("2. Rock, Paper, Scissors")
    print("3. Dice")
    choice = input("Enter your choice (1-3):")
    return choice

def number_guesser():
    global wins # add gobal to a varible that is declared outside function
    print("Game picked: Number Guesser")
    lives = 5
    secret_number = random.randrange(1,11)
    guess = None

    while guess != secret_number and lives > 0:
        guess = int(input(f"pick a number between 1-10. you have {lives} left: "))
        try:
            if guess == secret_number:
                print("correct!")
                break
            elif guess < secret_number: 
                print("too low")
                lives -= 1
            elif guess > secret_number:
                print("too high")
                lives -= 1
        except ValueError: #to check if the input is a number out of range or not a number
            print("incorrect input")

    if lives == 0 and guess != secret_number:
        print(f"out of lives, the secret number was {secret_number}")
    elif lives > 0 and guess == secret_number:
        wins += 1
        

def rock_papper_scissors(): # does not have a proper way to check if player input is spelt correctly. could cause the player to get a point even when they shouldn't
    global wins
    print("Game picked: Rock, Papper, scissors. First to 3 wins")
    player_points = 0
    computer_points = 0

    rosambo = ("rock", "papper", "scissors", "shoe!")
    computer_pick = None
    player_pick = None
    
    while player_points < 3 and computer_points < 3:
        computer_pick = rosambo[random.randrange(1, 3)]

        print(f"Player's score: {player_points}")
        print(f"Computer's score: {computer_points}")
        player_pick = input("Type in either rock, papper or scissors: ")
        for rps in rosambo:
            print(rps)
            time.sleep(.5)

        print(f"Player picked: {player_pick}")
        print(f"Computer picked: {computer_pick}")

        if player_pick == "rock" and computer_pick == "papper":
            print("computer wins")
            computer_points += 1
        elif player_pick == "papper" and computer_pick == "scissors":
            print("Computer wins")
            computer_points += 1
        elif player_pick == "scissors" and computer_pick == "rock":
            print("computer wins")
            computer_points += 1
        elif player_pick == computer_pick:
            print("tied")
        else:
            print("player wins")
            player_points += 1

    if player_points == 3:
        print(f"you win by {player_points} - {computer_points}")
        wins += 1
    else:
        print(f"you lost by {computer_points} - {player_points}")


def dice_game():
    global wins
    times_thrown = 0
    score = 0
    goal = int(input("Type in the goal to be reached: "))
    guess = int(input("How many rolls to reach it? "))
    while score < goal:
        score += random.randrange(1,6)
        times_thrown += 1
        print(score)
        time.sleep(.1)
    print(f"Dice was thrown: {times_thrown} times")
    if guess == times_thrown:
        wins += 1
        print("You guessed correctly!")
    else:
        print("sorry, but you gussed wrong")


def main():
    while True:
        choice = show_menu()
        if choice == "1":
            number_guesser()
        elif choice == "2":
            rock_papper_scissors()
        elif choice == "3":
            dice_game()
        else:
            print("Invalid choice. Try again.")
        again = input(f"Wins: {wins}. Play another game? (yes/no): ")
        if again.lower() != "yes":
            print("Goodbye")
            break

main()