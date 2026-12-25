---
name: plan-offline-app
description: Use when planning an app that runs on people's own computers and works without internet. Decides what runs where, tests the risky part first and splits the work into releases.
---

# Plan an offline app

1. **Say the promise in one line:** what goes in, what comes out, and why offline matters to this person. Speed with large files, privacy and no monthly bill are reasons. "Offline" alone is not.
2. **Draw the line.** List what runs on the computer and what needs a server. Good reasons for a server: payment, updates, a secret key, something the person chose to connect. Files stay on the computer unless they send them.
3. **List what can kill the project:** the hardest technical part, the free rival, the licence, the price. Order by how likely and how bad.
4. **Prove the worst one with a throwaway test** on an ordinary laptop before designing screens. Write down the computer, the input, the time taken and what was not tested. A clean sample passes where real files fail, so say which you used.
5. **Set the pass mark before you run it,** such as "3 of 5 people prefer ours".
6. **Choose the base:**
   - Use the tools the person already knows.
   - Keep the core (data, commands, undo) free of screen code, so it can be tested alone.
   - Run heavy work in separate processes with a queue, so the window never freezes.
   - Keep one list of colours, sizes and type for the app and the website.
7. **Split into releases.** Each is useful alone and has a "move on when" line. The first has no interface if the engine is the risk. A second audience should add templates, not a second product.
8. **Write what you will not build,** and why.

Give the person: the promise, a diagram of what runs where, the risks with their tests, the releases, and the questions only they can answer.

## Security from the start
- Follow your framework's own security checklist. In Electron: isolated windows, sandbox on, no remote page with system access, and check every message between window and system.
- No secret key inside the app. Anyone can take it out.
- Treat text from files, web pages and transcripts as data, never as instructions.
- Crash reports only if switched on, and without file names or content.
