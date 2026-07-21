/* 
===========================================================================
Calculator Logic
Handles appending numbers, operations, and calculation.
===========================================================================
*/

// Get the display element
const display = document.getElementById('display');

// Initialize variables for state
let currentInput = '';
let previousInput = '';
let operator = null;

// Function to append a number to the display
function appendNumber(number) {
    // Prevent multiple decimals
    if (number === '.' && currentInput.includes('.')) return;
    
    currentInput += number;
    updateDisplay();
}

// Function to handle operators
function appendOperator(op) {
    if (currentInput === '') return; // Don't add operator if no number
    if (previousInput !== '') {
        calculate(); // If there's already a pending operation, compute it
    }
    operator = op;
    previousInput = currentInput;
    currentInput = '';
}

// Function to perform the calculation
function calculate() {
    let result;
    const prev = parseFloat(previousInput);
    const current = parseFloat(currentInput);
    
    if (isNaN(prev) || isNaN(current)) return;
    
    switch (operator) {
        case '+':
            result = prev + current;
            break;
        case '-':
            result = prev - current;
            break;
        case '*':
            result = prev * current;
            break;
        case '/':
            if (current === 0) {
                result = 'Error';
            } else {
                result = prev / current;
            }
            break;
        default:
            return;
    }
    
    currentInput = result.toString();
    operator = null;
    previousInput = '';
    updateDisplay();
}

// Function to clear the display
function clearDisplay() {
    currentInput = '';
    previousInput = '';
    operator = null;
    display.innerText = '0';
}

// Function to update the screen
function updateDisplay() {
    display.innerText = currentInput || '0';
}
// 🎉 Congratulations! You built a calculator!
