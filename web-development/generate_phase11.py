import os

base_path = "/home/lucifer/Projects/teaching-material/web-development/11_responsive_design/"
os.makedirs(os.path.join(base_path, "examples"), exist_ok=True)
os.makedirs(os.path.join(base_path, "exercises"), exist_ok=True)
os.makedirs(os.path.join(base_path, "solutions"), exist_ok=True)

readme = """# Phase 11: Responsive Design & Media Queries

Welcome to Phase 11! In this phase, we'll learn how to make websites look great on all devices, from tiny smartphones to massive desktop monitors. Responsive design is a core skill for any modern web developer.

---

## 🎯 What You'll Learn
* The principles of responsive design and why it matters
* How to use the viewport meta tag
* The differences between mobile-first and desktop-first approaches
* How to write and use media queries
* Using responsive units (%, em, rem, vh, vw) vs fixed units (px)
* Making images and typography responsive
* Utilizing CSS variables (custom properties) for theming and maintainability
* Testing designs using browser DevTools

---

## 📚 Key Concepts

### 1. What is Responsive Design?
Responsive web design is the practice of building a website so that it automatically adapts its layout and content to fit the screen size of the device it's being viewed on. With mobile traffic making up over half of all web traffic globally, your site *must* work on phones!

### 2. The Viewport Meta Tag
This single line of HTML is crucial for responsive design. It tells the mobile browser not to zoom out and show the desktop version of the site, but rather to set the width of the page to the width of the device screen.
```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

### 3. Media Queries
Media queries allow you to apply CSS rules only when certain conditions are met, such as when the screen width is above or below a certain size.

```css
/* Base styles applied to all screen sizes */
body {
  font-size: 16px;
}

/* Styles applied ONLY when the screen is 768px or wider */
@media (min-width: 768px) {
  body {
    font-size: 18px;
  }
}
```
**Common Breakpoints:**
* Mobile: `320px` - `480px`
* Tablet: `481px` - `768px`
* Laptop: `769px` - `1024px`
* Desktop: `1025px` - `1200px`+

### 4. Mobile-First vs Desktop-First
* **Mobile-First:** Write the base CSS for mobile devices, then use `min-width` media queries to add styles for larger screens. (Industry standard and recommended!)
* **Desktop-First:** Write the base CSS for desktops, then use `max-width` media queries to adjust for smaller screens.

### 5. Responsive Units
* `px`: Absolute unit (fixed). Good for small borders.
* `%`: Relative to the parent container's size.
* `vw` / `vh`: Relative to the viewport (window) width or height. `100vw` = 100% of screen width.
* `em` / `rem`: Relative to font size. `rem` is relative to the root (`<html>`) font size, making it great for accessibility.

### 6. Responsive Images & Typography
Make images flexible so they don't overflow their containers:
```css
img {
  max-width: 100%;
  height: auto;
}
```
For typography, you can use fluid typography functions like `clamp()`:
```css
h1 {
  /* min size, preferred size (scales), max size */
  font-size: clamp(2rem, 5vw, 4rem); 
}
```

### 7. CSS Variables (Custom Properties)
CSS variables let you store values (like colors or fonts) and reuse them throughout your stylesheet. They are incredibly useful for maintaining responsive designs and themes.
```css
:root {
  --primary-color: #3498db;
}
.button {
  background-color: var(--primary-color);
}
```

---

## 🧠 Key Terminology

| Term | Definition |
|------|------------|
| Viewport | The user's visible area of a web page. |
| Media Query | A CSS technique used to apply different styles based on device characteristics (like width). |
| Breakpoint | The specific pixel width at which a media query triggers a change in layout. |
| Mobile-First | Designing the mobile experience first, then progressively enhancing for larger screens. |
| `clamp()` | A CSS function that sets a value between a defined minimum and maximum, with a preferred flexible value. |

---

## 💡 Practice Tips

1. **Always include the viewport tag.** Without it, media queries on actual phones won't work properly.
2. **Design mobile-first.** It forces you to prioritize content and usually results in cleaner, faster code.
3. **Use DevTools.** Press F12 in your browser and click the "Device Toggle" icon to test your site at different screen sizes without needing physical devices.
4. **Don't hardcode widths.** Use `max-width` or `%` instead of fixed `px` widths for containers to allow them to shrink on small screens.

---

## 📝 What's Next?
✅ Understand responsive design principles
✅ Use the viewport meta tag
✅ Write media queries
✅ Implement responsive layouts and typography
✅ Use CSS variables

Next up, we will dive into the world of interactivity with **Phase 12: JavaScript Basics**!
"""

