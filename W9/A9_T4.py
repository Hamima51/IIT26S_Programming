TEMP_MIN = -273.15
TEMP_MAX = 10000


def collectCelsius() -> float:
    feed = input("Insert Celsius: ")
    celsius = float(feed)  # raises ValueError: could not convert string to float: '{Feed}'
    if celsius < TEMP_MIN or celsius > TEMP_MAX:
        raise Exception("{} temperature out of range.".format(celsius))
    return celsius


def main() -> None:
    print("Program starting.")
    try:
        celsius = collectCelsius()
        print("You inserted {} °C".format(celsius))
    except ValueError as error:
        print(error)
    except Exception as error:
        print(error)
    print("Program ending.")
    return None

main()