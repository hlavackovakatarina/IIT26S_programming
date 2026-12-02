from datetime import datetime

MONTHS = (
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
)

WEEKDAYS = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
)

def main():
    print("Program starting.")
    filename = input("Insert filename: ")
    showOptions()
    choice = askChoice()
    program(choice, filename)
    print("\nProgram ending.")

def showOptions():
    print("""\nOptions:
1 - Calculate amount of timestamps during year
2 - Calculate amount of timestamps during month
3 - Calculate amount of timestamps during weekday
0 - Exit""")

def askChoice():
    choice = input("Your choice: ")
    return choice

def program(choice, filename):
    while choice != "0":
        if choice == "1":
            year = input("Insert year: ")
            amount = countTimestampsByYear(filename, year)
            print(f"Amount of timestamps during year '{year}' is {amount}")
        elif choice == "2":
            month_input = input("Insert month: ")
            if month_input.isdigit():
                month_num = int(month_input)
                month_name = MONTHS[month_num - 1]
            else:
                month_name = month_input
                month_num = MONTHS.index(month_name) + 1
            
            amount = countTimestampsByMonth(filename, month_num)
            print(f"Amount of timestamps during month '{month_name}' is {amount}")
        elif choice == "3":
            weekday_input = input("Insert weekday: ")
            if weekday_input.isdigit():
                weekday_num = int(weekday_input)
                weekday_name = WEEKDAYS[weekday_num]
            else:
                weekday_name = weekday_input
                weekday_num = WEEKDAYS.index(weekday_name)
                
            amount = countTimestampsByWeekday(filename, weekday_num)
            print(f"Amount of timestamps during weekday '{weekday_name}' is {amount}")
        else:
            print("Unknown option.")
        showOptions()
        choice = askChoice()

def countTimestampsByYear(filename, year):
    count = 0
    with open(filename, 'r') as file:
        for line in file:
            line = line.strip()
            if line:
                dt = datetime.strptime(line, "%Y-%m-%dT%H:%M")
                if dt.year == int(year):
                    count += 1
    return count

def countTimestampsByMonth(filename, month):
    count = 0
    with open(filename, 'r') as file:
        for line in file:
            line = line.strip()
            if line:
                dt = datetime.strptime(line, "%Y-%m-%dT%H:%M")
                if dt.month == int(month):
                    count += 1
    return count    

def countTimestampsByWeekday(filename, weekday):
    count = 0
    with open(filename, 'r') as file:
        for line in file:
            line = line.strip()
            if line:
                dt = datetime.strptime(line, "%Y-%m-%dT%H:%M")
                if dt.weekday() == int(weekday):
                    count += 1
    return count

def readTimestamps(filename):
    timestamps = []
    with open(filename, 'r') as file:
        for line in file:
            line = line.strip()
            if line:
                timestamps.append(datetime.strptime(line, "%Y-%m-%dT%H:%M"))
    return timestamps     

main()