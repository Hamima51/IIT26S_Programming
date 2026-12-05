SEPARATOR = ";"


def main() -> None:
    print("Program starting.")
    print("This program analyses a list of names from a file.")
    filename = input("Insert filename to read: ")

    print('Reading names from "{}".'.format(filename))
    names = ""
    with open(filename, "r") as file:
        for line in file:
            name = line.strip()
            if name == "":
                continue
            if names == "":
                names = name
            else:
                names += SEPARATOR + name

    print("Analysing names...")
    nameList = names.split(SEPARATOR) if names != "" else []
    count = len(nameList)
    shortest = min(len(n) for n in nameList) if count > 0 else 0
    longest = max(len(n) for n in nameList) if count > 0 else 0
    average = sum(len(n) for n in nameList) / count if count > 0 else 0
    print("Analysis complete!")

    print("#### REPORT BEGIN ####")
    print("Name count - {}".format(count))
    print("Shortest name - {} chars".format(shortest))
    print("Longest name - {} chars".format(longest))
    print("Average name - {:.2f} chars".format(average))
    print("#### REPORT END ####")
    print("Program ending.")
    return None

main()