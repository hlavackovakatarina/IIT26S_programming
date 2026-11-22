WEEKDAYS = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturnday", "Sunday",)
        
def readFile(filename: str, rows: list[str]) -> None:
    print('Reading file "{}".'.format(filename))
    rows.clear()
    with open (filename, 'r') as file:
        for line in file:
            if line == '\n':
                continue
            if line != '':
                rows.append(line.strip())
    return None

def analyseTimestamps(rows: list[str], results: list[str]) -> None:
    print("Analysing timestamps.")
    WeekdayTimestampAmount: list[int] = [0, 0, 0, 0, 0, 0, 0]
    for i in range(len(rows)):
        row = rows[i]
        part = row.split(';')
        day = part [0]
        for j in range(len(WEEKDAYS)):
            days = WEEKDAYS[j]
            if day == days:
                WeekdayTimestampAmount[j] += 1
    for i in range(len(WEEKDAYS)):
        result = "- "+ WEEKDAYS[i] +""+ str(WeekdayTimestampAmount[i]) + " stamps"
        results.append(result)
    return None

def displayResults(results: list[str]) -> None:
    for i in range(len(results)):
        print(results[i])
    return None

def main() -> None:
    print("Program starting.")
    rows = []
    results = []
    filename = input("Insert filename: ")
    readFile(filename, rows)
    print("Displaying results.")
    print("### Timestamp analysis ###")
    analyseTimestamps(rows, results)     
    displayResults(results)
    print("### Timestamp analysis ###")
    print("Program ending.")
    return None
main()