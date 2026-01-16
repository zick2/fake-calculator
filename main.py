#!/usr/bin/env python3
"""
Basic CLI Calculator
Supports add, sub, div, and remainder operations.
Can be used with command-line arguments or in interactive mode.
"""

import sys
from modules.add import add
from modules.sub import sub
from modules.div import div
from modules.remainder import remainder


def calculate(operation, num1, num2):
    """
    Perform calculation based on operation type.
    
    Args:
        operation: Operation to perform (add, sub, div, remainder)
        num1: First number
        num2: Second number
    
    Returns:
        Result of the calculation
    """
    operations = {
        'add': add,
        'sub': sub,
        'div': div,
        'remainder': remainder
    }
    
    if operation not in operations:
        raise ValueError(f"Invalid operation: {operation}. Must be one of: {', '.join(operations.keys())}")
    
    return operations[operation](num1, num2)


def parse_number(value):
    """
    Parse a string to a number (int or float).
    
    Args:
        value: String to parse
    
    Returns:
        int or float value
    """
    try:
        # Try int first
        if '.' not in value:
            return int(value)
        return float(value)
    except ValueError:
        raise ValueError(f"Invalid number: {value}")


def main():
    """Main entry point for the calculator."""
    # Check if command-line arguments are provided
    if len(sys.argv) > 1:
        # Command-line mode
        if len(sys.argv) != 4:
            print("Usage: python main.py <operation> <num1> <num2>")
            print("Operations: add, sub, div, remainder")
            sys.exit(1)
        
        operation = sys.argv[1].lower()
        try:
            num1 = parse_number(sys.argv[2])
            num2 = parse_number(sys.argv[3])
            
            # Check for division by zero
            if operation in ['div', 'remainder'] and num2 == 0:
                print("Error: Division by zero is not allowed")
                sys.exit(1)
            
            result = calculate(operation, num1, num2)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)
    else:
        # Interactive mode
        print("Basic Calculator")
        print("Operations: add, sub, div, remainder")
        print("Enter 'quit' to exit\n")
        
        while True:
            try:
                operation = input("Enter operation (add/sub/div/remainder): ").strip().lower()
                
                if operation == 'quit':
                    print("Goodbye!")
                    break
                
                if operation not in ['add', 'sub', 'div', 'remainder']:
                    print(f"Invalid operation: {operation}. Please try again.")
                    continue
                
                num1_str = input("Enter first number: ").strip()
                num2_str = input("Enter second number: ").strip()
                
                num1 = parse_number(num1_str)
                num2 = parse_number(num2_str)
                
                # Check for division by zero
                if operation in ['div', 'remainder'] and num2 == 0:
                    print("Error: Division by zero is not allowed")
                    continue
                
                result = calculate(operation, num1, num2)
                print(f"Result: {result}\n")
            except ValueError as e:
                print(f"Error: {e}\n")
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break


if __name__ == "__main__":
    main()

