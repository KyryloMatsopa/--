import random

# -----------------------------
# Computer choice
# -----------------------------
def computer_makes_choice():
    valid_choices = ['rock', 'paper', 'scissors']
    result = random.choice(valid_choices)
    return result


# -----------------------------
# Game logic
# -----------------------------
def play_rock_paper_scissors(player_choice, comp_choice):
    player_choice = player_choice.lower()
    comp_choice = comp_choice.lower()

    valid_choices = {'rock', 'paper', 'scissors'}

    if player_choice not in valid_choices:
        return "Invalid input"

    # Tie
    if player_choice == comp_choice:
        return "Tie"

    # Rules
    if (
        (player_choice == "rock" and comp_choice == "scissors") or
        (player_choice == "paper" and comp_choice == "rock") or
        (player_choice == "scissors" and comp_choice == "paper")
    ):
        return "Player 1 wins"
    else:
        return "Comp wins"


# -----------------------------
# Multiple rounds
# -----------------------------
def play_multiple_rounds(num_rounds):
    valid_choices = {'rock', 'paper', 'scissors'}

    player_score = 0
    comp_score = 0

    for i in range(1, num_rounds + 1):
        player_choice = input("Enter your choice (rock/paper/scissors): ").lower()

        while player_choice not in valid_choices:
            player_choice = input("Invalid! Enter rock/paper/scissors: ").lower()

        comp_choice = computer_makes_choice()

        result = play_rock_paper_scissors(player_choice, comp_choice)

        print(f"Round {i}: You chose {player_choice}. Computer chose {comp_choice}. {result}\n")

        if result == "Player 1 wins":
            player_score += 1
        elif result == "Comp wins":
            comp_score += 1

    print("FINAL SCORE")
    print("You:", player_score)
    print("Computer:", comp_score)


# -----------------------------
# Run program
# -----------------------------
if __name__ == "__main__":
    num_rounds = int(input("Enter number of rounds: "))
    play_multiple_rounds(num_rounds)