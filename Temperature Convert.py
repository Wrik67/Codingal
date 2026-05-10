def celsius_to_fahrenheit(c):
    return (c * 9 / 5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9

print("=== Temprature Conversion System ===")

while True:
    print("\n1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Exit")

    try:
        choice = int(input("Select an option: "))

        if choice == 3:
            print("System terminated successfuly.")
            break

        if choice not in (1,2):
            print("Invalid selection. Please choose a valid option: ")
            continue

        temp = float(input("Enter temperature value: "))

        if choice == 1:
            result = celsius_to_fahrenheit(temp)
            print(f"Converted Temperature: {result:.2f} °F")
        elif choice == 2:
            result = fahrenheit_to_celsius(temp)
            print(f"Converted Temperature: {result:.2f} °C")
    except ValueError:
        print("Invalid input")
        continue