def main():
    print("Program starting.")
    showOptions()
    while True:
        choice = askChoice()
        if choice == "0":
            break
        elif choice != "0":
            value1, value2 = askValues()
            if choice == "1":
                print(f"{value1} + {value2} = {value1 + value2}")
            elif choice == "2":
                print(f"{value1} - {value2} = {value1 - value2}")
            elif choice == "3":
                print(f"{value1} * {value2} = {value1 * value2}")
            elif choice == "4":
                print(f"{value1} / {value2} = {value1 / value2}")
    print("Program ending.")

def showOptions():
    print("""Options:
1 - Add
2 - Subtract
3 - Multiply
4 - Divide
0 - Exit""")

def askChoice():
    choice = input("Your choice: ")
    return choice

def askValues():
    value1 = float(input("Insert first addendvalue: "))
    value2 = float(input("Insert second addend value: "))
    return value1, value2

main()