with open(os.path.join(base_path, "README.md"), "w") as f:
    f.write(readme)

ex01_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <!-- Essential for responsive design: -->
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Media Queries Example</title>
    <link rel="stylesheet" href="01_media_queries.css">
</head>
<body>
    <!-- ==========================================
         Example 1: Basic Media Queries
         This page changes background color and text
         size depending on screen width.
         ========================================== -->
    <div class="container">
        <h1>Responsive Design with Media Queries</h1>
        <p>Resize your browser window to see the magic happen!</p>
        <div class="device-indicator">
            <span class="mobile-text">📱 You are on a Mobile screen</span>
            <span class="tablet-text">💊 You are on a Tablet screen</span>
            <span class="desktop-text">💻 You are on a Desktop screen</span>
        </div>
    </div>
    <!-- 🎉 Congratulations on your first responsive page! -->
</body>
</html>"""

ex01_css = """/* ==========================================
   Example 1: Media Queries CSS
   Demonstrating mobile-first approach.
   ========================================== */

/* 1. Base Styles (Mobile First) - applies to ALL screens */
body {
    font-family: Arial, sans-serif;
    margin: 0;
    padding: 20px;
    background-color: #ffeaa7; /* Yellowish for mobile */
    color: #333;
    transition: background-color 0.5s ease; /* Smooth transition */
}

.container {
    max-width: 100%;
    margin: 0 auto;
    text-align: center;
}

h1 {
    font-size: 1.5rem; /* Smaller font for mobile */
}

/* Hide tablet and desktop text by default */
.tablet-text, .desktop-text {
    display: none;
}
.mobile-text {
    display: block;
    font-weight: bold;
    color: #d63031;
}

/* ------------------------------------------ */
/* 2. Tablet Breakpoint (min-width: 768px)    */
/* ------------------------------------------ */
@media (min-width: 768px) {
    body {
        background-color: #81ecec; /* Cyan for tablet */
        padding: 40px;
    }
    
    h1 {
        font-size: 2.5rem;
    }

    /* Update indicator */
    .mobile-text { display: none; }
    .tablet-text { 
        display: block; 
        font-weight: bold;
        color: #00cec9;
    }
}

/* ------------------------------------------ */
/* 3. Desktop Breakpoint (min-width: 1024px)  */
/* ------------------------------------------ */
@media (min-width: 1024px) {
    body {
        background-color: #a29bfe; /* Purple for desktop */
        padding: 60px;
    }
    
    h1 {
        font-size: 3.5rem;
    }

    .container {
        max-width: 800px; /* Constrain width on large screens */
    }

    /* Update indicator */
    .tablet-text { display: none; }
    .desktop-text { 
        display: block; 
        font-weight: bold;
        color: #6c5ce7;
    }
}
"""

with open(os.path.join(base_path, "examples", "01_media_queries.html"), "w") as f:
    f.write(ex01_html)
with open(os.path.join(base_path, "examples", "01_media_queries.css"), "w") as f:
    f.write(ex01_css)


ex02_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Responsive Navbar</title>
    <link rel="stylesheet" href="02_responsive_navbar.css">
</head>
<body>
    <!-- ==========================================
         Example 2: Responsive Navbar (CSS Only)
         Uses the "checkbox hack" to toggle a mobile menu.
         ========================================== -->
    <nav class="navbar">
        <div class="logo">MyBrand</div>
        
        <!-- Checkbox hack for mobile menu toggle -->
        <input type="checkbox" id="menu-toggle" class="menu-toggle">
        <label for="menu-toggle" class="hamburger">&#9776;</label>

        <ul class="nav-links">
            <li><a href="#">Home</a></li>
            <li><a href="#">About</a></li>
            <li><a href="#">Services</a></li>
            <li><a href="#">Contact</a></li>
        </ul>
    </nav>
    <main>
        <h2>Welcome to our site!</h2>
        <p>Resize the window to see the navbar collapse into a hamburger menu.</p>
    </main>
</body>
</html>"""

