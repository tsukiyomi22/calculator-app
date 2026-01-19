"""
Simple Calculator App

This script provides a basic calculator application with addition, subtraction, 
multiplication, and division operations.

Usage:
    python main.py
"""

import operator

def add(num1: float, num2: float) -> float:
    """
    Adds two numbers together.

    Args:
        num1 (float): The first number.
        num2 (float): The second number.

    Returns:
        float: The sum of the two numbers.

    Raises:
        TypeError: If either input is not a number.
    """
    if not isinstance(num1, (int, float)) or not isinstance(num2, (int, float)):
        raise TypeError("Both inputs must be numbers")
    return num1 + num2


def subtract(num1: float, num2: float) -> float:
    """
    Subtracts one number from another.

    Args:
        num1 (float): The first number.
        num2 (float): The second number.

    Returns:
        float: The difference between the two numbers.

    Raises:
        TypeError: If either input is not a number.
    """
    if not isinstance(num1, (int, float)) or not isinstance(num2, (int, float)):
        raise TypeError("Both inputs must be numbers")
    return num1 - num2


def multiply(num1: float, num2: float) -> float:
    """
    Multiplies two numbers together.

    Args:
        num1 (float): The first number.
        num2 (float): The second number.

    Returns:
        float: The product of the two numbers.

    Raises:
        TypeError: If either input is not a number.
    """
    if not isinstance(num1, (int, float)) or not isinstance(num2, (int, float)):
        raise TypeError("Both inputs must be numbers")
    return num1 * num2


def divide(num1: float, num2: float) -> float:
    """
    Divides one number by another.

    Args:
        num1 (float): The dividend.
        num2 (float): The divisor.

    Returns:
        float: The quotient of the two numbers.

    Raises:
        TypeError: If either input is not a number or if the divisor is zero.
    """
    if not isinstance(num1, (int, float)) or not isinstance(num2, (int, float)):
        raise TypeError("Both inputs must be numbers")
    if num2 == 0:
        raise ValueError("Cannot divide by zero")
    return num1 / num2


def calculator():
    """
    Presents a simple menu to the user and performs the chosen operation.
    """
    print("Simple Calculator App")
    print("---------------------")

    while True:
        try:
            choice = input("Choose an operation (add, subtract, multiply, divide): ")
            if choice not in ["add", "subtract", "multiply", "divide"]:
                raise ValueError

            num1 = float(input("Enter the first number: "))
            num2 = float(input("Enter the second number: "))

            operations = {
                "add": add,
                "subtract": subtract,
                "multiply": multiply,
                "divide": divide
            }

            result = operations[choice](num1, num2)
            print(f"{num1} {choice.upper()} {num2} = {result}")

        except ValueError as e:
            print(str(e))
        except Exception as e:
            print("An error occurred:", str(e))

        response = input("Do you want to continue? (yes/no): ")
        if response.lower() != "yes":
            break


if __name__ == "__main__":
    calculator()