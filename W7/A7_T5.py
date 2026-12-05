from dataclasses import dataclass

DELIMITER = ";"
WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturnday", "Sunday",)


@dataclass
class TIMESTAMP:
    weekday: str = ""
    hour: str = ""
    consumption: float = 0.0
    price: float = 0.0


@dataclass
class DAY_USAGE:
    weekday: str = ""
    usage: float = 0.0
    cost: float = 0.0


def readFile(PFilename: str, PTimestamps: list[TIMESTAMP]) -> None:
    print('Reading file "{}".'.format(PFilename))
    PTimestamps.clear()
    with open(PFilename, "r") as file:
        isHeader = True
        for line in file:
            if isHeader:
                isHeader = False
                continue
            row = line.rstrip()
            if row == "":
                continue
            columns = row.split(DELIMITER)
            timestamp = TIMESTAMP()
            timestamp.weekday = columns[0]
            timestamp.hour = columns[1]
            timestamp.consumption = float(columns[2])
            timestamp.price = float(columns[3])
            PTimestamps.append(timestamp)
            columns.clear()
    return None


def analyseTimestamps(PTimestamps: list[TIMESTAMP], PResults: list[str]) -> None:
    print("Analysing timestamps.")
    days: list[DAY_USAGE] = []
    for name in WEEKDAYS:
        days.append(DAY_USAGE(weekday=name))
    for t in PTimestamps:
        for day in days:
            if t.weekday == day.weekday:
                day.usage += t.consumption
                day.cost += t.consumption * t.price
    for day in days:
        PResults.append("- {} usage {:.2f} kWh, cost {:.2f} €".format(day.weekday, day.usage, day.cost))
    days.clear()
    return None


def displayResults(PResults: list[str]) -> None:
    print("Displaying results.")
    print("### Electricity consumption summary ###")
    for result in PResults:
        print(result)
    print("### Electricity consumption summary ###")
    return None


def main() -> None:
    print("Program starting.")
    timestamps: list[TIMESTAMP] = []
    results: list[str] = []
    filename = input("Insert filename: ")
    readFile(filename, timestamps)
    analyseTimestamps(timestamps, results)
    displayResults(results)
    timestamps.clear()
    results.clear()
    print("Program ending.")
    return None

main()