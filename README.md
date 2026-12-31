# Interactive Calculator & Unit Converter

## Project 01 - InternCircle Python Programming Internship

## Objective
Develop a beginner-friendly, menu-driven command-line Python application that performs basic arithmetic and unit conversions. The program keeps showing its menu until the user chooses Quit.

## Features
- Addition, subtraction, multiplication and division
- Safe handling of division by zero
- Kilometres to miles conversion
- Celsius to Fahrenheit conversion
- Kilograms to pounds conversion
- Repeating menu with a Quit option
- Number input validation using `while`, `try` and `except ValueError`
- Handles decimal and negative numbers
- Friendly messages for invalid number input and menu choices

## Conversion formulas
- Miles = Kilometres × 0.621371
- Fahrenheit = Celsius × 9/5 + 32
- Pounds = Kilograms × 2.20462

## Software requirements
- Python 3
- Windows, macOS or Linux
- A text editor such as Visual Studio Code, IDLE or Notepad

No external Python libraries are required.

## Project files
- `calculator.py` — The complete application
- `README.md` — Project documentation

## How to run
1. Install Python 3 from https://www.python.org/downloads/
2. Save the program as `calculator.py`.
3. Open PowerShell or a terminal in the folder containing the file.
4. Run:

   ```bash
   python calculator.py
   ```

   On some Windows systems, use:

   ```bash
   py calculator.py
   ```

5. Choose a menu option from 1 to 6. Choose 6 to exit.

## Main menu
1. Add
2. Subtract
3. Multiply
4. Divide
5. Convert Units
6. Quit

## Example
```text
===== Interactive Calculator =====
1. Add
2. Subtract
3. Multiply
4. Divide
5. Convert Units
6. Quit
Choose an option (1-6): 1
Enter the first number: 10
Enter the second number: 20
Result: 30.0
```

## Python concepts used
- Variables and functions
- `input()` and `print()`
- `float()`
- `if`, `elif` and `else`
- `while` loops
- Dictionaries
- `try` and `except ValueError`
- `return` and `break`

## Internship project submission
This project was developed as a beginner Python programming exercise for InternCircle Project 01.
