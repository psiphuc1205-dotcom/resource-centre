# ============================================================
# Resource Centre System
# ============================================================

camera = [
    ["C001", "Nikon COOLPIX L32", "Yes", ""],
    ["C002", "Canon PowerShot A4000 IS", "Yes", ""],
    ["C003", "Olympus TG-6 Tough", "Yes", ""],
]
laptop = [
    ["L001", "Lenovo Yoga Pro 7", "Yes", ""],
    ["L002", "ASUS Vivobook", "Yes", ""],
    ["L003", "HP Pavilion Plus 14", "Yes", ""],
]

MENU_MIN = 0
MENU_MAX = 5
TYPE_CAMERA = 1
TYPE_LAPTOP = 2
AVAILABLE = "Yes"
LOANED = "No"


def print_header(message):
    print("")
    print("==============================================")
    print(message)
    print("==============================================")


def count_available(items):
    count = 0
    for item in items:
        if item[2] == AVAILABLE:
            count = count + 1
    return count          # FIX: return after the loop, not inside the if


def menu():
    choice = -1
    # valid choices are 0 to 5 (0 = Quit)
    while not MENU_MIN <= choice <= MENU_MAX:
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("5. Display counts")       # FIX: option 5 was missing from the menu
        print("0. Quit")
        choice = int(input("Enter your choice >"))
        if not MENU_MIN <= choice <= MENU_MAX:
            print("Invalid choice, please enter again.\n")
    return choice


def add_item():
    print_header("Add an item")
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")
    item_type = int(input("Enter option to select item type >"))
    if item_type == TYPE_CAMERA:
        tag = input("Enter asset tag >")
        desc = input("Enter description >")
        camera.append([tag, desc, AVAILABLE, ""])
        print("Digital camera added.")
    elif item_type == TYPE_LAPTOP:
        tag = input("Enter asset tag >")
        desc = input("Enter description >")
        laptop.append([tag, desc, AVAILABLE, ""])
        print("Laptop added.")
    else:
        print("Invalid item type.")


def display_items():
    print_header("Display available items")
    for i in camera:
        if i[2] == AVAILABLE:
            print(i[0], i[1])
    for i in laptop:
        if i[2] == AVAILABLE:
            print(i[0], i[1])


def loan_item():
    print_header("Loan an item")
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")
    item_type = int(input("Enter option to select item type >"))
    if item_type == TYPE_CAMERA:
        # FIX: list all available items first, then ask for tag/due date once
        for i in camera:
            if i[2] == AVAILABLE:
                print(i[0], i[1])
        tag = input("Enter asset tag >")
        duedate = input("Enter due date >")
        found = False
        for i in camera:
            if i[0] == tag and i[2] == AVAILABLE:
                i[2] = LOANED
                i[3] = duedate
                print("Camera", tag, "loaned out.")
                found = True
        if not found:
            print("Camera", tag, "is not available.")
    elif item_type == TYPE_LAPTOP:
        for i in laptop:
            if i[2] == AVAILABLE:
                print(i[0], i[1])
        tag = input("Enter asset tag >")
        duedate = input("Enter due date >")
        found = False
        for i in laptop:
            if i[0] == tag and i[2] == AVAILABLE:
                i[2] = LOANED
                i[3] = duedate
                print("Laptop", tag, "loaned out.")
                found = True
        if not found:
            print("Laptop", tag, "is not available.")
    else:                                 # FIX: else now belongs to the if/elif
        print("Invalid item type.")


def return_item():
    print_header("Return an item")
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")
    item_type = int(input("Enter option to select item type >"))
    if item_type == TYPE_CAMERA:
        tag = input("Enter asset tag >")
        found = False
        for i in camera:
            if i[0] == tag and i[2] == LOANED:
                i[2] = AVAILABLE
                i[3] = ""
                print("Camera", tag, "returned.")
                found = True
        if not found:
            print("Camera", tag, "is not on loan.")
    elif item_type == TYPE_LAPTOP:
        tag = input("Enter asset tag >")
        found = False
        for i in laptop:
            if i[0] == tag and i[2] == LOANED:
                i[2] = AVAILABLE
                i[3] = ""
                print("Laptop", tag, "returned.")
                found = True
        if not found:
            print("Laptop", tag, "is not on loan.")
    else:                                 # FIX: was inside the for loop
        print("Invalid item type.")


def display_counts():
    print("Cameras available:", count_available(camera))
    print("Laptops available:", count_available(laptop))


def go():
    choice = menu()                       # FIX: read the first choice inside go()
    while choice != 0:
        if choice == 1:
            add_item()
        elif choice == 2:
            display_items()
        elif choice == 3:
            loan_item()
        elif choice == 4:
            return_item()
        elif choice == 5:
            display_counts()
        choice = menu()                   # FIX: re-ask inside the loop
    print("Good bye.")


go()


