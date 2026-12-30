# Interactive Calculator & Unit Converter
# InternCircle - Project 01

# Conversion factors
CONVERSIONS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# Function to safely read numbers
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Arithmetic functions
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Unit conversion functions
def km_to_miles(km):
    return km * CONVERSIONS["km_to_miles"]


def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32


def kg_to_pounds(kg):
    return kg * CONVERSIONS["kg_to_pounds"]


# Main menu function
def main():
    while True:
        print("\n===== INTERACTIVE CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Kilometres to Miles")
        print("6. Celsius to Fahrenheit")
        print("7. Kilograms to Pounds")
        print("8. Quit")

        choice = input("Choose an option (1-8): ").strip()

        if choice == "8":
            print("Thank you for using the calculator!")
            break

        elif choice in ("1", "2", "3", "4"):
            num1 = read_number("Enter first number: ")
            num2 = read_number("Enter second number: ")

            if choice == "1":
                print("Result:", add(num1, num2))

            elif choice == "2":
                print("Result:", subtract(num1, num2))

            elif choice == "3":
                print("Result:", multiply(num1, num2))

            elif choice == "4":
                print("Result:", divide(num1, num2))

        elif choice == "5":
            km = read_number("Enter distance in kilometres: ")
            print("Miles:", km_to_miles(km))

        elif choice == "6":
            celsius = read_number("Enter temperature in Celsius: ")
            print("Fahrenheit:", celsius_to_fahrenheit(celsius))

        elif choice == "7":
            kg = read_number("Enter weight in kilograms: ")
            print("Pounds:", kg_to_pounds(kg))

        else:
            print("Invalid choice! Please select between 1 and 8.")


# Run the program
if __name__ == "__main__":
    main()