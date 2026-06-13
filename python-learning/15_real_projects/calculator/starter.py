"""
Project 1: Calculator — Starter Code
======================================

Build a full-featured calculator with history tracking.
Fill in each function where you see TODO.

Run this file to test: python starter.py
"""


def get_number(prompt):
    """
    Safely get a number from the user.
    Keep asking until a valid number is entered.
    
    Returns: float
    """
    # TODO: Use a while loop with try/except
    # Keep asking until the user enters a valid number
    pass


def calculate(num1, operator, num2):
    """
    Perform a calculation and return the result.
    
    Parameters:
        num1 (float): First number
        operator (str): One of +, -, *, /, **, %
        num2 (float): Second number
    
    Returns:
        float or None: Result, or None if invalid operation
    
    Handle:
        - Division by zero
        - Invalid operator
    """
    # TODO: Implement calculations for each operator
    # Hint: You can use a dictionary mapping operators to lambda functions,
    # or use if/elif statements
    pass


def format_calculation(num1, operator, num2, result):
    """
    Format a calculation as a readable string.
    
    Example: "10.0 * 5.0 = 50.0"
    
    Returns: str
    """
    # TODO: Return a formatted string
    pass


def display_history(history):
    """
    Display all calculations in the history.
    
    Parameters:
        history (list): List of calculation strings
    """
    # TODO: Print each calculation with a number
    # Handle the case where history is empty
    pass


def calculator():
    """
    Main calculator function — runs the interactive calculator.
    
    Menu options:
        1. New calculation
        2. View history
        3. Clear history
        4. Exit
    """
    history = []
    
    print("🧮 CALCULATOR")
    print("=" * 30)
    
    while True:
        # TODO: Display menu
        # TODO: Get user choice
        # TODO: Handle each menu option
        
        # For option 1 (New calculation):
        #   1. Get first number
        #   2. Get operator (+, -, *, /, **, %)
        #   3. Get second number
        #   4. Calculate and display result
        #   5. Add to history
        #   6. Ask if user wants to continue with the result
        #      (if yes, use result as the new first number and get next operator/number)
        
        # For option 2: Display history
        # For option 3: Clear history
        # For option 4: Exit with goodbye message
        
        pass


if __name__ == "__main__":
    calculator()
