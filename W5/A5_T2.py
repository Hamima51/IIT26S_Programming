def frameWord(PWord: str) -> None:
    border = "*" * (len(PWord) + 4)
    print(border)
    print("* {} *".format(PWord))
    print(border)
    return None


def main() -> None:
    print("Program starting.")
    word = input("Insert word: ")
    frameWord(word)
    print("Program ending.")
    return None

main()