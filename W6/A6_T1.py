def main() -> None:
    print("Program starting.")
    print("This program can read a file.")
    filename = input("Insert filename: ")
    print('#### START "{}" ####'.format(filename))
    with open(filename, "r") as file:
        for line in file:
            print(line.rstrip("\n"))
    print('#### END "{}" ####'.format(filename))
    print("Program ending.")
    return None

main()