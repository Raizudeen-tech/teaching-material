# Phase 12: JavaScript Basics

Welcome to Phase 12! You've learned how to structure web pages (HTML) and style them (CSS). Now it's time to make them *think*. JavaScript is the programming language of the web. It's what makes websites interactive, dynamic, and fun!

---

## 🎯 What You'll Learn
* What JavaScript is and how to add it to your HTML pages
* Using the browser console for debugging
* Storing data using variables (`let`, `const`)
* Understanding data types (strings, numbers, booleans)
* Performing calculations and comparisons with operators
* Making decisions in code using `if/else` and `switch` statements
* Repeating actions using loops (`for`, `while`)
* Storing lists of data using Arrays
* Creating reusable blocks of code using Functions

---

## 📚 Key Concepts

### 1. What is JavaScript?
If HTML is the noun (the structure) and CSS is the adjective (the presentation), JavaScript is the verb (the action). It runs in the user's browser, allowing you to change HTML and CSS on the fly, animate things, and interact with the user without reloading the page.

### 2. Adding JS to HTML
Just like CSS, there are multiple ways to add JS:
1. **Inline:** `onclick="alert('Hi!')"` (Avoid this)
2. **Internal:** Inside a `<script>` tag in your HTML file.
3. **External:** In a separate `.js` file, linked via `<script src="script.js" defer></script>`. (Best practice!)
*💡 Tip: Adding the `defer` attribute ensures your HTML loads before the JS runs!*

### 3. Variables & Data Types
Variables are containers for storing data.
```javascript
let age = 25; // A number (can be changed later)
const name = "Alice"; // A string (cannot be changed)
let isStudent = true; // A boolean (true or false)
```
*(Note: We don't use the older `var` keyword anymore because it has confusing scoping rules.)*

### 4. The Console
`console.log()` is your best friend. It prints messages to the browser's Developer Tools console. This is how you check if your code is working!

### 5. Operators
* **Arithmetic:** `+`, `-`, `*`, `/`, `%` (remainder/modulo)
* **Comparison:** `===` (equal value AND type), `!==` (not equal), `>`, `<`. *Always use `===` instead of `==` to avoid weird type bugs.*
* **Logical:** `&&` (AND), `||` (OR), `!` (NOT)

### 6. Conditionals (If/Else)
Code that only runs *if* a condition is true.
```javascript
if (age >= 18) {
  console.log("You can vote!");
} else {
  console.log("Too young to vote.");
}
```

### 7. Loops
Repeating code automatically.
```javascript
// A for loop that runs 5 times
for (let i = 0; i < 5; i++) {
  console.log(i); // Prints 0, 1, 2, 3, 4
}
```

### 8. Arrays
Arrays are special variables that can hold more than one value at a time.
```javascript
const colors = ["red", "green", "blue"];
console.log(colors[0]); // "red" (Arrays start counting at 0!)
colors.push("yellow"); // Adds to the end
```

### 9. Functions
Functions are reusable blocks of code that perform a specific task.
```javascript
// Function declaration
function greet(personName) {
  return `Hello, ${personName}!`; // Template literal syntax
}

let message = greet("Bob");
console.log(message); // "Hello, Bob!"
```

---

## 🧠 Key Terminology

| Term | Definition |
|------|------------|
| String | Text data, wrapped in quotes ("hello" or 'hello'). |
| Boolean | A data type that can only be `true` or `false`. |
| Array | A list-like data structure used to store multiple values. |
| Function | A reusable block of code designed to perform a particular task. |
| Parameter | A placeholder variable inside a function definition. |
| Argument | The actual value passed to the function when it is called. |

---

## 💡 Practice Tips

1. **Keep the Console Open!** When writing JS, always have your browser DevTools Console open (F12 or Right Click -> Inspect). Errors will show up there.
2. **Use `const` by default.** Only use `let` if you know the variable's value will need to change later. Never use `var`.
3. **Remember arrays are 0-indexed.** The first item is at index 0, not 1!
4. **Use camelCase** for variable names (e.g., `myFavoriteColor`, not `my_favorite_color`).

---

## 📝 What's Next?
✅ Add JavaScript to a web page
✅ Work with variables and data types
✅ Use conditionals to make decisions
✅ Create loops to repeat actions
✅ Work with arrays and functions

In the next phase, we'll learn how to use JavaScript to actually change the HTML on the page!
