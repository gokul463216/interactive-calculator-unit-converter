# Project 01: Interactive Calculator & Unit Converter
# InternCircle Python Programming Internship

# Conversion factors stored in a dictionary
CONVERSION_FACTORS = {
    "kilometres_to_miles": 0.621371,
    "kilograms_to_pounds": 2.20462
}


def read_number(prompt):
    """Read a number from the user and keep asking until it is valid."""
    while True:
        user_input = input(prompt)

        try:
            number = float(user_input)
            return number
        except ValueError:
            print("Invalid input. Please enter a number (for example, 5 or 2.5).")


def add(number1, number2):
    """Return the sum of two numbers."""
    return number1 + number2


def subtract(number1, number2):
    """Return the difference between two numbers."""
    return number1 - number2


def multiply(number1, number2):
    """Return the product of two numbers."""
    return number1 * number2


def divide(number1, number2):
    """Divide two numbers safely."""
    if number2 == 0:
        print("Error: Division by zero is not allowed.")
        return None

    return number1 / number2


def kilometres_to_miles(kilometres):
    """Convert kilometres to miles."""
    return kilometres * CONVERSION_FACTORS["kilometres_to_miles"]


def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return celsius * 9 / 5 + 32


def kilograms_to_pounds(kilograms):
    """Convert kilograms to pounds."""
    return kilograms * CONVERSION_FACTORS["kilograms_to_pounds"]


def convert_units():
    """Display the unit conversion menu and perform a conversion."""
    while True:
        print("\n--- Unit Conversion Menu ---")
        print("1. Kilometres to Miles")
        print("2. Celsius to Fahrenheit")
        print("3. Kilograms to Pounds")
        print("4. Back to Main Menu")

        choice = input("Choose a conversion (1-4): ")

        if choice == "1":
            kilometres = read_number("Enter distance in kilometres: ")
            miles = kilometres_to_miles(kilometres)
            print("Miles:", miles)

        elif choice == "2":
            celsius = read_number("Enter temperature in Celsius: ")
            fahrenheit = celsius_to_fahrenheit(celsius)
            print("Fahrenheit:", fahrenheit)

        elif choice == "3":
            kilograms = read_number("Enter weight in kilograms: ")
            pounds = kilograms_to_pounds(kilograms)
            print("Pounds:", pounds)

        elif choice == "4":
            break

        else:
            print("Invalid choice. Please select an option from 1 to 4.")


def main():
    """Display the main menu and run the selected operation."""
    while True:
        print("\n===== Interactive Calculator =====")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Convert Units")
        print("6. Quit")

        choice = input("Choose an option (1-6): ")

        if choice == "1":
            number1 = read_number("Enter the first number: ")
            number2 = read_number("Enter the second number: ")
            print("Result:", add(number1, number2))

        elif choice == "2":
            number1 = read_number("Enter the first number: ")
            number2 = read_number("Enter the second number: ")
            print("Result:", subtract(number1, number2))

        elif choice == "3":
            number1 = read_number("Enter the first number: ")
            number2 = read_number("Enter the second number: ")
            print("Result:", multiply(number1, number2))

        elif choice == "4":
            number1 = read_number("Enter the first number: ")
            number2 = read_number("Enter the second number: ")
            result = divide(number1, number2)

            if result is not None:
                print("Result:", result)

        elif choice == "5":
            convert_units()

        elif choice == "6":
            print("Thank you for using the calculator!")
            print("Goodbye!")
            break

        else:
            print("Invalid menu choice. Please select an option from 1 to 6.")


# Run main() when this file is executed directly.
if __name__ == "__main__":
    main()
