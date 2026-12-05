def showOptions() -> None:
    print("Options:")
    print("1 - Insert line")
    print("2 - Save lines")
    print("0 - Exit")
    return None


def askChoice() -> int:
    choice = input("Your choice: ")
    if choice.isnumeric():
        return int(choice)
    return -1


def saveLines(PLines: list[str]) -> None:
    filename = input("Insert filename: ")
    with open(filename, "w") as file:
        for line in PLines:
            file.write(line + "\n")
    return None


def handleInterrupt(PLines: list[str]) -> None:
    if len(PLines) == 0:
        print("Keyboard interrupt! Program closing suddenly.")
        return None
    print("Keyboard interrupt and unsaved progress!")
    answer = input("Save before quit(y/n)?: ")
    if answer.lower() == "y":
        saveLines(PLines)
    return None


def main() -> None:
    print("Program starting.")
    lines: list[str] = []
    try:
        while True:
            showOptions()
            choice = askChoice()
            if choice == 1:
                lines.append(input("Insert text: "))
            elif choice == 2:
                saveLines(lines)
            elif choice == 0:
                print("Exiting program.")
                break
            else:
                print("Unknown option!")
    except KeyboardInterrupt:
        handleInterrupt(lines)
    lines.clear()
    print("Program ending.")
    return None

main()