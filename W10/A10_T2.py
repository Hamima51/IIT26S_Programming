import sys


def readValues(PFilename: str, PValues: list[int]) -> None:
    PValues.clear()
    try:
        with open(PFilename, "r") as file:
            for line in file:
                row = line.strip()
                if row == "":
                    continue
                PValues.append(int(row))
    except (OSError, ValueError) as error:
        print("Error! Couldn't read values: {}".format(error))
        sys.exit(1)
    return None


def sumOfValues(PValues: list[int]) -> int:
    total = 0
    for value in PValues:
        total += value
    return total


def productOfValues(PValues: list[int]) -> int:
    product = 1
    for value in PValues:
        product *= value
    return product


def main() -> None:
    values: list[int] = []
    print("Program starting.")
    filename = input("Insert filename: ")
    readValues(filename, values)
    total = sumOfValues(values)
    product = productOfValues(values)
    print("# --- Sum of numbers --- #")
    print(total)
    print("# --- Sum of numbers --- #")
    print()
    print("# --- Product of numbers --- #")
    print(product)
    print("# --- Product of numbers --- #")
    values.clear()
    print("Program ending.")
    return None

main()