ex02_css = """/* ==========================================
   Example 2: Responsive Navbar CSS
   ========================================== */

body {
    margin: 0;
    font-family: sans-serif;
}

.navbar {
    background-color: #2d3436;
    color: white;
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 20px;
}

.logo {
    font-size: 1.5rem;
    font-weight: bold;
}

.nav-links {
    list-style: none;
    margin: 0;
    padding: 0;
    display: flex; /* Horizontal by default */
}

.nav-links li a {
    color: white;
    text-decoration: none;
    padding: 10px 15px;
    display: block;
}

.nav-links li a:hover {
    background-color: #636e72;
}

/* Hide checkbox and hamburger icon on desktop */
.menu-toggle {
    display: none;
}
.hamburger {
    display: none;
    font-size: 1.8rem;
    cursor: pointer;
}

/* ------------------------------------------ */
/* Mobile Styles (max-width: 768px)           */
/* Using desktop-first approach for variety   */
/* ------------------------------------------ */
@media (max-width: 768px) {
    .hamburger {
        display: block; /* Show hamburger icon */
    }

    .nav-links {
        display: none; /* Hide links by default on mobile */
        flex-direction: column;
        width: 100%;
        background-color: #2d3436;
        position: absolute;
        top: 50px;
        left: 0;
    }

    .nav-links li {
        text-align: center;
        border-top: 1px solid #636e72;
    }

    /* Checkbox Hack: When checkbox is checked, show the nav-links */
    .menu-toggle:checked ~ .nav-links {
        display: flex;
    }
}

main { padding: 20px; }
"""

with open(os.path.join(base_path, "examples", "02_responsive_navbar.html"), "w") as f:
    f.write(ex02_html)
with open(os.path.join(base_path, "examples", "02_responsive_navbar.css"), "w") as f:
    f.write(ex02_css)


ex03_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Responsive Cards</title>
    <link rel="stylesheet" href="03_responsive_cards.css">
</head>
<body>
    <!-- ==========================================
         Example 3: Responsive Card Grid
         1 col (mobile) -> 2 cols (tablet) -> 3 cols (desktop)
         ========================================== -->
    <div class="card-grid">
        <div class="card">
            <h3>Card 1</h3>
            <p>This is some content for the first card. Flexbox makes this easy!</p>
        </div>
        <div class="card">
            <h3>Card 2</h3>
            <p>This is some content for the second card. It adapts to the screen size.</p>
        </div>
        <div class="card">
            <h3>Card 3</h3>
            <p>This is some content for the third card. Responsive design is awesome!</p>
        </div>
    </div>
</body>
</html>"""

ex03_css = """/* ==========================================
   Example 3: Responsive Cards CSS
   ========================================== */

body {
    font-family: sans-serif;
    padding: 20px;
    background-color: #f1f2f6;
}

.card-grid {
    display: flex;
    flex-wrap: wrap; /* Important: allow wrapping */
    gap: 20px;
    max-width: 1200px;
    margin: 0 auto;
}

.card {
    background-color: white;
    padding: 20px;
    border-radius: 8px;
    box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    
    /* Mobile-first: 100% width */
    width: 100%;
    box-sizing: border-box; /* Include padding in width calculation */
}

