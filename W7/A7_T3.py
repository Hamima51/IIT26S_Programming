WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturnday", "Sunday",)


def readFile(PFilename: str, PRows: list[str]) -> None:
    print('Reading file "{}".'.format(PFilename))
    PRows.clear()
    with open(PFilename, "r") as file:
        isHeader = True
        for line in file:
            if isHeader:
                isHeader = False
                continue
            row = line.rstrip("\n")
            if row == "":
                continue
            PRows.append(row)
    return None


def analyseTimestamps(PRows: list[str], PResults: list[str]) -> None:
    print("Analysing timestamps.")
    amounts: list[int] = [0, 0, 0, 0, 0, 0, 0]
    for i in range(len(PRows)):
        for j in range(len(WEEKDAYS)):
            if PRows[i].startswith(WEEKDAYS[j]):
                amounts[j] += 1
    for i in range(len(WEEKDAYS)):
        PResults.append("- {} {} stamps".format(WEEKDAYS[i], amounts[i]))
    amounts.clear()
    return None


def displayResults(PResults: list[str]) -> None:
    print("Displaying results.")
    print("### Timestamp analysis ###")
    for result in PResults:
        print(result)
    print("### Timestamp analysis ###")
    return None


def main() -> None:
    print("Program starting.")
    rows: list[str] = []
    results: list[str] = []
    filename = input("Insert filename: ")
    readFile(filename, rows)
    analyseTimestamps(rows, results)
    displayResults(results)
    rows.clear()
    results.clear()
    print("Program ending.")
    return None

main()