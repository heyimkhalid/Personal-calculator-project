# Basic Calclator app.

def add(a,b):
    """Add two numbers and  return the result."""
    return a + b

def subtract(a,b):
    """Subtract b from a and return the result"""
    return a - b

def multiply(a,b):
    """Multiply two numbers and return the result"""
    return a * b

def divide(a,b):
    """Divide a by b and rrturn the result"""
    return a / b

def get_number_input(prompt):
    """Get numeric input from the user"""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("please enter a valid number")
    
def print_menu():
    """Display the calculator menu"""
    print("==== Simple Calculator ====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    print("==========================")