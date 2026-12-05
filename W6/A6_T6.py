LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def rot13(PText: str) -> str:
    result = ""
    for char in PText:
        if char in LOWER_ALPHABETS:
            result += LOWER_ALPHABETS[(LOWER_ALPHABETS.index(char) + 13) % 26]
        elif char in UPPER_ALPHABETS:
            result += UPPER_ALPHABETS[(UPPER_ALPHABETS.index(char) + 13) % 26]
        else:
            result += char
    return result


def collectRows() -> str:
    rows = ""
    while True:
        row = input("Insert row(empty stops): ")
        if row == "":
            break
        rows += row + "\n"
    return rows


def main() -> None:
    print("Program starting.")
    print("Collecting plain text rows for ciphering.")
    ciphered = rot13(collectRows())

    print("Options:")
    print("1 - Show ciphered text")
    print("2 - Save ciphered text")
    choice = input("Your choice: ")

    if choice == "1":
        print("#### Ciphered text ####")
        print(ciphered, end="")
        print("#### Ciphered text ####")
    elif choice == "2":
        filename = input("Insert filename to save: ")
        with open(filename, "w") as file:
            file.write(ciphered)
        print("Ciphered text saved!")
    else:
        print("Unknown option!")
    print("Program ending.")
    return None

main()