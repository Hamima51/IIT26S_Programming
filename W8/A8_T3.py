def showOptions() -> None:
    print("Options:")
    print("1 - Read values")
    print("2 - Amount of values")
    print("3 - Calculate sum of values")
    print("4 - Calculate average of values")
    print("0 - Exit")
    return None


def askChoice() -> int:
    choice = input("Your choice: ")
    if choice.isnumeric():
        return int(choice)
    return -1


def readValues(PFilename: str, PValues: list[float]) -> None:
    PValues.clear()
    with open(PFilename, "r") as file:
        for line in file:
            row = line.strip()
            if row == "":
                continue
            PValues.append(float(row))
    return None


def calculateSum(PValues: list[float]) -> float:
    return round(sum(PValues), 1)


def calculateAverage(PValues: list[float]) -> float:
    if len(PValues) == 0:
        return 0.0
    return round(sum(PValues) / len(PValues), 1)


def main() -> None:
    print("Program starting.")
    values: list[float] = []
    while True:
        showOptions()
        choice = askChoice()
        if choice == 1:
            filename = input("Insert filename: ")
            readValues(filename, values)
        elif choice == 2:
            print("Amount of values {}".format(len(values)))
        elif choice == 3:
            print("Sum of values {}".format(calculateSum(values)))
        elif choice == 4:
            print("Average of values {}".format(calculateAverage(values)))
        elif choice == 0:
            print("Exiting program.")
            break
        else:
            print("Unknown option!")
    values.clear()
    print("Program ending.")
    return None

main()