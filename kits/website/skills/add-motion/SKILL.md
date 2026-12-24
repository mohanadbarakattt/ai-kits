---
name: add-motion
description: Use when a site feels static or when adding animation, scroll effects, 3D or canvas work.
---

# Add motion

Ask what the movement is for: showing how something works, guiding the eye, or giving the site one memorable moment. If there is no answer, leave it still.

- Plan one big moment per page. Everything else is small and quick, around 150 to 300 ms.
- Pick the lightest tool that does the job: CSS first, then a motion library, then GSAP for scroll scenes, then three.js for real 3D.
- Move only `transform` and `opacity` where possible.
- Never hide content until an animation runs. If the script fails, the page must still be readable.
- Follow `prefers-reduced-motion`: show the finished state.
- Pause anything off screen. Load 3D after the page is usable, and skip it on small or slow devices.
- Anything that moves by itself for more than five seconds needs a pause button.

Afterwards, scroll the page on a phone size and watch for stutter, jumps and text that arrives late.
