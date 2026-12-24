---
name: build-site
description: Use when writing the code for a website or landing page.
---

# Build it

1. Use what the project already uses. For a new small site, plain HTML and CSS or a light framework is enough. Add a library only for something the page needs.
2. Build the phone layout first, at 360 to 390 pixels wide, then let it grow.
3. Use the right element: links go places, buttons do things, headings go in order, and forms have labels.
4. Size every image, load the ones further down lazily and use WebP or AVIF. Load heavy scripts only when their section is near.
5. Host fonts yourself, only the weights you use.
6. Every page needs its own title, description, share image and address. Add structured data only for facts visible on the page.
7. Make each state: loading, empty, error, success, long text and no JavaScript where it matters.
8. Never put a secret key in front-end code. Check form input again on the server.

## Limits to stay inside
Text contrast at least 4.5 to 1. Tap targets at least 44 pixels. Main content visible within 2.5 seconds on a normal phone. No sideways scrolling at any width.
