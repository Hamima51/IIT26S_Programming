def main() -> None:
    print("Program starting.")
    first = input("Insert first name: ")
    last = input("Insert last name: ")
    filename = input("Insert filename: ")
    with open(filename, "w") as file:
        file.write(first + "\n")
        file.write(last + "\n")
    print("Program ending.")
    return None

main()