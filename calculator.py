# Project 01: Interactive Calculator & Unit Converter

# Conversion factors
CONVERSIONS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# Function to read valid numbers
def read_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Addition
def add(a, b):
    return a + b


# Subtraction
def subtract(a, b):
    return a - b


# Multiplication
def multiply(a, b):
    return a * b


# Division
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Kilometers to Miles
def km_to_miles(km):
    return km * CONVERSIONS["km_to_miles"]


# Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


# Kilograms to Pounds
def kg_to_pounds(kg):
    return kg * CONVERSIONS["kg_to_pounds"]


# Main program
def main():

    while True:

        print("\n========== INTERACTIVE CALCULATOR ==========")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Kilometer to Miles")
        print("6. Celsius to Fahrenheit")
        print("7. Kilograms to Pounds")
        print("8. Quit")

        choice = input("Choose an option (1-8): ").strip()

        if choice == "8":
            print("Thank you for using the calculator!")
            break

        elif choice in ("1", "2", "3", "4"):

            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                print("Result:", add(a, b))

            elif choice == "2":
                print("Result:", subtract(a, b))

            elif choice == "3":
                print("Result:", multiply(a, b))

            elif choice == "4":
                print("Result:", divide(a, b))

        elif choice == "5":

            km = read_number("Enter kilometers: ")
            print("Miles:", km_to_miles(km))

        elif choice == "6":

            celsius = read_number("Enter Celsius: ")
            print("Fahrenheit:", celsius_to_fahrenheit(celsius))

        elif choice == "7":

            kg = read_number("Enter kilograms: ")
            print("Pounds:", kg_to_pounds(kg))

        else:
            print("Invalid choice! Please select between 1 and 8.")


# Start the program
if __name__ == "__main__":
    main()