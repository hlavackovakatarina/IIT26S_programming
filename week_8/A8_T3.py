def main():
    print("Program starting.")
    value = []
    while True:
        displayOptions()
        choice = askChoice()
        if choice == "0":
            print("Exiting program.")
            break
        value = whatToDo(choice, value)
    print("Program ending.")

def displayOptions():
    print("""\nOptions:
1 - Read values
2 - Amount of values
3 - Calculate sum of values
4 - Calculate average of values
0 - Exit""")

def askChoice():
    choice = input("Your choice: ")
    return choice

def  whatToDo(choice, value):
        if choice == "1":
            filename = input("Insert filename: ")
            value = readValues(filename)
        elif choice == "2":
            number = 0
            for i in value:
                number += 1
            print(f"Amount of values: {number}")
        elif choice == "3":
            for i in value:
                total = sum(value)
            print(f"Sum of values: {total}")
        elif choice == "4":
            for i in value:
                average = sum(value) / len(value)
            print(f"Average of values: {average}")
        elif choice == "0":
            pass
        else:
            print("Unknown option.")
        return value
   
def readValues(filename):
    values = []
    with open(filename, 'r') as file:
        for line in file:
            line = line.strip()
            if line:
                values.append(float(line))
    return values

main()