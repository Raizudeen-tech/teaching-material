# Phase 8: CSS Basics & Selectors

Welcome to Phase 8! Now that we have the "skeleton" of our websites (HTML), it's time to add the "skin and clothes". CSS (Cascading Style Sheets) is the language we use to style our web pages.

---
## 🎯 What You'll Learn
- What CSS is and how to add it to your HTML pages.
- CSS Syntax (`selector { property: value; }`).
- The three ways to include CSS (Inline, Internal, External).
- Basic Selectors (Element, Class, ID).
- Advanced Selectors (Grouping, Descendant, Child, Pseudo-classes).
- Styling colors and typography (including Google Fonts).
- CSS Units (px, em, rem, %, vh, vw).
- Background properties.
- The Cascade and Specificity (why some rules override others).

---
## 📚 Key Concepts

### 1. What is CSS?
CSS stands for Cascading Style Sheets. If HTML is the noun (a paragraph), CSS is the adjective (a red paragraph).

### 2. Three Ways to Add CSS
1. **Inline:** `<h1 style="color: red;">` (Avoid when possible)
2. **Internal:** Inside a `<style>` tag in the `<head>` (Good for single pages)
3. **External:** Linked via `<link rel="stylesheet" href="style.css">` (Best practice!)

### 3. CSS Syntax
```css
selector {
  property: value;
}
/* Example */
p {
  color: blue;
}
```

### 4. Basic Selectors
- **Element (`p`):** Targets all `<p>` elements.
- **Class (`.button`):** Targets elements with `class="button"`. Reusable!
- **ID (`#header`):** Targets the element with `id="header"`. Unique per page!

### 5. Advanced Selectors
- **Grouping:** `h1, h2 { color: red; }` (Both h1 and h2)
- **Descendant:** `div p { color: blue; }` (Paragraphs ANYWHERE inside a div)
- **Child:** `div > p { color: green; }` (Paragraphs DIRECTLY inside a div)
- **Pseudo-class:** `a:hover { color: purple; }` (Styling a state, like hovering with a mouse)

### 6. Specificity and The Cascade
If two rules target the same element, which wins?
- ID beats Class.
- Class beats Element.
- External stylesheets cascade (rules lower down override rules higher up).

---
## 🧠 Key Terminology
| Term | Definition |
|------|------------|
| Selector | The part of CSS that targets the HTML element to style. |
| Property | The feature you are changing (e.g., `color`, `font-size`). |
| Value | The specific style applied to the property (e.g., `red`, `16px`). |
| Specificity | The set of rules the browser uses to decide which style to apply when conflicts occur. |

---
## 💡 Practice Tips
1. Keep CSS in external files as much as possible for clean code.
2. Use classes instead of IDs for styling. IDs are better reserved for JavaScript and fragment links.
3. Use Comments `/* like this */` in your CSS to keep it organized!

---
## 📝 What's Next?
- [x] Link external stylesheets.
- [x] Target elements using classes and IDs.
- [x] Style text and colors.
Next up: Mastering the Box Model in Phase 9!
