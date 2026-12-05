def recursiveFactorial(PNum: int) -> int:
    if PNum <= 1:
        return 1
    return PNum * recursiveFactorial(PNum - 1)


def main() -> None:
    print("Program starting.")
    number = int(input("Insert factorial: "))
    try:
        result = recursiveFactorial(number)
        print("Factorial {}! = {}".format(number, result))
    except RecursionError:
        print("Error! Number is too large for recursion.")
    print("Program ending.")
    return None

main()