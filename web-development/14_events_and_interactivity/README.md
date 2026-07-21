# Phase 14: Events & Interactivity

Welcome to Phase 14! Now that you can manipulate the DOM, it's time to make your pages react to what the user does. Events are the heartbeat of interactive web applications.

---

## 🎯 What You'll Learn
*   What events are and how the browser detects them.
*   How to use `addEventListener()` to listen for events.
*   Common events (clicks, typing, form submissions).
*   The Event Object and what information it holds.
*   Event propagation (Bubbling vs. Capturing).
*   Preventing default behaviors and stopping event propagation.
*   Event Delegation (an advanced but crucial pattern).

---

## 📚 Key Concepts

### 1. What are Events?
Events are actions or occurrences that happen in the system you are programming, which the system tells you about so your code can react to them. Examples: clicking a button, hovering over an element, pressing a key on the keyboard, or submitting a form.

### 2. Adding Event Listeners
The best way to handle events is using `addEventListener()`. It attaches an event handler to a specific element without overwriting existing handlers.
```javascript
const btn = document.querySelector('button');
btn.addEventListener('click', function() {
    console.log('Button clicked!');
});
```

### 3. Common Events
*   **Mouse:** `click`, `dblclick`, `mouseenter`, `mouseleave`, `mousemove`
*   **Keyboard:** `keydown` (key pressed), `keyup` (key released), `keypress`
*   **Form:** `submit` (form submitted), `change` (input value changed), `input`, `focus`, `blur`
*   **Window:** `load`, `resize`, `scroll`

### 4. The Event Object
When an event occurs, the browser creates an Event Object containing details about the event, and passes it as an argument to your handler function.
*   `event.target`: The element that triggered the event.
*   `event.type`: The type of event (e.g., "click").
*   `event.key`: The specific key pressed (for keyboard events).

### 5. Event Propagation & Event Delegation
*   **Bubbling:** When an event happens on an element, it first runs the handlers on it, then on its parent, then all the way up on other ancestors.
*   `event.stopPropagation()`: Stops the event from bubbling up.
*   `event.preventDefault()`: Stops the browser's default behavior (like following a link or submitting a form to a new page).
*   **Event Delegation:** Instead of adding listeners to multiple child elements, you add a single listener to their parent element and use `event.target` to figure out which child triggered the event.

---

## 🧠 Key Terminology

| Term | Definition |
| :--- | :--- |
| **Event Listener** | A function that waits for a specific event to occur. |
| **Event Object** | An object containing information about the event that just happened. |
| **Event Bubbling** | The process where an event triggered on a child element travels up the DOM tree to its parents. |
| **Event Delegation** | A technique involving adding event listeners to a parent element instead of adding them to the descendant elements. |

---

## 💡 Practice Tips
1.  **Always use `addEventListener`:** Avoid using inline `onclick` attributes in HTML, as they mix content and behavior and you can only have one inline handler per event type.
2.  **Use `preventDefault` on forms:** By default, HTML forms refresh the page when submitted. Use `event.preventDefault()` in your submit handler to handle the data with JS instead.
3.  **Inspect the Event Object:** Put `console.log(event)` inside your listener to see all the data the browser gives you!

---

## 📝 What's Next?
*   ✅ Handling user clicks and inputs
*   ✅ Working with the Event Object
*   ✅ Form validation
*   ✅ Event delegation
*   Next up: **Phase 15: Asynchronous JavaScript**
