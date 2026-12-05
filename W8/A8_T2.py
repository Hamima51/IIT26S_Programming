import A8_T2_lib as lib


def showOptions() -> None:
    print("Options:")
    print("1 - Add")
    print("2 - Subtract")
    print("3 - Multiply")
    print("4 - Divide")
    print("0 - Exit")
    return None


def askChoice() -> int:
    choice = input("Your choice: ")
    if choice.isnumeric():
        return int(choice)
    return -1


def askValue(PPrompt: str) -> float:
    return float(input(PPrompt))


def main() -> None:
    print("Program starting.")
    while True:
        showOptions()
        choice = askChoice()
        if choice == 1:
            a = askValue("Insert first addend value: ")
            b = askValue("Insert second addend value: ")
            print("{} + {} = {}".format(a, b, lib.add(a, b)))
        elif choice == 2:
            a = askValue("Insert minuend value: ")
            b = askValue("Insert subtrahend value: ")
            print("{} - {} = {}".format(a, b, lib.subtract(a, b)))
        elif choice == 3:
            a = askValue("Insert multiplicant value: ")
            b = askValue("Insert multiplier value: ")
            print("{} * {} = {}".format(a, b, lib.multiply(a, b)))
        elif choice == 4:
            a = askValue("Insert dividend value: ")
            b = askValue("Insert divisor value: ")
            if b == 0:
                print("Cannot divide by zero!")
            else:
                print("{} / {} = {}".format(a, b, lib.divide(a, b)))
        elif choice == 0:
            print("Exiting program.")
            break
        else:
            print("Unknown option!")
    print("Program ending.")
    return None

main()