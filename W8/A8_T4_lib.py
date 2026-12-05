from datetime import datetime

MONTHS = (
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December"
)
WEEKDAYS = (
    "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"
)
# Candidate timestamp formats - adjust or add yours to match the dataset
FORMATS = (
    "%Y-%m-%d %H:%M",
    "%d.%m.%Y %H:%M",
    "%Y/%m/%d %H:%M",
    "%d/%m/%Y %H:%M",
)


def parseTimestamp(PText: str) -> datetime:
    for fmt in FORMATS:
        try:
            return datetime.strptime(PText, fmt)
        except ValueError:
            continue
    raise ValueError('Unknown timestamp format: "{}"'.format(PText))


def readTimestamps(PFilename: str, PTimestamps: list[datetime]) -> None:
    PTimestamps.clear()
    with open(PFilename, "r") as file:
        for line in file:
            row = line.strip()
            if row == "":
                continue
            PTimestamps.append(parseTimestamp(row))
    return None


def calculateYears(PYear: int, PTimestamps: list[datetime]) -> int:
    count = 0
    for t in PTimestamps:
        if t.year == PYear:
            count += 1
    return count


def calculateMonths(PMonth: str, PTimestamps: list[datetime]) -> int:
    count = 0
    for t in PTimestamps:
        if MONTHS[t.month - 1] == PMonth:
            count += 1
    return count


def calculateWeekdays(PWeekday: str, PTimestamps: list[datetime]) -> int:
    count = 0
    for t in PTimestamps:
        if WEEKDAYS[t.weekday()] == PWeekday:
            count += 1
    return count