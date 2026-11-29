import random
rock= """    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)"""

paper = """     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)"""

scissors = """    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)"""

def main():
    player_wins = 0
    player_losses = 0
    draws = 0
    
    bot_wins = 0
    bot_losses = 0
    bot_draws = 0
    print("Program starting.")
    print("Welcome to the rock-paper-scissors game!")
    name = input("Insert player name: ")
    print(f"Welcome {name}!")
    print("Your opponent is RPS-3PO.")
    print("Game starts...")

    while True:
        print("\nOptions:\n1 - Rock\n2 - Paper\n3 - Scissors\n0 - Quit game")
        choice = int(input("Your choice: "))
        if choice == 0:
            break

        print("Rock! Paper! Scissors! Shoot!")
        print("\n#########################")
        if choice == 1:
            choice_name = "rock"
            print(f"{name} chose rock.")
            print(rock)
        elif choice == 2:
            choice_name = "paper"
            print(f"{name} chose paper.")
            print(paper)
        elif choice == 3:
            choice_name = "scissors"
            print(f"{name} chose scissors.")
            print(scissors)

        print("\n#########################")

        choiceOpponent = random.randint(1,3)

        if choiceOpponent == 1:
            opponent_name = "rock"
            print("RPS-3PO chose rock.")
            print(rock)
        elif choiceOpponent == 2:
            opponent_name = "paper"
            print("RPS-3PO chose paper.")
            print(paper)
        elif choiceOpponent == 3:
            opponent_name = "scissors"
            print("RPS-3PO chose scissors.")
            print(scissors)

        print("\n#########################")

        if choice == choiceOpponent:
            print(f"Draw! Both players chose {choice_name}.")
            draws += 1
            bot_draws += 1

        elif (choice == 1 and choiceOpponent == 3) or (choice == 2 and choiceOpponent== 1) or (choice == 3 and choiceOpponent == 2):
            print(f"{name} {choice_name} beats RPS-3PO {opponent_name}.")
            player_wins += 1
            bot_losses += 1

        else:
            print(f"RPS-3PO {opponent_name} beats {name} {choice_name}.")
            player_losses += 1
            bot_wins += 1

    print("\nResults:")
    print(f"{name} - wins ({player_wins}), losses ({player_losses}), draws ({draws})")
    print(f"RPS-3PO - wins ({bot_wins}), losses ({bot_losses}), draws ({bot_draws})")
    print("Program ending.")

main()



    

