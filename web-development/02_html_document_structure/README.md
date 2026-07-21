# Phase 2: HTML Document Structure

Welcome to Phase 2! Now that we know what HTML is, it's time to understand how it's actually written. We'll explore the foundational structure of an HTML document, understand the difference between tags and elements, and learn how elements can be nested inside one another.

---

## 🎯 What You'll Learn

*   The anatomy of an HTML document (`DOCTYPE`, `html`, `head`, `body`)
*   What metadata is and why the `<head>` section is important
*   The difference between tags, elements, and attributes
*   Proper nesting and indentation (the Parent/Child relationship)
*   The difference between block-level and inline elements
*   How to write HTML comments
*   How to view the source code of any web page

---

## 📚 Key Concepts

### 1. HTML Document Structure
Every modern HTML document follows a strict, required structure.
*   `<!DOCTYPE html>`: Not a tag, but a declaration. It tells the browser "Expect modern HTML5 here."
*   `<html>`: The root element that wraps everything else on the page.
*   `<head>`: The "brain" of the page. It contains behind-the-scenes info for the browser and search engines.
*   `<body>`: The "body" of the page. It contains everything the user actually sees.

### 2. The `<head>` Section
The head contains **metadata** (data about data).
*   `<title>`: Sets the title of the tab in your browser. Important for SEO!
*   `<meta charset="UTF-8">`: Tells the browser which character encoding to use (UTF-8 covers almost all characters and emojis).
*   `<meta name="viewport">`: Crucial for making websites look good on mobile devices.

### 3. Tags vs. Elements vs. Attributes
*   **Tag:** The commands in angle brackets. e.g., `<p>` (opening tag) and `</p>` (closing tag).
*   **Element:** The complete set: the opening tag, the content inside, and the closing tag.
    *   Example: `<p>Hello world!</p>` is an entire paragraph *element*.
*   **Attribute:** Extra information provided inside the opening tag.
    *   Example: `<a href="link.html">` - `href` is the attribute name, `link.html` is the attribute value.

### 4. Nesting and Indentation (Parent/Child)
Elements go inside other elements. This is called **nesting**.
> 💡 **Analogy:** Think of Russian nesting dolls. You have a big doll (Parent), and inside it is a smaller doll (Child).

To make code readable, we indent nested elements using the Tab key or spaces.
```html
<div> <!-- Parent -->
    <p> <!-- Child -->
        <strong>Important text</strong> <!-- Grandchild -->
    </p>
</div>
```

### 5. Block vs. Inline Elements
Browsers display elements in two primary ways:
*   **Block Elements:** Take up the full width available and always start on a new line (like stacking building blocks).
    *   Examples: `<div>`, `<p>`, `<h1>` to `<h6>`
*   **Inline Elements:** Only take up as much width as necessary and sit side-by-side with other content. They do not start a new line.
    *   Examples: `<span>`, `<a>`, `<strong>`, `<em>`

### 6. HTML Comments
Comments are notes for developers that the browser ignores. They don't show up on the screen.
Syntax: `<!-- This is a comment -->`

---

## 🧠 Key Terminology

| Term | Definition |
| :--- | :--- |
| **Boilerplate** | The standard base code needed to start a project (like the basic HTML structure). |
| **Metadata** | Invisible information about the page located in the `<head>`. |
| **Element** | The opening tag, content, and closing tag combined. |
| **Attribute** | Extra settings/information added inside an opening tag. |
| **Nesting** | Placing an HTML element completely inside another element. |
| **Block Element** | An element that forces a new line and takes up full width. |
| **Inline Element** | An element that flows with text and doesn't break to a new line. |

---

## 💡 Practice Tips

1.  **Format Document:** In VS Code, you can right-click and select "Format Document" (or Shift+Alt+F) to automatically fix your indentation!
2.  **Use Emmet:** Type `!` and press Enter or Tab in an empty HTML file in VS Code. It will instantly generate the complete HTML boilerplate for you!
3.  **View Page Source:** Go to any website, right-click, and select "View Page Source". You can see the HTML structure of any page on the web!

---

## 📝 What's Next?

✅ You understand the boilerplate HTML structure.
✅ You know the difference between `<head>` and `<body>`.
✅ You understand parent/child nesting and block vs. inline.

Next, we will move to Phase 3 and explore various text elements and formatting!
