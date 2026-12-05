def askName() -> str:
    return input("Insert name: ")


def greetUser(PName: str) -> None:
    print("Hello {}!".format(PName))
    return None


def main() -> None:
    print("Program starting.")
    name = askName()
    greetUser(name)
    print("Program ending.")
    return None

main()