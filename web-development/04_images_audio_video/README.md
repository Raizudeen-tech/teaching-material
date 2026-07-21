# Phase 4: Images, Audio & Video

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
