# Project 1: Calculator

## Description
Build a full-featured command-line calculator with operation history tracking.

## Features to Implement

### Core Features
- [x] Basic arithmetic: addition, subtraction, multiplication, division
- [x] Handle division by zero gracefully
- [x] Interactive menu-driven interface
- [x] Continue calculating with the previous result

### Extended Features
- [x] Operation history — view all past calculations
- [x] Clear history
- [x] Power/exponent operation
- [x] Modulo (remainder) operation
- [x] Input validation (handle non-numeric input)

## Sample Interaction
```
🧮 CALCULATOR
============
1. New calculation
2. View history
3. Clear history
4. Exit

Choice: 1

Enter first number: 10
Operations: + - * / ** %
Enter operation: *
Enter second number: 5
Result: 10.0 * 5.0 = 50.0

Continue with 50.0? (y/n): y
Operations: + - * / ** %
Enter operation: +
Enter second number: 25
Result: 50.0 + 25.0 = 75.0
```

## Hints
- Use a list to store history entries
- Use a dictionary to map operation symbols to functions
- Use a `while True` loop for the main menu
- Use `try/except` for input validation
