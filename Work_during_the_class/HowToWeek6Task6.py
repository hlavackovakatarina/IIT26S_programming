# English alphabets (2 x 26)
LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def askRows() ->str:#Returning string
    rows = [] #Initialazing listto store rows
    while True:
        row = input("Insert row (empty stop):")
        if row == '':
            break
        rows.append(row)
    print("In the row asking function.")
    return '\n'.join(rows)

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

def writeFile(filename, content) ->None:
    with open(filename, 'w', encoding = 'utf-8') as file:
        file.write(content)


def main() ->None: #->None is what this funtion is supposed to return so NOTHING
    print("Program starting.")
    Rows = askRows()
    print("#### Ciphered text ####")
    cipheredText = rot13(Rows)
    print(cipheredText)
    print("#### Ciphered text ####")
    filename = input("Insert filename to save: ")
    writeFile(filename, cipheredText)
    print("Ciphered text saved!")
    print("Program ending.")
    return None

main()