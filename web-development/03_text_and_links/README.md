# Phase 3: Text & Links

Welcome to Phase 3! Now that you know the basic structure of a web page, it's time to fill it with content. In this phase, we'll dive deep into working with text—headings, paragraphs, formatting—and the true superpower of the web: Links!

---
## 🎯 What You'll Learn
*   Structuring text with headings (h1-h6) and paragraphs
*   Formatting text for emphasis and semantic meaning
*   Understanding the difference between visual and semantic formatting
*   Creating hyperlinks to connect pages together
*   Using relative vs. absolute URLs
*   Adding email, phone, and anchor links

---
## 📚 Key Concepts

### 1. Headings & Hierarchy
Headings (`<h1>` through `<h6>`) structure your document like an outline. 
*   `<h1>` is the main title. There should usually be only one per page.
*   `<h2>` acts as major section headings.
*   `<h3>` to `<h6>` represent subsections.
💡 **Tip:** Never skip heading levels (e.g., don't jump from `<h1>` to `<h3>`).

### 2. Paragraphs & Line Breaks
*   `<p>` wraps blocks of text.
*   `<br>` forces a line break within a paragraph (use sparingly, mostly for poetry or addresses).
*   `<hr>` creates a horizontal rule (a line) to separate thematic content.

### 3. Text Formatting
HTML provides tags to add meaning and formatting to text:
*   `<strong>` (Important text, usually bold)
*   `<em>` (Emphasized text, usually italic)
*   `<mark>` (Highlighted text)
*   `<del>` (Deleted text) / `<ins>` (Inserted text)
*   `<sub>` (Subscript) / `<sup>` (Superscript)

### 4. Semantic vs. Visual Formatting
*   `<b>` makes text bold, but `<strong>` means the text is *important*.
*   `<i>` makes text italic, but `<em>` gives the text *emphasis*.
Always prefer semantic tags (`<strong>`, `<em>`) as they help screen readers and search engines understand your content.

### 5. Links: The Backbone of the Web
The `<a>` (anchor) tag creates a hyperlink. The `href` attribute specifies the destination.
*   **Absolute URLs:** Full web addresses (e.g., `https://google.com`). Used for external sites.
*   **Relative URLs:** Paths to files within your own site (e.g., `about.html` or `../contact.html`).
*   **Open in New Tab:** Add `target="_blank"` to open a link in a new tab.

### 6. Special Links
*   **Email:** `href="mailto:someone@example.com"`
*   **Phone:** `href="tel:+1234567890"`
*   **Anchor:** Link to a specific part of a page using an ID (e.g., `href="#section1"` and `<div id="section1">`).

---
## 🧠 Key Terminology

| Term | Definition |
| :--- | :--- |
| **Hierarchy** | The logical structure of content, often defined by heading levels. |
| **Semantic HTML** | Using HTML tags that convey meaning, not just appearance (e.g., `<strong>`). |
| **Absolute URL** | A complete web address including the protocol (http/https) and domain name. |
| **Relative URL** | A partial web address that points to a file relative to the current page's location. |
| **Attribute** | Extra information added to an HTML tag (like `href` in an `<a>` tag). |
| **Anchor Link** | A link that jumps to a specific section on the same web page. |

---
## 💡 Practice Tips
1.  **Use `<h1>` wisely:** Think of it as the title of a book. You only need one!
2.  **Test your links:** Always click your links to make sure they go where you expect.
3.  **Don't overuse `<br>`:** If you need space between blocks of text, use multiple `<p>` tags or CSS later on, not multiple `<br>` tags.
4.  **Use descriptive link text:** Instead of "Click here", use "Read our privacy policy".

---
## 📝 What's Next?
*   ✅ Structuring text with headings and paragraphs
*   ✅ Formatting text semantically
*   ✅ Mastering absolute, relative, and anchor links
*   Next up: **Phase 4: Images, Audio & Video** — let's make things multimedia!