/* ------------------------------------------ */
/* Tablet Breakpoint                          */
/* ------------------------------------------ */
@media (min-width: 768px) {
    .card {
        /* 2 columns: 50% width minus half the gap */
        width: calc(50% - 10px); 
    }
}

/* ------------------------------------------ */
/* Desktop Breakpoint                         */
/* ------------------------------------------ */
@media (min-width: 1024px) {
    .card {
        /* 3 columns: 33.33% width minus proportional gap */
        width: calc(33.333% - 13.333px); 
    }
}
"""

with open(os.path.join(base_path, "examples", "03_responsive_cards.html"), "w") as f:
    f.write(ex03_html)
with open(os.path.join(base_path, "examples", "03_responsive_cards.css"), "w") as f:
    f.write(ex03_css)


ex04_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CSS Variables</title>
    <link rel="stylesheet" href="04_css_variables.css">
</head>
<body>
    <!-- ==========================================
         Example 4: CSS Variables
         ========================================== -->
    <header class="main-header">
        <h1>Theme Powered by CSS Variables</h1>
    </header>
    
    <main class="content">
        <p>This text uses the primary text color variable.</p>
        <button class="btn">Primary Action</button>
        <button class="btn btn-secondary">Secondary Action</button>
    </main>
</body>
</html>"""

ex04_css = """/* ==========================================
   Example 4: CSS Variables CSS
   ========================================== */

/* Define variables on the :root (html element) */
:root {
    --primary-color: #0984e3;
    --secondary-color: #d63031;
    --bg-color: #dfe6e9;
    --text-color: #2d3436;
    --spacing-unit: 16px;
    --border-radius: 4px;
}

body {
    background-color: var(--bg-color);
    color: var(--text-color);
    font-family: sans-serif;
    margin: 0;
}

.main-header {
    background-color: var(--primary-color);
    color: white;
    padding: calc(var(--spacing-unit) * 2); /* Using math with variables! */
    text-align: center;
}

.content {
    padding: var(--spacing-unit);
    max-width: 800px;
    margin: 0 auto;
}

.btn {
    background-color: var(--primary-color);
    color: white;
    padding: var(--spacing-unit);
    border: none;
    border-radius: var(--border-radius);
    cursor: pointer;
    font-size: 1rem;
}

.btn-secondary {
    background-color: var(--secondary-color);
}

/* The beauty of variables: easily change themes with a media query! */
@media (prefers-color-scheme: dark) {
    :root {
        --bg-color: #2d3436;
        --text-color: #dfe6e9;
        --primary-color: #74b9ff; /* Lighter blue for dark mode */
    }
}
"""

with open(os.path.join(base_path, "examples", "04_css_variables.html"), "w") as f:
    f.write(ex04_html)
with open(os.path.join(base_path, "examples", "04_css_variables.css"), "w") as f:
    f.write(ex04_css)


exer01_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Exercise 1: Responsive Page</title>
    <link rel="stylesheet" href="01_responsive_page.css">
</head>
<body>
    <!-- ==========================================
         Exercise 1: Make it Responsive (Medium)
         This page currently has a fixed 3-column layout.
         Your task is to modify the CSS to make it stack 
         into 1 column on mobile, and 3 columns on desktop.
         ========================================== -->
    <div class="row">
        <div class="column">
            <h2>Column 1</h2>
            <p>Some text here.</p>
        </div>
        <div class="column">
            <h2>Column 2</h2>
            <p>Some text here.</p>
        </div>
        <div class="column">
            <h2>Column 3</h2>
            <p>Some text here.</p>
        </div>
    </div>
</body>
</html>"""

exer01_css = """/* ==========================================
   Exercise 1: Responsive Page
   Task: Use media queries to change the .column width
   - Mobile (default): 100%
   - Desktop (min-width: 768px): 33.33%
   ========================================== */

