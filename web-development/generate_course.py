import os

base_path = "/home/lucifer/Projects/teaching-material/web-development/"

files = {
    "03_text_and_links/README.md": """# Phase 3: Text & Links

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
""",
    "03_text_and_links/examples/01_headings.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Headings Example</title>
</head>
<body>
    <!-- 
    ======================================================================
    EXAMPLE: Headings and Hierarchy
    This file demonstrates the 6 levels of HTML headings.
    ======================================================================
    -->
    
    <!-- h1 is the main title of the page. Only use one per page! -->
    <h1>Main Page Title (h1)</h1>
    <p>This is the most important heading on the page.</p>

    <!-- h2 is used for major sections -->
    <h2>Major Section (h2)</h2>
    <p>This starts a main topic under the h1.</p>

    <!-- h3 is for subsections within an h2 -->
    <h3>Subsection (h3)</h3>
    <p>This is a detail under the h2 section.</p>

    <!-- h4, h5, and h6 are for deeper, more specific subsections -->
    <h4>Sub-subsection (h4)</h4>
    <p>Getting more specific.</p>

    <h5>Minor Heading (h5)</h5>
    <p>Even more specific.</p>

    <h6>Smallest Heading (h6)</h6>
    <p>The lowest level of heading in HTML.</p>

    <!-- 🎉 Congratulations! You've learned heading hierarchy! -->
</body>
</html>""",
    "03_text_and_links/examples/02_text_formatting.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Text Formatting</title>
</head>
<body>
    <!-- 
    ======================================================================
    EXAMPLE: Text Formatting Tags
    This file demonstrates how to style and add meaning to text.
    ======================================================================
    -->

    <h2>Semantic vs Visual Tags</h2>
    
    <p>
        <!-- Semantic: Screen readers know this is important -->
        This text is <strong>strongly important</strong>.
    </p>
    
    <p>
        <!-- Semantic: Screen readers will change their tone -->
        This text has <em>emphasis</em>.
    </p>

    <p>
        <!-- Visual only: Just bold, no extra meaning -->
        This text is just <b>bold</b>.
    </p>

    <p>
        <!-- Visual only: Just italic, no extra meaning -->
        This text is just <i>italic</i>.
    </p>

    <hr>
    <h2>Other Formatting Tags</h2>

    <p>You can <mark>highlight</mark> text.</p>
    
    <p>This item is <del>sold out</del> <ins>back in stock!</ins></p>
    
    <p>Water is H<sub>2</sub>O (Subscript).</p>
    
    <p>E = mc<sup>2</sup> (Superscript).</p>

    <p>The fine print usually uses <small>smaller text</small>.</p>

    <hr>
    <h2>Preformatted Text</h2>
    <!-- The <pre> tag preserves spaces and line breaks exactly as typed -->
    <pre>
      *
     ***
    *****
      |
    </pre>

    <!-- 🎉 Congratulations! You know how to format text! -->
</body>
</html>""",
    "03_text_and_links/examples/03_links.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Links Demonstration</title>
</head>
<body>
    <!-- 
    ======================================================================
    EXAMPLE: Types of Links
    This file demonstrates absolute, relative, special, and anchor links.
    ======================================================================
    -->

    <h1>All About Links</h1>
    
    <!-- Anchor links navigation -->
    <nav>
        <h2>Table of Contents</h2>
        <ul>
            <!-- The href starts with # followed by the ID of the element to jump to -->
            <li><a href="#external">External Links</a></li>
            <li><a href="#relative">Relative Links</a></li>
            <li><a href="#special">Special Links</a></li>
        </ul>
    </nav>

    <hr>

    <!-- Adding id="external" creates an anchor target -->
    <h2 id="external">External Links (Absolute URLs)</h2>
    <p>
        <!-- Absolute URL includes https:// -->
        Visit <a href="https://wikipedia.org">Wikipedia</a>.
    </p>
    <p>
        <!-- target="_blank" opens the link in a new tab -->
        Search on <a href="https://google.com" target="_blank">Google (opens in new tab)</a>.
    </p>

    <hr>

    <h2 id="relative">Relative Links</h2>
    <p>
        <!-- Points to another file in the same project -->
        Go to the <a href="01_headings.html">Headings Example</a>.
    </p>

    <hr>

    <h2 id="special">Special Links</h2>
    <p>
        <!-- mailto: opens the default email client -->
        Email us: <a href="mailto:hello@example.com">hello@example.com</a>
    </p>
    <p>
        <!-- tel: initiates a phone call on mobile devices -->
        Call us: <a href="tel:+18005550199">1-800-555-0199</a>
    </p>

    <br><br><br><br><br><br><br><br><br><br><br><br><br><br><br>
    <!-- Link back to top -->
    <a href="#">Back to Top</a>

    <!-- 🎉 Congratulations! You've mastered hyperlinks! -->
</body>
</html>""",
    "03_text_and_links/exercises/01_blog_post.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Exercise: Blog Post</title>
</head>
<body>
    <!-- 
    ======================================================================
    Exercise 1: Create a Blog Post (Easy)
    
    Instructions:
    1. Add an h1 main title for your blog post.
    2. Add an h2 subtitle.
    3. Add 3 sections (using h3 headings).
    4. Write at least one paragraph (<p>) for each section.
    5. Use <strong> and <em> at least once in your text.
    6. Add a horizontal rule (<hr>) between sections.
    ======================================================================
    -->

    <!-- YOUR CODE HERE -->

    <!-- 🎉 Congratulations on writing your first structured article! -->
</body>
</html>""",
    "03_text_and_links/exercises/02_navigation.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Exercise: Navigation</title>
</head>
<body>
    <!-- 
    ======================================================================
    Exercise 2: Page Navigation (Medium)
    
    Instructions:
    1. Create a navigation menu at the top with 3 links.
    2. Create 3 sections below, each with an <h2> and some paragraph text.
    3. Give each <h2> a unique `id` attribute (e.g., id="section1").
    4. Set the `href` of your links to point to those IDs (e.g., href="#section1").
    5. Add enough <br> tags or paragraphs between sections so you can actually 
       see the page scroll when you click the links!
    ======================================================================
    -->

    <!-- YOUR CODE HERE -->

    <!-- 🎉 Congratulations on mastering internal navigation! -->
</body>
</html>""",
    "03_text_and_links/exercises/03_resource_page.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Exercise: Resource Page</title>
</head>
<body>
    <!-- 
    ======================================================================
    Exercise 3: Resource Page (Medium)
    
    Instructions:
    1. Create a page titled "Useful Resources" (h1).
    2. Add a list or paragraphs containing at least 5 absolute links to websites.
    3. Make at least 3 of those links open in a new tab.
    4. Add a "Contact Me" section at the bottom.
    5. In the contact section, add an email link and a phone link.
    ======================================================================
    -->

    <!-- YOUR CODE HERE -->

    <!-- 🎉 Congratulations on completing Phase 3 exercises! -->
</body>
</html>""",
    "03_text_and_links/solutions/01_blog_post.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Solution: Blog Post</title>
</head>
<body>
    <!-- 
    ======================================================================
    SOLUTION: Blog Post
    This is a sample solution for Exercise 1.
    ======================================================================
    -->

    <h1>My Journey Learning Web Development</h1>
    <h2>Week 1: HTML Basics</h2>

    <h3>Getting Started</h3>
    <p>I just started learning HTML, and it is <strong>really fun</strong>! The basic structure makes a lot of sense.</p>
    
    <hr>

    <h3>Tags and Elements</h3>
    <p>I've learned that <em>elements</em> are the building blocks of a webpage, and we use tags to create them.</p>

    <hr>

    <h3>What's Next?</h3>
    <p>Next week, I am going to learn about images and links. I can't wait!</p>

</body>
</html>""",
    "03_text_and_links/solutions/02_navigation.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Solution: Navigation</title>
</head>
<body>
    <!-- 
    ======================================================================
    SOLUTION: Navigation
    This is a sample solution for Exercise 2.
    ======================================================================
    -->

    <nav>
        <strong>Jump to:</strong>
        <a href="#about">About Me</a> | 
        <a href="#hobbies">My Hobbies</a> | 
        <a href="#contact">Contact Info</a>
    </nav>

    <hr>

    <h2 id="about">About Me</h2>
    <p>Hello! I am a student learning how to build awesome websites.</p>
    
    <!-- Spacer to demonstrate scrolling -->
    <br><br><br><br><br><br><br><br><br><br>

    <h2 id="hobbies">My Hobbies</h2>
    <p>I enjoy coding, reading, and hiking in the mountains.</p>

    <!-- Spacer to demonstrate scrolling -->
    <br><br><br><br><br><br><br><br><br><br>

    <h2 id="contact">Contact Info</h2>
    <p>You can find me working hard on my computer!</p>

</body>
</html>""",
    "03_text_and_links/solutions/03_resource_page.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Solution: Resource Page</title>
</head>
<body>
    <!-- 
    ======================================================================
    SOLUTION: Resource Page
    This is a sample solution for Exercise 3.
    ======================================================================
    -->

    <h1>Useful Web Dev Resources</h1>
    
    <h2>Learn to Code</h2>
    <p>
        <a href="https://developer.mozilla.org" target="_blank">MDN Web Docs</a> - The ultimate reference.
    </p>
    <p>
        <a href="https://freecodecamp.org" target="_blank">freeCodeCamp</a> - Free courses and projects.
    </p>
    <p>
        <a href="https://css-tricks.com" target="_blank">CSS-Tricks</a> - Great for front-end styling.
    </p>

    <h2>Tools</h2>
    <p>
        <a href="https://codepen.io">CodePen</a> - Test code in the browser.
    </p>
    <p>
        <a href="https://github.com">GitHub</a> - Host your code.
    </p>

    <hr>

    <h2>Contact Me</h2>
    <p>Have more resources to share?</p>
    <p>Email: <a href="mailto:student@example.com">student@example.com</a></p>
    <p>Phone: <a href="tel:+15551234567">(555) 123-4567</a></p>

</body>
</html>""",
    "04_images_audio_video/README.md": """# Phase 4: Images, Audio & Video

Welcome to Phase 4! A website with just text can be pretty boring. In this phase, we're bringing your pages to life by embedding rich media: images, audio files, and videos!

---
## 🎯 What You'll Learn
*   Embedding images using the `<img>` tag
*   Understanding the crucial importance of `alt` text
*   Choosing the right image formats (JPEG, PNG, SVG, WebP)
*   Adding captions to images with `<figure>` and `<figcaption>`
*   Embedding sound using the `<audio>` tag
*   Embedding video using the `<video>` tag
*   Using `<iframe>` to embed external content like YouTube videos

---
## 📚 Key Concepts

### 1. The Image Tag (`<img>`)
The `<img>` tag is a **self-closing tag** (it has no closing tag). 
It requires two main attributes:
*   `src` (Source): The URL or path to the image file.
*   `alt` (Alternative Text): A description of the image.

```html
<img src="cute-cat.jpg" alt="A fluffy orange cat sleeping on a keyboard">
```

### 2. Why `alt` Text Matters
Never skip the `alt` attribute! It is essential for:
1.  **Accessibility:** Screen readers read this text aloud for visually impaired users.
2.  **Broken Links:** If the image fails to load, the `alt` text is displayed instead.
3.  **SEO:** Search engines use `alt` text to understand what the image is about.

### 3. Image Formats Quick Guide
*   **JPEG / JPG:** Best for photographs (smaller file size, lossy compression).
*   **PNG:** Best for images needing transparency or sharp edges (logos, icons).
*   **GIF:** Used for simple, short, soundless animations.
*   **SVG:** Scalable Vector Graphics. Best for logos and icons; infinitely scalable without losing quality.
*   **WebP:** Modern format that provides excellent compression for both photos and graphics.

### 4. Figures and Captions
If an image needs a caption, wrap it in a `<figure>` tag and use `<figcaption>`.
```html
<figure>
    <img src="diagram.png" alt="Graph showing sales growth">
    <figcaption>Fig 1. Q3 Sales Growth</figcaption>
</figure>
```

### 5. Embedding Audio
Use the `<audio>` tag to embed sound. Always include the `controls` attribute so the user can play/pause.
```html
<audio src="podcast.mp3" controls></audio>
```
You can also use `autoplay` (often blocked by browsers) or `loop`.

### 6. Embedding Video
Use the `<video>` tag for local video files.
```html
<video src="vacation.mp4" controls width="500" poster="thumbnail.jpg"></video>
```
*   `poster`: Shows an image before the video starts playing.

### 7. IFrames (Embedding External Content)
To embed a YouTube video or Google Map, you use an `<iframe>`. This essentially creates a "window" to another website on your page.
(Usually, sites like YouTube provide the exact `<iframe>` code to copy and paste).

---
## 🧠 Key Terminology

| Term | Definition |
| :--- | :--- |
| **Self-closing Tag** | An HTML element that doesn't wrap content and doesn't need a closing tag (e.g., `<img>`). |
| **Source (`src`)** | The attribute that tells the browser where to find the media file. |
| **Alt Text (`alt`)** | A textual description of an image for accessibility and fallbacks. |
| **Iframe** | An HTML element used to embed another HTML document within the current one. |

---
## 💡 Practice Tips
1.  **Optimize Images:** Huge image files will make your website load slowly. Always resize images before using them.
2.  **Meaningful Alt Text:** Don't write `alt="image"`. Write what is *in* the image: `alt="Two golden retrievers playing in the snow"`.
3.  **Respect Users:** Avoid using the `autoplay` attribute for audio and video. Sudden loud noises can be annoying or startling to users.

---
## 📝 What's Next?
*   ✅ Displaying images with proper alt text
*   ✅ Using semantic figure captions
*   ✅ Embedding audio and video players
*   Next up: **Phase 5: Lists & Tables** — organizing data effectively!
""",
    "04_images_audio_video/examples/01_images.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Images Example</title>
</head>
<body>
    <!-- 
    ======================================================================
    EXAMPLE: Images and Figures
    This file demonstrates how to use the img tag, alt text, and figures.
    ======================================================================
    -->

    <h1>Working with Images</h1>

    <h2>1. A Standard Image</h2>
    <p>Using the src and alt attributes, and setting a width.</p>
    <!-- We use placeholder images from picsum.photos for these examples -->
    <img src="https://picsum.photos/400/300" alt="A random landscape placeholder image" width="400">

    <hr>

    <h2>2. Broken Image (Testing Alt Text)</h2>
    <p>If the image link is broken, the alt text shows up. This is why alt text is so important!</p>
    <img src="this-image-does-not-exist.jpg" alt="Description of the missing image">

    <hr>

    <h2>3. Figure and Figcaption</h2>
    <p>Using semantic tags to group an image with its caption.</p>
    
    <figure>
        <img src="https://picsum.photos/300/200" alt="Abstract placeholder image">
        <!-- figcaption provides a visible description of the image -->
        <figcaption>Figure 1: An abstract placeholder from Picsum.</figcaption>
    </figure>

    <!-- 🎉 Congratulations! You can now add images to your pages! -->
</body>
</html>""",
    "04_images_audio_video/examples/02_audio_video.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Audio and Video Example</title>
</head>
<body>
    <!-- 
    ======================================================================
    EXAMPLE: Audio and Video
    This file demonstrates how to embed native audio and video players.
    ======================================================================
    -->

    <h1>Native HTML5 Media Players</h1>

    <h2>Audio Player</h2>
    <p>The <code>controls</code> attribute is required to show the play/pause buttons.</p>
    
    <!-- 
      Using a public domain audio file for demonstration.
      In a real project, this might be: src="audio/my-song.mp3" 
    -->
    <audio src="https://upload.wikimedia.org/wikipedia/commons/c/c8/Example.ogg" controls>
        <!-- Fallback text for very old browsers -->
        Your browser does not support the audio element.
    </audio>

    <hr>

    <h2>Video Player</h2>
    <p>We can set the width and use a <code>poster</code> image that shows before playing.</p>
    
    <!-- 
      Using a public domain video file for demonstration. 
    -->
    <video 
        src="https://upload.wikimedia.org/wikipedia/commons/transcoded/c/c0/Big_Buck_Bunny_4K.webm/Big_Buck_Bunny_4K.webm.480p.vp9.webm" 
        controls 
        width="500" 
        poster="https://picsum.photos/500/280">
        
        Your browser does not support the video tag.
    </video>

    <!-- 🎉 Congratulations! You are now a multimedia master! -->
</body>
</html>""",
    "04_images_audio_video/examples/03_iframe_embed.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Iframe Embed Example</title>
</head>
<body>
    <!-- 
    ======================================================================
    EXAMPLE: Iframes
    This file demonstrates how to embed a YouTube video using an iframe.
    ======================================================================
    -->

    <h1>Embedding Third-Party Content</h1>
    <p>Using the <code>&lt;iframe&gt;</code> tag, we can embed content from other websites, like YouTube.</p>

    <!-- 
      To get this code on YouTube:
      1. Click "Share" under a video.
      2. Click "Embed".
      3. Copy and paste the provided code.
    -->
    <iframe 
        width="560" 
        height="315" 
        src="https://www.youtube.com/embed/dQw4w9WgXcQ" 
        title="YouTube video player" 
        frameborder="0" 
        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
        allowfullscreen>
    </iframe>

    <!-- 🎉 Congratulations! You can now embed external widgets! -->
</body>
</html>""",
    "04_images_audio_video/exercises/01_photo_gallery.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Exercise: Photo Gallery</title>
</head>
<body>
    <!-- 
    ======================================================================
    Exercise 1: Photo Gallery (Easy)
    
    Instructions:
    1. Create an h1 title for your gallery.
    2. Add at least 4 images using https://picsum.photos/ URLs.
       (Tip: Change the numbers to get different sizes/images, e.g., 
       https://picsum.photos/300/300, https://picsum.photos/301/300)
    3. Ensure EVERY image has descriptive `alt` text.
    4. Wrap at least two of the images in a <figure> and give them a <figcaption>.
    ======================================================================
    -->

    <!-- YOUR CODE HERE -->

    <!-- 🎉 Congratulations on building your first visual layout! -->
</body>
</html>""",
    "04_images_audio_video/exercises/02_media_page.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Exercise: Media Page</title>
</head>
<body>
    <!-- 
    ======================================================================
    Exercise 2: Multimedia Page (Medium)
    
    Instructions:
    1. Create a page about your favorite band, movie, or game.
    2. Add a relevant image (use a placeholder if you don't have a real one).
    3. Embed an audio player (you can use the example URL: 
       https://upload.wikimedia.org/wikipedia/commons/c/c8/Example.ogg).
    4. Embed a video player (you can use a YouTube iframe embed of your choice).
    5. Add descriptive text (paragraphs/headings) explaining what each media item is.
    ======================================================================
    -->

    <!-- YOUR CODE HERE -->

    <!-- 🎉 Congratulations on completing Phase 4 exercises! -->
</body>
</html>""",
    "04_images_audio_video/solutions/01_photo_gallery.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Solution: Photo Gallery</title>
</head>
<body>
    <!-- 
    ======================================================================
    SOLUTION: Photo Gallery
    This is a sample solution for Exercise 1.
    ======================================================================
    -->

    <h1>My Random Photo Gallery</h1>

    <figure>
        <img src="https://picsum.photos/id/237/300/200" alt="A cute black puppy">
        <figcaption>Puppy at the park</figcaption>
    </figure>

    <figure>
        <img src="https://picsum.photos/id/10/300/200" alt="A forest path">
        <figcaption>Hiking trail</figcaption>
    </figure>

    <h3>More Photos</h3>
    <img src="https://picsum.photos/id/28/300/200" alt="A beautiful mountain landscape">
    <img src="https://picsum.photos/id/42/300/200" alt="A cup of coffee on a table">

</body>
</html>""",
    "04_images_audio_video/solutions/02_media_page.html": """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Solution: Media Page</title>
</head>
<body>
    <!-- 
    ======================================================================
    SOLUTION: Media Page
    This is a sample solution for Exercise 2.
    ======================================================================
    -->

    <h1>My Favorite Media</h1>
    
    <h2>Featured Image</h2>
    <p>Here is a cool picture representing my favorite genre:</p>
    <img src="https://picsum.photos/500/200" alt="A wide abstract landscape banner">

    <h2>Podcast Clip</h2>
    <p>Listen to this short audio clip:</p>
    <audio src="https://upload.wikimedia.org/wikipedia/commons/c/c8/Example.ogg" controls></audio>

    <h2>Awesome Video</h2>
    <p>Check out this amazing video I found on YouTube:</p>
    <iframe 
        width="560" 
        height="315" 
        src="https://www.youtube.com/embed/dQw4w9WgXcQ" 
        title="YouTube video player" 
        frameborder="0" 
        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
        allowfullscreen>
    </iframe>

</body>
</html>"""
}

for path, content in files.items():
    full_path = os.path.join(base_path, path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, 'w') as f:
        f.write(content)

print("Files generated successfully.")
