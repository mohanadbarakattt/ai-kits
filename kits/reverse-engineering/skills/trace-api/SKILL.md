---
name: trace-api
description: Use to document how an app you own or may test talks to its server, or to write docs for an internal API that has none.
---

# Trace an API

Look for official docs, an SDK or an OpenAPI file first. If one exists, use it.

1. Open your own account in the browser, with the network tab recording. Do one action at a time and name it.
2. For each call note: method, path, what it needs, what it sends back, errors, and paging.
3. Remove cookies, tokens and personal data before you save or share anything.
4. Change one input at a time in your own data to learn what each field does. Go slowly and respect limits. Never try other people's IDs.
5. Work out the order: which reply feeds the next call, what expires, what is safe to repeat.
6. Write it down as an OpenAPI file, and test each example against the real thing.

A private API can change without warning, and its terms may forbid using it. Say so clearly, and prefer an official route for anything you ship. If you find a security hole, stop, keep the proof small and tell the owner privately.
