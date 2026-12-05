from datetime import datetime
import A8_T4_lib as lib


def showOptions() -> None:
    print("Options:")
    print("1 - Calculate amount of timestamps during year")
    print("2 - Calculate amount of timestamps during month")
    print("3 - Calculate amount of timestamps during weekday")
    print("0 - Exit")
    return None


def askChoice() -> int:
    choice = input("Your choice: ")
    if choice.isnumeric():
        return int(choice)
    return -1


def main() -> None:
    print("Program starting.")
    timestamps: list[datetime] = []
    filename = input("Insert filename: ")
    lib.readTimestamps(filename, timestamps)
    while True:
        showOptions()
        choice = askChoice()
        if choice == 1:
            year = int(input("Insert year: "))
            amount = lib.calculateYears(year, timestamps)
            print("Amount of timestamps during year '{}' is {}".format(year, amount))
        elif choice == 2:
            month = input("Insert month: ")
            amount = lib.calculateMonths(month, timestamps)
            print("Amount of timestamps during month '{}' is {}".format(month, amount))
        elif choice == 3:
            weekday = input("Insert weekday: ")
            amount = lib.calculateWeekdays(weekday, timestamps)
            print("Amount of timestamps during weekday '{}' is {}".format(weekday, amount))
        elif choice == 0:
            print("Exiting program.")
            break
        else:
            print("Unknown option!")
    timestamps.clear()
    print("Program ending.")
    return None

main()