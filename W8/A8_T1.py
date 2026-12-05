import time


def showOptions() -> None:
    print("Options:")
    print("1 - Set pause duration")
    print("2 - Activate pause")
    print("0 - Exit")
    return None


def askChoice() -> int:
    choice = input("Your choice: ")
    if choice.isnumeric():
        return int(choice)
    return -1


def askDuration() -> float:
    return float(input("Insert pause duration (s): "))


def pause(PDuration: float) -> None:
    print("Pausing for {} seconds.".format(PDuration))
    time.sleep(PDuration)
    print("Unpaused.")
    return None


def main() -> None:
    print("Program starting.")
    duration = 1.0
    while True:
        showOptions()
        choice = askChoice()
        if choice == 1:
            duration = askDuration()
        elif choice == 2:
            pause(duration)
        elif choice == 0:
            print("Exiting program.")
            break
        else:
            print("Unknown option!")
    print("Program ending.")
    return None

main()