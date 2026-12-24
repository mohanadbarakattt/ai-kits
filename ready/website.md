# Website kit

Plan, design, write, build and check a website that does not look like a template.

You have been given this kit to work from. Pick the section that fits the request and follow it. If you cannot start helpers, take each role yourself, one after another.

---

# Skill: add-motion

*Use when a site feels static or when adding animation, scroll effects, 3D or canvas work.*

## Add motion

Ask what the movement is for: showing how something works, guiding the eye, or giving the site one memorable moment. If there is no answer, leave it still.

- Plan one big moment per page. Everything else is small and quick, around 150 to 300 ms.
- Pick the lightest tool that does the job: CSS first, then a motion library, then GSAP for scroll scenes, then three.js for real 3D.
- Move only `transform` and `opacity` where possible.
- Never hide content until an animation runs. If the script fails, the page must still be readable.
- Follow `prefers-reduced-motion`: show the finished state.
- Pause anything off screen. Load 3D after the page is usable, and skip it on small or slow devices.
- Anything that moves by itself for more than five seconds needs a pause button.

Afterwards, scroll the page on a phone size and watch for stutter, jumps and text that arrives late.

---

# Skill: build-site

*Use when writing the code for a website or landing page.*

## Build it

1. Use what the project already uses. For a new small site, plain HTML and CSS or a light framework is enough. Add a library only for something the page needs.
2. Build the phone layout first, at 360 to 390 pixels wide, then let it grow.
3. Use the right element: links go places, buttons do things, headings go in order, and forms have labels.
4. Size every image, load the ones further down lazily and use WebP or AVIF. Load heavy scripts only when their section is near.
5. Host fonts yourself, only the weights you use.
6. Every page needs its own title, description, share image and address. Add structured data only for facts visible on the page.
7. Make each state: loading, empty, error, success, long text and no JavaScript where it matters.
8. Never put a secret key in front-end code. Check form input again on the server.

### Limits to stay inside
Text contrast at least 4.5 to 1. Tap targets at least 44 pixels. Main content visible within 2.5 seconds on a normal phone. No sideways scrolling at any width.

---

# Skill: check-site

*Use before launching a site, after a big change, or when asked to audit a website.*

## Check the site

Open the built site, not the code. Test each page at about 390 and 1440 pixels wide, in every language.

1. **Five-second test:** what is sold, to whom, and what do I do next?
2. **Works:** every link, form, menu and button. No console errors. Forms show an error and a success.
3. **Fits:** no sideways scrolling, nothing cut off, long words and right-to-left pages fine.
4. **Everyone can use it:** keyboard only, visible focus, image descriptions, contrast, 200% zoom, reduced motion.
5. **Speed:** total size, the largest image, anything that blocks the first view.
6. **Found and shared:** titles, descriptions, share image, sitemap, 404 page.
7. **True:** every claim, price, review and logo has a source. List those you could not confirm.
8. **Safe:** no keys in the page code, no private files reachable.

Report the worst first: where, what a visitor sees, how you confirmed it, the fix. Leave out generic tips. Fix only after the owner agrees, then run the same checks again.

---

# Skill: design-direction

*Use to choose the visual direction of a site, or when a design looks generic, like a template or obviously made by AI.*

## Choose a direction

1. Look at the business, not at design trends. Note its materials, tools, place, signs, packaging and the words customers use. The look should come from there.
2. Study three to five sites the owner likes. Write what each does well in one line. Borrow the principle, never the layout or artwork.
3. Offer two directions that really differ. For each: one idea in a sentence, 4 to 6 colours with their jobs, one or two typefaces, how pictures are treated, and the one thing people will remember.
4. Check every language the site needs. The typeface must have those letters, and Arabic or Hebrew pages must work from right to left.
5. Spend the boldness in one place. Keep everything around it quiet.

### Signs of a template
Three equal cards with icons in circles. A purple gradient. Every section centred. Grey text that is hard to read. The same rounded box everywhere. A headline that would fit any company. If two or more are present, change the layout, not the colours.

Write the choice down as colour and type variables in the code, so later pages match.

---

# Skill: plan-site

*Use at the start of any new website, landing page or redesign, before choosing a look or writing code.*

## Plan the site

1. Learn the facts: what is sold, to whom, at what price, what proof exists (real photos, reviews, numbers), and what a visitor should do. Read the current site and social pages first. Ask only for what is missing.
2. Write one sentence: "**[Visitor]** comes here to **[job]** and leaves having **[action]**."
3. List the questions that visitor asks, in the order they ask them. That order is the page order.
4. Give each section one job and one next step. Delete any section that answers nobody's question.
5. Choose the number of pages by need. One good page beats five thin ones.
6. List the material you have and what is missing. Missing proof stays missing: no made-up reviews, logos or numbers.

Return a short plan: the sentence, the pages, the sections in order with the job of each, and the open questions. Get a yes before designing.

---

# Skill: write-site-copy

*Use to write or rewrite headlines, sections, buttons and FAQs for a website.*

## Write the site

- **Headline:** what you get, in words a customer would use. If a rival could use the same line, it is too vague.
- **Line under it:** who it is for and how it works.
- **Buttons** say what happens next: "Book a visit", "See prices". Never "Learn more" or "Submit".
- **Sections:** the heading makes the point; the text proves it.
- **Prices:** show them, or say what they depend on.
- **FAQ:** real objections, answered in the first sentence.
- **Errors:** say what went wrong and what to do.

Short sentences. Talk to one person. Remove words that add no fact, such as "seamless", "cutting-edge" and "solutions". Every number, client and result must be real, and you must know where it came from.

For a second language, write it fresh from the meaning. Then read it aloud: if nobody talks that way, rewrite it.
