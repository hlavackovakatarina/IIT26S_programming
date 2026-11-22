
def main():
    print("Program starting.")
    integers = separetedIntegers()
    analyse(integers)
    print("Program ending.")

def separetedIntegers():
    separater = ","
    integers = []
    integer = input("Insert comma separated integers: ")
    piece = integer.split(",")
    for i in piece:
        i = int(i)
        integers.append(i)
    return integers

def analyse(integers):
    print(f"There are {len(integers)} integers in the list.")
    addition = 0
    for p in integers:
        addition += p 
    if (addition%2) == 0:
        print(f"Sum of the integers is {addition} and it's even")
    else:
        print(f"Sum of the integers is {addition} and it's odd")

main()