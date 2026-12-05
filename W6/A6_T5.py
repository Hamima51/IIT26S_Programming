SEPARATOR = ";"


def readValues(PFilename: str) -> str:
    values = ""
    with open(PFilename, "r") as file:
        for line in file:
            value = line.strip()
            if value == "":
                continue
            if values == "":
                values = value
            else:
                values += SEPARATOR + value
    return values


def analyseNumbers(PValues: str) -> str:
    numbers = [int(v) for v in PValues.split(SEPARATOR)] if PValues != "" else []
    count = len(numbers)
    total = sum(numbers)
    greatest = max(numbers) if count > 0 else 0
    average = total / count if count > 0 else 0
    return "{}{}{}{}{}{}{:.2f}".format(count, SEPARATOR, total, SEPARATOR, greatest, SEPARATOR, average)


def displayResults(PFilename: str, PResults: str) -> None:
    print('#### Number analysis - START ####')
    print('File "{}" results:'.format(PFilename))
    print("Count;Sum;Greatest;Average")
    print(PResults)
    print("#### Number analysis - END ####")
    return None


def main() -> None:
    print("Program starting.")
    filename = input("Insert filename: ")
    values = readValues(filename)
    results = analyseNumbers(values)
    displayResults(filename, results)
    print("Program ending.")
    return None

main()