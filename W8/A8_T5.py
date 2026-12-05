import A8_T5_lib as lib


def showMainOptions() -> None:
    print("Options:")
    print("1 - Login")
    print("2 - Register")
    print("0 - Exit")
    return None


def showUserOptions() -> None:
    print("Options:")
    print("1 - View profile")
    print("2 - Change password")
    print("0 - Logout")
    return None


def askChoice() -> int:
    choice = input("Your choice: ")
    if choice.isnumeric():
        return int(choice)
    return -1


def userMenu(PRow: str) -> None:
    columns = PRow.split(lib.DELIMITER)
    while True:
        showUserOptions()
        choice = askChoice()
        if choice == 1:
            print("User id: {}".format(columns[0]))
            print("Username: {}".format(columns[1]))
        elif choice == 2:
            print("Change password is not implemented.")
        elif choice == 0:
            print("Logging out.")
            break
        else:
            print("Unknown option!")
    columns.clear()
    return None


def main() -> None:
    print("Program starting.")
    while True:
        showMainOptions()
        choice = askChoice()
        if choice == 1:
            username = input("Insert username: ")
            password = input("Insert password: ")
            row = lib.findUser(username, password)
            if row == "":
                print("Invalid username or password!")
            else:
                print("Login successful!")
                userMenu(row)
        elif choice == 2:
            username = input("Insert username: ")
            password = input("Insert password: ")
            lib.registerUser(username, password)
            print("User registration completed!")
        elif choice == 0:
            print("Exiting program.")
            break
        else:
            print("Unknown option!")
    print("Program ending.")
    return None

main()