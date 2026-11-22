def main():
    print("Program starting.")
    print("Collect positive integers.")
    numbers = collectingNumbers()
    print("Stopped collecting positive integers.")
    displayingNumbers(numbers)
    print("program ending")

def collectingNumbers():
    numbers = []
    number = int(input("Insert positive integer(negative stops): "))
    while number > 0:
        numbers.append(number)
        number = int(input("Insert positive integer(negative stops): "))
    return numbers

def displayingNumbers(numbers):
    print(f"Displaying {len(numbers)} integers:")
    for i in range (len(numbers)):
        print(f"- Index {i} => Ordinal {i+1} => Integer {numbers[i]}")

main()