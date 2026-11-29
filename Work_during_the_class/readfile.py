def readFile(PFilename: str, PRows: list[str], PParts: list[str]) -> None:
    print('Reading file "{}".'.format(PFilename))
    PRows.clear()
    filehandler = open(PFilename, 'r', encoding='utf-8')
    for line in filehandler:
        if line != '\n':
            PRows.append(line.strip())
    option = headerDeleter()
    if option == 'y' or 'Y':
        PRows.pop(0)
    separater = separateSymbole()
    if separater != None:
        for row in PRows:
            for part in row.split(separater):
                PParts.append([part.strip() for part in row.split(separater)])
    
    filehandler.close()
    return None

def headerDeleter():
    option = input("Do you want to delete the header? (y / n): ")
    return option

def separateSymbole():
    question = input("Do you want to seperate items in the line? (y / n): ")
    if question == 'y' or 'Y':
        separater = input("What should be used as separeter? ")
        return separater
    

    
