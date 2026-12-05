import random
random.seed(1234)

ROCK = 1
PAPER = 2
SCISSORS = 3
NAMES = {ROCK: "rock", PAPER: "paper", SCISSORS: "scissors"}
BOT_NAME = "RPS-3PO"
LINE = "#" * 25
ART = {
    ROCK: ("    _______",
           "---'   ____)",
           "      (_____)",
           "      (_____)",
           "      (____)",
           "---.__(___)"),
    PAPER: ("    _______",
            "---'   ____)____",
            "          ______)",
            "          _______)",
            "         _______)",
            "---.__________)"),
    SCISSORS: ("    _______",
               "---'   ____)____",
               "          ______)",
               "       __________)",
               "      (____)",
               "---.__(___)"),
}


def showOptions() -> None:
    print("Options:")
    print("1 - Rock")
    print("2 - Paper")
    print("3 - Scissors")
    print("0 - Quit game")
    return None


def askChoice() -> int:
    choice = input("Your choice: ")
    if choice.isnumeric():
        return int(choice)
    return -1


def showChoice(PName: str, PChoice: int) -> None:
    print(LINE)
    print("{} chose {}.".format(PName, NAMES[PChoice]))
    for row in ART[PChoice]:
        print(row)
    return None


def beats(PFirst: int, PSecond: int) -> bool:
    return (PFirst == ROCK and PSecond == SCISSORS) or \
           (PFirst == PAPER and PSecond == ROCK) or \
           (PFirst == SCISSORS and PSecond == PAPER)


def playRound(PPlayer: str, PChoice: int, PScores: list[int]) -> None:
    # PScores: [player wins, player losses, draws]
    botChoice = random.randint(1, 3)
    print("Rock! Paper! Scissors! Shoot!\n")
    showChoice(PPlayer, PChoice)
    showChoice(BOT_NAME, botChoice)
    print(LINE)
    if PChoice == botChoice:
        print("Draw! Both players chose {}.".format(NAMES[PChoice]))
        PScores[2] += 1
    elif beats(PChoice, botChoice):
        print("{} {} beats {} {}.".format(PPlayer, NAMES[PChoice], BOT_NAME, NAMES[botChoice]))
        PScores[0] += 1
    else:
        print("{} {} beats {} {}.".format(BOT_NAME, NAMES[botChoice], PPlayer, NAMES[PChoice]))
        PScores[1] += 1
    return None


def showResults(PPlayer: str, PScores: list[int]) -> None:
    print("Results:")
    print("{} - wins ({}), losses ({}), draws ({})".format(PPlayer, PScores[0], PScores[1], PScores[2]))
    print("{} - wins ({}), losses ({}), draws ({})".format(BOT_NAME, PScores[1], PScores[0], PScores[2]))
    return None


def main() -> None:
    print("Program starting.")
    print("Welcome to the rock-paper-scissors game!")
    player = input("Insert player name: ")
    print("Welcome {}!".format(player))
    print("Your opponent is {}.".format(BOT_NAME))
    print("Game starts...")
    scores: list[int] = [0, 0, 0]
    while True:
        showOptions()
        choice = askChoice()
        if choice in (ROCK, PAPER, SCISSORS):
            playRound(player, choice, scores)
        elif choice == 0:
            showResults(player, scores)
            break
        else:
            print("Unknown option!")
    scores.clear()
    print("Program ending.")
    return None

main()