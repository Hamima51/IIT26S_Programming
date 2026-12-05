DELIMITER = ","


def parseIntegers(PText: str, PIntegers: list[int]) -> None:
    if PText.strip() == "":
        return None
    for part in PText.split(DELIMITER):
        value = part.strip()
        try:
            PIntegers.append(int(value))
        except ValueError:
            print('Invalid value "{}" ignored.'.format(value))
    return None


def analyseIntegers(PIntegers: list[int]) -> None:
    if len(PIntegers) == 0:
        print("There are no values to analyze.")
        return None
    total = sum(PIntegers)
    parity = "even" if total % 2 == 0 else "odd"
    print("There are {} integers in the list.".format(len(PIntegers)))
    print("Sum of the integers is {} and it's {}".format(total, parity))
    return None


def main() -> None:
    print("Program starting.")
    text = input("Insert comma separated integers: ")
    integers: list[int] = []
    parseIntegers(text, integers)
    analyseIntegers(integers)
    integers.clear()
    print("Program ending.")
    return None

main()