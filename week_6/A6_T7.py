#I don't know

"0" = "home"
"1" = "Galba's palace"
"2" = "Otho's palace"
"3" = "Vitellius' palace"
"4" = "Vespasian's palace"

LOWER_ALPHABETS = "abcdefghijklmnopqrstuvwxyz"
UPPER_ALPHABETS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

def main():
    print("\nTravel starting.")
    currentLocation=readingFile() 
    passphrase = readingFile()
    location(currentLocation)
    cipher=rot13(passphrase)
    print("Time to leave...")
    print("Travel ending.")

def location(currentLocation):
    if currentLocation  == "0":
        print("Currently at home.")
        print("Travelling to Galba's palace.")
    elif currentLocation == "1":
        print("Currently at Galba's palace.")
        print("Travelling to Otho's palace.")
    elif currentLocation == "2":
        print("Currently at Otho's palace.")
        print("Travelling to Vitellius' palace.")
    elif currentLocation == "3":
        print("Currently at Vitellius' palace.")
        print("Travelling to Vespasian's palace.")

def rot13(passphrase):
    cipherRow = ""
    
    for character in passphrase:
        if character in LOWER_ALPHABETS:
            position = 0
            for i in range(len(LOWER_ALPHABETS)):
                if LOWER_ALPHABETS[i] == character:
                    position = i
                    break
            newCharacter = LOWER_ALPHABETS[(position + 13) % 26]
    
        elif character in UPPER_ALPHABETS:
            position = 0
            for i in range(len(UPPER_ALPHABETS)):
                if UPPER_ALPHABETS[i] == character:
                    position = i
                    break
            newCharacter = UPPER_ALPHABETS[(position + 13) % 26]
    
        else:
            newCharacter = character
    
        cipherRow += newCharacter
    
    cipher += cipherRow + "\n"
    return cipher


def readingFile():
    with open("player_progress.txt", 'r+') as file:
        locations = file.readlines()

    locations_line = locations[-1].strip()
    data = locations_line.split(";")

    currentLocation = int(data[0])
    passphrase = data[2]
    return currentLocation, passphrase

def writtingFile(cipher):
    with open("player_progress.txt", 'a') as file:
            file.write()
            



main()