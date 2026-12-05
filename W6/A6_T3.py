def main() -> None:
    print("Program starting.")
    print("This program can copy a file.")
    source = input("Insert source filename: ")
    destination = input("Insert destination filename: ")

    print("Reading file '{}' content.".format(source))
    with open(source, "r") as file:
        content = file.read()
    print("File content ready in memory.")

    print("Writing content into file '{}'.".format(destination))
    with open(destination, "w") as file:
        file.write(content)
    print("Copying operation complete.")
    print("Program ending.")
    return None

main()