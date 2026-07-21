# Phase 13: DOM Manipulation

Welcome to Phase 13! In this phase, we'll dive into the DOM (Document Object Model). The DOM is what bridges our JavaScript code to our HTML web pages. By mastering the DOM, you'll be able to create dynamic, interactive websites that respond to user actions.

---

## 🎯 What You'll Learn
*   What the DOM is and how it represents your web page.
*   How to select HTML elements using JavaScript.
*   How to modify element text, HTML, styles, and attributes.
*   How to create and add new elements to the page dynamically.
*   How to remove elements from the page.
*   How to traverse the DOM tree (moving between parents, children, and siblings).

---

## 📚 Key Concepts

### 1. What is the DOM?
The DOM (Document Object Model) is a programming interface for web documents. It represents the page so that programs can change the document structure, style, and content. The DOM represents the document as nodes and objects. Think of it as a **family tree** for your HTML.

### 2. The `document` Object
The `document` object is the root of the DOM tree. It provides properties and methods to access all other nodes (elements) in the document.

### 3. Selecting Elements
To manipulate an element, you first need to find (select) it.
*   `document.getElementById('id')`: Selects a single element by its ID.
*   `document.querySelector('.class')`: Selects the first element that matches a CSS selector.
*   `document.querySelectorAll('.class')`: Selects all elements matching a CSS selector.
*   `document.getElementsByClassName('class')`: Selects all elements with a specific class.
*   `document.getElementsByTagName('tag')`: Selects all elements with a specific tag.

### 4. Modifying Elements
Once selected, you can change an element's content, styles, and classes.
*   **Content:**
    *   `textContent`: Changes text, ignores HTML tags.
    *   `innerHTML`: Parses HTML tags inside the content.
    *   `innerText`: Similar to textContent but respects CSS styling (e.g., hidden text).
*   **Styles:** `element.style.color = 'red'`
*   **Attributes:** `setAttribute('src', 'image.jpg')`, `getAttribute()`, `removeAttribute()`
*   **Classes:** `element.classList.add()`, `remove()`, `toggle()`, `contains()`

### 5. Creating and Removing Elements
*   **Create:** `let newDiv = document.createElement('div')`
*   **Add:** `parentElement.appendChild(newDiv)` or `parentElement.append(newDiv)`
*   **Remove:** `element.remove()` or `parent.removeChild(element)`

### 6. Traversing the DOM
Navigating between related elements:
*   `parentElement`, `children`, `firstElementChild`, `lastElementChild`
*   `nextElementSibling`, `previousElementSibling`

---

## 🧠 Key Terminology

| Term | Definition |
| :--- | :--- |
| **DOM** | Document Object Model; an object-oriented representation of a web page. |
| **Node** | Any object in the DOM tree (element, text, comment). |
| **Element** | A specific type of node that corresponds to an HTML tag. |
| **Query Selector** | A method to select elements using CSS syntax. |
| **classList** | A property that returns a collection of the class attributes of the element. |

---

## 💡 Practice Tips
1.  **Use `querySelector`:** It's the most versatile selection method because you can use any valid CSS selector.
2.  **`console.dir()` is your friend:** If you want to see all the properties and methods available on an element, use `console.dir(element)` instead of `console.log(element)`.
3.  **Prefer `textContent` over `innerHTML`:** Unless you explicitly need to render HTML tags, use `textContent` as it's faster and more secure against XSS (Cross-Site Scripting) attacks.

---

## 📝 What's Next?
*   ✅ Selecting DOM elements
*   ✅ Modifying elements
*   ✅ Creating and removing elements
*   ✅ Traversing the DOM
*   Next up: **Phase 14: Events & Interactivity** - Learn how to make your page react to clicks, typing, and more!
