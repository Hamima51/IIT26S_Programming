from dataclasses import dataclass

DELIMITER = ";"


@dataclass
class TIMESTAMP:
    weekday: str = ""
    hour: str = ""
    consumption: float = 0.0
    price: float = 0.0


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


def displayTimestamps(PTimestamps: list[TIMESTAMP]) -> None:
    print("Electricity usage:")
    for t in PTimestamps:
        total = t.price * t.consumption
        print("- {} {}, price {:.2f}, consumption {:.2f} kWh, total {:.2f} €".format(
            t.weekday, t.hour, t.price, t.consumption, total))
    return None


def main() -> None:
    print("Program starting.")
    timestamps: list[TIMESTAMP] = []
    filename = input("Insert filename: ")
    readFile(filename, timestamps)
    displayTimestamps(timestamps)
    timestamps.clear()
    print("Program ending.")
    return None

main()