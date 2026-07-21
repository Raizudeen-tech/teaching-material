# Phase 7: Semantic HTML & Best Practices

Welcome to Phase 7! Now that you know the basics of HTML, it's time to learn how to write *good* HTML. This phase focuses on semantic HTML, accessibility, and SEO best practices.

---
## 🎯 What You'll Learn
- The difference between structural meaning (semantic) and visual appearance.
- Why semantic HTML is crucial for accessibility, SEO, and code maintainability.
- How to use semantic structural elements (`<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<aside>`, `<footer>`).
- When to use `<div>` and `<span>` vs semantic elements.
- Basic accessibility practices (alt text, ARIA, headings).
- Proper use of HTML entities.

---
## 📚 Key Concepts

### 1. What is Semantic HTML?
Semantic HTML means using HTML elements for their given meaning, rather than how they look. A `<button>` means "this is something you can click to perform an action", not "this is a grey rectangle with text".

### 2. The Big Three: Accessibility, SEO, Maintainability
- **Accessibility (A11y):** Screen readers use semantic tags to help visually impaired users navigate.
- **SEO:** Search engines (like Google) use semantic tags to understand the most important parts of your content.
- **Maintainability:** Semantic tags make your code easier for other developers to read and understand.

### 3. Semantic Structure Elements
- `<header>`: Introductory content or navigation.
- `<nav>`: Major navigation links.
- `<main>`: The primary content of the document.
- `<article>`: A self-contained piece of content (like a blog post).
- `<section>`: A thematic grouping of content.
- `<aside>`: Content tangentially related (sidebars).
- `<footer>`: The bottom of a page or section (copyright, links).

### 4. `<div>` vs Semantic Elements
Use semantic elements whenever possible! Only use `<div>` (a generic container) when no semantic element fits, or strictly for styling purposes in CSS.

### 5. Accessibility Basics
- **Alt text:** Always provide `alt="..."` for `<img>` tags.
- **Heading Hierarchy:** Never skip heading levels (e.g., `<h1>` to `<h3>` is bad).
- **Keyboard Navigation:** Users should be able to tab through interactive elements.

### 6. HTML Entities
Used to display reserved characters or special symbols:
- `&amp;` for `&`
- `&lt;` for `<`
- `&gt;` for `>`
- `&nbsp;` for a non-breaking space
- `&copy;` for `©`

---
## 🧠 Key Terminology
| Term | Definition |
|------|------------|
| Semantic | Relating to meaning in language or logic. |
| Accessibility | Designing products to be usable by people with disabilities. |
| SEO | Search Engine Optimization; making your site rank higher in search results. |
| ARIA | Accessible Rich Internet Applications; attributes that help assistive technologies. |

---
## 💡 Practice Tips
1. Always ask yourself: "What *is* this content?" before choosing a tag.
2. Imagine reading your page without any styles applied—does the order and structure make sense?
3. Run your code through the W3C Validator to catch errors.

---
## 📝 What's Next?
- [x] Understand semantic meaning.
- [x] Use structural HTML5 elements.
- [x] Apply basic accessibility rules.
Next up: Styling our semantic pages with CSS in Phase 8!
