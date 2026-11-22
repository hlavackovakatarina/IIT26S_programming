#stil working on  this
locations = {"0" : "home", "1" : "Galba's palace", "2" : "Otho's palace", "3" : "Vitellius' palace", "4" : "Vespasian's palace"}

LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def main():
    print("\nTravel starting.")
    filename = input("Filename: ")
    cipheredText = rot13()
    print("Time to leave...")
    print("Travel ending.")


def shiftCharacters(character:str, Alphabets:str, shift:int)->str:
    if character in Alphabets:
        index = Alphabets.index(character)
        shiftedIndex = (index + shift) % len(Alphabets)
        return Alphabets[shiftedIndex]
    return character

def rot13(content: str) ->str: #content is string and this function returns string
    shift = 13
    newContent = ''
    for character in content:
        if character in LOWER_ALPHABETS:
            newContent += shiftCharacters(character, LOWER_ALPHABETS, shift)
        elif character in UPPER_ALPHABETS:
            newContent += shiftCharacters(character, UPPER_ALPHABETS, shift)  
        else:
            newContent += character
    return newContent

def separate():
    row_line = readingFile("player_progress.txt")
    last = row_line[-1].strip()
    progress = last.split(';')
    return progress


def readingFile(filename):
    file = open(filename)
    line = file.readline()
    lines = []
    while line != '':
        lines.append(line)
        line = file.readline()
    file.close()
    return lines
    

    


print(readingFile("player_progress.txt"))
#main()