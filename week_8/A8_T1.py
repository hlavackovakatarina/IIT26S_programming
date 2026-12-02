import time

def main():
    print("Program starting.")
    while True:
        choice = displayOptions()
        try:
            if choice == "0":
                print("Exiting program.")
                break
            elif choice == "1":
                    duration = float(input("Insert pause duration (s): "))
            elif choice == "2":
                try:
                    print(f"Pausing for {duration} seconds.")
                    time.sleep(duration)
                    print("Unpaused.")
                except:
                    print("Pause is not set.\nSet pause first.")
        except:
            print("Unknown option!")

    print("Program ending.")

def displayOptions():
    print("""\nOptions:
1 - Set pause duration
2 - Activate pause
0 - Exit""")
    choice = input("Enter your choice: ")
    return choice
    
if __name__ == "__main__":
    main()