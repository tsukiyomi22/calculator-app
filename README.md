# Calculator App
================

A simple command-line based calculator app for basic arithmetic operations.

## Features
------------

*   Supports addition, subtraction, multiplication, and division of two numbers.
*   Handles invalid input and returns an error message.

## Installation
--------------

To install the required packages, run:

```bash
pip install -r requirements.txt
```

## Usage Examples
-----------------

### Basic Operations

```python
from calculator import Calculator

if __name__ == "__main__":
    calc = Calculator()
    
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    
    choice = input("Enter your choice (1-4): ")
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == '1':
        result = calc.add(num1, num2)
    elif choice == '2':
        result = calc.subtract(num1, num2)
    elif choice == '3':
        result = calc.multiply(num1, num2)
    elif choice == '4':
        if num2 != 0:
            result = calc.divide(num1, num2)
        else:
            print("Error: Division by zero is not allowed.")
            result = None
    else:
        print("Invalid choice. Please choose a valid option.")
        result = None

    print(f"Result: {result}")
```

## Usage

To run the calculator app, simply execute the `main.py` file.

```bash
python main.py
```

Enjoy using the Calculator App!