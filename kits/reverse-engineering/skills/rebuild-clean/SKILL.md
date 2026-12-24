---
name: rebuild-clean
description: Use to build your own version of something you studied, or to replace an old system without losing behaviour.
---

# Rebuild it cleanly

1. Write a **behaviour spec** from your notes: inputs, outputs, rules, errors, limits. Describe what it does, never how its code is written. No copied code, text or artwork goes in.
2. If you have read the original source and the result will be sold, let someone who has not read it (or a fresh AI session given only the spec) write the new code. Ask a lawyer about patents, contracts and trade secrets.
3. Decide what to leave out. Most old systems carry features nobody uses, so check the logs.
4. Turn the spec into tests with real examples, including the strange ones. When you replace your own system, run the old and the new side by side and compare.
5. Build the smallest path that works from start to finish, then add rules one by one.
6. Give it your own name, look and ideas. Note where each borrowed idea came from and the licence of anything you reuse.

Done means: every spec line has a test, differences from the original are listed and chosen on purpose, and you have a way back if the switch fails.
