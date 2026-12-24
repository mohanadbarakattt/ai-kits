# Reverse engineering kit

Works out how code, a product, a file format or an API behaves, then rebuilds the idea cleanly.

You have been given this kit to work from. Pick the section that fits the request and follow it. If you cannot start helpers, take each role yourself, one after another.

---

# Skill: decode-format

*Use to read a file format with no documentation, such as an old export, a save file, a log or a device file you own.*

## Decode a file

1. Check whether it is already known: first bytes, extension, strings inside, public format lists. It is often a zip, SQLite, JSON or a common format with a new name.
2. Collect several samples. The best are pairs where you changed **one** thing in the program and saved again.
3. Compare the pairs byte by byte. What moved is the field.
4. Look for the usual parts: magic number, version, counts, offsets, text length before text, dates, checksum. Try both byte orders.
5. Compressed or scrambled data looks random. Try known compression. If it is encrypted, stop and look for an official export.
6. Write a small reader as you learn. It must refuse sizes and offsets that make no sense, since a broken file should never crash it.
7. Prove it: read every sample, write one back and compare it with the original.

Return the field table (offset, size, type, meaning, how sure), the reader, the test files and the bytes nobody can explain yet.

---

# Skill: map-codebase

*Use to understand an unfamiliar, old or undocumented codebase before changing, moving or rewriting it.*

## Map the codebase

1. **Outside first:** README, manifest, scripts, CI, config, database migrations. Work out how it starts, what it needs and what it talks to.
2. **Find the doors:** routes, commands, jobs, event handlers, screens. List them.
3. **Follow one real action all the way**, such as "customer places an order": door, checks, logic, storage, side effects, reply. Note file and line at every step.
4. **Follow the data:** main tables or types, who writes them, what must always be true.
5. **Read the history:** files that change most, and the commit that explains a strange line.
6. **Confirm by running.** Use a test, a log line or a debugger on a copy. Reading alone is a guess.

Return one page: what it does, a small diagram, the main flow with file links, the rules the code depends on, risky places, dead code you suspect, and open questions. Mark each statement **ran it**, **read it** or **guess**.

---

# Skill: rebuild-clean

*Use to build your own version of something you studied, or to replace an old system without losing behaviour.*

## Rebuild it cleanly

1. Write a **behaviour spec** from your notes: inputs, outputs, rules, errors, limits. Describe what it does, never how its code is written. No copied code, text or artwork goes in.
2. If you have read the original source and the result will be sold, let someone who has not read it (or a fresh AI session given only the spec) write the new code. Ask a lawyer about patents, contracts and trade secrets.
3. Decide what to leave out. Most old systems carry features nobody uses, so check the logs.
4. Turn the spec into tests with real examples, including the strange ones. When you replace your own system, run the old and the new side by side and compare.
5. Build the smallest path that works from start to finish, then add rules one by one.
6. Give it your own name, look and ideas. Note where each borrowed idea came from and the licence of anything you reuse.

Done means: every spec line has a test, differences from the original are listed and chosen on purpose, and you have a way back if the switch fails.

---

# Skill: start-here

*Use first, before studying how any software, product, file or API works from the outside.*

## Start here

1. **Goal:** what do you need to know, and what will you do with it? Fixing your own old system, connecting two tools, reading an old file, learning from a rival and security testing are different jobs.
2. **Permission:** is it yours, open source, public, or do you have written permission? Read the licence and terms. Rules differ by country and contract, so for a commercial copy or anything unclear, tell the person to ask a lawyer.
3. **Out of bounds:** getting past logins, payment, licence checks or copy protection; other people's accounts or data; heavy traffic on someone's server; copying code, artwork or text to pass off as your own.
4. **Work on copies**, in a separate folder. Do not run an unknown program on a normal computer. Use an isolated machine.
5. **Keep a notebook** with three lists: **seen** (with how to repeat it), **think** (and what would prove it wrong), **unknown**.

Then use `map-codebase` for source code, `study-product` for a live product, `decode-format` for files, `trace-api` for network calls, and `rebuild-clean` to make your own version.

---

# Skill: study-product

*Use to study a competitor or any product you like and work out how its flows, pricing and design decisions work.*

## Study a product

Use it as a normal customer with your own account. Do not try to get past limits.

1. Go through sign-up, the first success, the main job done twice, a mistake, an upgrade prompt and cancelling. Save a screenshot at each step.
2. For each step write: what I wanted, what it asked, how many actions, what I felt unsure about.
3. Look at the public parts: pricing, help pages, changelog, reviews, status page, job posts. They tell you what is hard and what is next.
4. Work out the **reason** for each choice. "They ask for the shop name first because the link is made from it."
5. Sort what you found: **expected** by everyone, **their advantage**, **their weakness**, **only works at their size**.

Return the flow as a list with screenshots, five decisions worth learning from, three gaps, and what we should do differently. Learn the reasoning. Do not copy their text, artwork or layout.

---

# Skill: trace-api

*Use to document how an app you own or may test talks to its server, or to write docs for an internal API that has none.*

## Trace an API

Look for official docs, an SDK or an OpenAPI file first. If one exists, use it.

1. Open your own account in the browser, with the network tab recording. Do one action at a time and name it.
2. For each call note: method, path, what it needs, what it sends back, errors, and paging.
3. Remove cookies, tokens and personal data before you save or share anything.
4. Change one input at a time in your own data to learn what each field does. Go slowly and respect limits. Never try other people's IDs.
5. Work out the order: which reply feeds the next call, what expires, what is safe to repeat.
6. Write it down as an OpenAPI file, and test each example against the real thing.

A private API can change without warning, and its terms may forbid using it. Say so clearly, and prefer an official route for anything you ship. If you find a security hole, stop, keep the proof small and tell the owner privately.
