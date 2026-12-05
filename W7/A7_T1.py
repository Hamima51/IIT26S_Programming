def collectIntegers(PIntegers: list[int]) -> None:
    print("Collect positive integers.")
    while True:
        value = int(input("Insert positive integer(negative stops): "))
        if value < 0:
            break
        PIntegers.append(value)
    print("Stopped collecting positive integers.")
    return None


def displayIntegers(PIntegers: list[int]) -> None:
    if len(PIntegers) == 0:
        print("No integers to display.")
        return None
    print("Displaying {} integers:".format(len(PIntegers)))
    for index in range(len(PIntegers)):
        print("- Index {} => Ordinal {} => Integer {}".format(index, index + 1, PIntegers[index]))
    return None


def main() -> None:
    print("Program starting.")
    integers: list[int] = []
    collectIntegers(integers)
    displayIntegers(integers)
    integers.clear()
    print("Program ending.")
    return None

main()