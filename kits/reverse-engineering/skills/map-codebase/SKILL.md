---
name: map-codebase
description: Use to understand an unfamiliar, old or undocumented codebase before changing, moving or rewriting it.
---

# Map the codebase

1. **Outside first:** README, manifest, scripts, CI, config, database migrations. Work out how it starts, what it needs and what it talks to.
2. **Find the doors:** routes, commands, jobs, event handlers, screens. List them.
3. **Follow one real action all the way**, such as "customer places an order": door, checks, logic, storage, side effects, reply. Note file and line at every step.
4. **Follow the data:** main tables or types, who writes them, what must always be true.
5. **Read the history:** files that change most, and the commit that explains a strange line.
6. **Confirm by running.** Use a test, a log line or a debugger on a copy. Reading alone is a guess.

Return one page: what it does, a small diagram, the main flow with file links, the rules the code depends on, risky places, dead code you suspect, and open questions. Mark each statement **ran it**, **read it** or **guess**.