* {
    box-sizing: border-box;
}

body {
    font-family: sans-serif;
    padding: 20px;
}

.row {
    display: flex;
    flex-wrap: wrap; /* Enables wrapping */
}

.column {
    background-color: #eee;
    padding: 20px;
    border: 1px solid #ccc;
    
    /* YOUR CODE HERE */
    /* Hint: Set the default mobile width here */
    width: 33.33%; /* REMOVE THIS AND FIX IT! */
}

/* YOUR CODE HERE */
/* Hint: Add a media query for desktop to set width to 33.33% */

"""

with open(os.path.join(base_path, "exercises", "01_responsive_page.html"), "w") as f:
    f.write(exer01_html)
with open(os.path.join(base_path, "exercises", "01_responsive_page.css"), "w") as f:
    f.write(exer01_css)


exer02_html = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Exercise 2: Mobile First</title>
    <link rel="stylesheet" href="02_mobile_first.css">
</head>
<body>
    <!-- ==========================================
         Exercise 2: Mobile First Design (Easy)
         Style this landing page mobile-first.
         ========================================== -->
    <header class="hero">
        <h1>Welcome</h1>
    </header>
    <section class="features">
        <div class="feature">Feature 1</div>
        <div class="feature">Feature 2</div>
    </section>
</body>
</html>"""

exer02_css = """/* ==========================================
   Exercise 2: Mobile First
   Task:
   1. Style .hero and .features for mobile first.
   2. Use a media query (min-width: 768px) to change 
      .features from a vertical stack to a horizontal flex row.
   ========================================== */

body { margin: 0; font-family: sans-serif; }

.hero {
    background: coral;
    color: white;
    text-align: center;
    padding: 50px 20px;
}

.features {
    /* YOUR CODE HERE */
    /* Set default display and gap for mobile */
}

.feature {
    background: #f4f4f4;
    padding: 20px;
    text-align: center;
    border: 1px solid #ddd;
}

/* YOUR CODE HERE */
/* Add media query for min-width: 768px to make .features a flex row */

"""

with open(os.path.join(base_path, "exercises", "02_mobile_first.html"), "w") as f:
    f.write(exer02_html)
with open(os.path.join(base_path, "exercises", "02_mobile_first.css"), "w") as f:
    f.write(exer02_css)


sol01_css = """/* ==========================================
   Solution 1: Responsive Page
   ========================================== */

* {
    box-sizing: border-box;
}

body {
    font-family: sans-serif;
    padding: 20px;
}

.row {
    display: flex;
    flex-wrap: wrap;
}

.column {
    background-color: #eee;
    padding: 20px;
    border: 1px solid #ccc;
    
    /* Mobile-first: Full width */
    width: 100%; 
}

/* Desktop breakpoint */
@media (min-width: 768px) {
    .column {
        width: 33.33%; /* 3 columns on larger screens */
    }
}
"""

sol02_css = """/* ==========================================
   Solution 2: Mobile First
   ========================================== */

body { margin: 0; font-family: sans-serif; }

.hero {
    background: coral;
    color: white;
    text-align: center;
    padding: 50px 20px;
}

/* Mobile-first approach */
.features {
    display: flex;
    flex-direction: column; /* Stack vertically on mobile */
    gap: 20px;
    padding: 20px;
}

.feature {
    background: #f4f4f4;
    padding: 20px;
    text-align: center;
    border: 1px solid #ddd;
}

/* Progressive enhancement for larger screens */
@media (min-width: 768px) {
    .features {
        flex-direction: row; /* Side-by-side on desktop */
    }
    
    .feature {
        flex: 1; /* Make columns take equal space */
    }
}
"""

with open(os.path.join(base_path, "solutions", "01_responsive_page.css"), "w") as f:
    f.write(sol01_css)
with open(os.path.join(base_path, "solutions", "02_mobile_first.css"), "w") as f:
    f.write(sol02_css)
