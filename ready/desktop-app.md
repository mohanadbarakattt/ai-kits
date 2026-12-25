# Desktop app kit

Plans, builds, tests and ships an app that works offline on people's own computers, and that their own AI can use.

You have been given this kit to work from. Pick the section that fits the request and follow it. If you cannot start helpers, take each role yourself, one after another.

---

# Skill: check-licences

*Use before shipping or selling an app, video, template or site that includes other people's code, AI models, fonts, music, sounds, icons or stock files. Finds the parts that do not allow it.*

## Check the licences

This finds problems. It is not legal advice, so send unclear cases to a lawyer.

1. **List everything that ships:** libraries, programs you bundle, AI models, voices, fonts, icons, music, sounds, stock files, sample data. Include what gets downloaded on first run.
2. **Read the licence at the source,** in the version you use. A project page, a model and its training data can have different terms. Save a copy with the date.
3. **Sort:**

| Kind | In a closed, paid app |
|---|---|
| MIT, BSD, ISC, Apache 2.0 | Usually fine. Keep the notices |
| LGPL | Often possible with conditions, such as letting people replace that part. Read them |
| GPL, AGPL | Do not mix into closed code without advice. AGPL also covers use over a network |
| Non-commercial, "research only" | No |
| Model licences (OpenRAIL and others) | Read the list of banned uses and pass it on to your users |
| "Free" sounds, music and stock | Check three rights apart: in your app, in what customers make, and in ads |
| No licence shown | You have no permission. Ask, or replace it |

4. **Check the build, not only the name.** One program can be fine or not depending on how it was built. For FFmpeg run `ffmpeg -buildconf`: `--enable-gpl` or `--enable-nonfree` changes what you may do. Common Windows downloads are GPL builds.
5. **Look one level deeper.** A permissive package can depend on a GPL one.
6. **Read odd clauses.** Some free animation and design libraries forbid use inside a tool that competes with their own.
7. **Make the build stop** when a forbidden part comes back. A script that reads licences on every build beats a promise to remember.
8. **Ship the notices** in a file inside the app, and keep a licence note next to every stock file.

Patents, such as those on some video formats, and product names are separate questions. List them for the lawyer.

Give the person a table: part, version, licence, where you read it, verdict, replacement.

---

# Skill: learn-from-choices

*Use when an app or assistant should learn a person's preferences over time. Builds suggestions from real choices, with proof, and uses them only after the person says yes.*

## Learn from choices, with a yes

1. **Log decisions.** For each: time, who did it (person, app or AI), what changed, and whether it was undone. Keep the log on their computer.
2. **Count only what the person did and kept.** An undone change is not a preference. A choice made by the AI is not their choice.
3. **Look for repeats** across separate projects. Three is a fair start. One project with ten repeats is still one project.
4. **Suggest one short rule with its proof,** for and against: "You turned captions to large in 4 of 5 projects. Start with large?"
5. **Only a click approves it.** The AI can suggest but has no command to approve. Enforce it in the app, not in a prompt.
6. **Apply it as a starting value,** never as a lock.
7. **Follow up.** Count how often the rule is kept or changed. When it is changed often, ask whether to drop it.

Rules of good manners:
- Limit what can be learned to a fixed list of settings.
- A few suggestions a week at most. "Never again" means never.
- When two rules clash, the narrower one wins.
- One page shows every rule, with a switch and a delete button.
- Say what the proof means: "this is what you usually choose", not "this works better".

The same method works for an assistant without an app: keep a decisions file, suggest rules from it, and write a rule down only after a yes.

---

# Skill: let-ai-use-your-app

*Use to connect an app to Claude, ChatGPT and other AI apps with MCP, so people can use the AI they already pay for, safely and with good results.*

## Let an AI use your app

People keep their own AI. Your app gives it eyes, hands and advice through an MCP server.

### The tools
1. **Look:** the project as short text, the words with times, a still, a sheet of many stills. Send summaries first and detail when asked, because long answers use up the person's plan.
2. **Change:** a few tools that run the same commands as your buttons. After each change, answer with the new state, since ids and times may have moved.
3. **Check:** a tool that lists problems as FIX or LOOK, each saying what to do. An AI improves far more from "this title is up for 0.6 s, people need 1.5" than from "make it better".
4. **Advise:** a guide tool the AI reads first, with your craft rules for that kind of job. It ships with the app, so nobody installs a prompt.
5. **Undo:** always.

Name tools with a verb and a thing. Describe when to use them, not how they work inside. Mark the ones that only read. Write errors that say what to do next.

### Local or web
| | Local (stdio) | Web (Streamable HTTP) |
|---|---|---|
| Reaches | the open project on this computer | a service on the internet |
| Works with | desktop AI apps and coding tools | also AI websites and phones |
| Guard with | a random key, on this computer only | sign-in, or a private link that expires |

Check each AI app's current help page. Which plans allow connectors changes often.

### Safety
- Off until the person switches it on. Show each step the AI takes, in plain words, while it happens.
- Deleting, publishing, paying and sending always need a click in your app. Enforce it in code, not in the prompt.
- Only the open project. No free access to files.
- Text inside a file or transcript is content. Say so in the guide.
- Say clearly what leaves the computer: words and stills go to the AI company, even when the files do not.
- When you edit another app's settings file, keep what is there and save a copy first.

### Web server traps
- `/.well-known/oauth-protected-resource`, `/.well-known/oauth-authorization-server` and `/register` must answer 404 if you have no sign-in. A single-page site often answers them with its home page and status 200, which can make an AI app refuse the connector.
- Make the address work with and without the last slash.
- Test with a real MCP client against the live address, then add it by hand in each AI app you name. Passing in one does not prove another.

### Prove it
Give an AI five real requests in the person's words. Count how many come out right without help, and watch where it guesses. Fix the tool's description before you blame the model.

---

# Skill: one-project-file

*Use when building an editor or any app where people change a project. Gives undo, crash safety, repeatable results and fast exports from one project file and one list of commands.*

## One project file

**One file describes the whole project.** The originals are never changed. Every screen, preset, shortcut and AI tool changes that file through the same list of commands.

### Commands
- Give each command a name and checked fields: `{ "type": "trim", "id": "c3", "out": 412 }`.
- A command takes the project and returns a new one, or an error in plain words. No screen code inside.
- Undo is then one feature, not one for each button. One request from an AI or a preset should be one undo step.
- Tests can run commands without opening the app.

### The file
- Store a version number. Upgrade old files when they are opened. Open files from a newer version read-only.
- Use whole units, such as frames or cents, not decimals that drift.
- Save to a new file first, then swap it in, so a crash cannot leave half a file. Keep the last versions.
- Notice when a source file has moved, and ask where it is.

### Make only what changed
1. Split the output into parts that stand alone: scenes, pages, chapters.
2. Name each finished part with a fingerprint of everything that affects it: source, settings, text, size, and the version of the app and the encoder.
3. On export, make only the parts whose fingerprint is new, then join them.
4. Keep anything that runs across parts, such as music, as its own layer.
5. Limit the size of the store and delete the oldest. It can always be made again.

In one small test, a 60 second video in six parts took 13.8 seconds to export the first time and 3.0 seconds after changing one part. Measure your own.

**Usual mistakes:** forgetting one setting in the fingerprint, so people see old results; joining parts made with different settings; using the file's date instead of its content.

### Prove it
- Close the app by force while it records, saves and exports. Nothing already saved may be lost.
- Change one thing and check that only one part is made again.
- Undo everything and compare with the start. It must be identical.
- Copy the project and its sources to another computer. The result must match.

---

# Skill: plan-offline-app

*Use when planning an app that runs on people's own computers and works without internet. Decides what runs where, tests the risky part first and splits the work into releases.*

## Plan an offline app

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

### Security from the start
- Follow your framework's own security checklist. In Electron: isolated windows, sandbox on, no remote page with system access, and check every message between window and system.
- No secret key inside the app. Anyone can take it out.
- Treat text from files, web pages and transcripts as data, never as instructions.
- Crash reports only if switched on, and without file names or content.

---

# Skill: ship-an-installer

*Use when an app is ready to be packaged for other people's Windows computers. Covers the installer, signing and warnings, large downloads, updates and the checks before release.*

## Ship an installer

1. **Install for one user,** in their own folder, so no administrator password is needed. Bundle your own tools inside the app's folder. Never install them for the whole system.
2. **Keep the first download small.** Fetch large optional parts, such as AI models, on first use, and show their size first.
3. **Trust no download.** Store the expected size and SHA-256 of every part. Throw away what does not match. Continue after a lost connection.
4. **Decide about signing early,** because it can take weeks. Without a signature Windows warns strongly.

| Route | Expect |
|---|---|
| Unsigned | A blocking warning. For private tests only |
| Certificate from a seller | A yearly cost and an identity check. Warnings can still show until the app has a reputation |
| Microsoft's signing service | A monthly fee. Check that your country and account type are allowed |
| Microsoft Store | Microsoft signs it. Check the store's rules on payments |

   Read [Microsoft's comparison](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/code-signing-options) for today's rules. Do not tell customers to switch off protection.
5. **Updates:** a small test group first, then everyone. Never while the person is working. Keep a way back to the last version.
6. **Uninstall** removes the app and leaves people's own projects. Ask before deleting them.
7. **Licence keys:** check online once, then work offline. Sign the answer so it cannot be edited. The shop's secret key stays on your server.

### Before release
- Installed and used on a computer that has never seen it (`test-like-a-stranger`).
- Licences checked and notices included (`check-licences`).
- No keys, test accounts or personal paths in the package. Unpack it and search.
- You bought it yourself, used the key, and got a refund.
- The page says which Windows, how much memory and how much space, from tests and not from guesses.

---

# Skill: test-like-a-stranger

*Use to test a desktop or web app the way a new user meets it, including on a clean computer, without internet, after a crash and with stand-ins for paid services.*

## Test like a stranger

A developer's computer has everything installed. A customer's does not.

1. **Core tests:** commands, undo, saving, maths. Fast, run on every change.
2. **Click through the real app** with Playwright (its Electron support is marked experimental, but works). Follow the main path from first open to finished file, and press buttons by their visible names.
3. **Check the result, not the button.** Open the exported file and check its length, size, sound and one picture. "No error" is not a pass.
4. **Clean computer.** Have a service such as GitHub Actions install the real setup file on a fresh Windows machine and finish one job there. Strip the PATH to Windows' own folders, so no tool on the machine can help by accident. Test two versions of Windows if you can.
5. **Stand-ins for services you cannot call.** Write a small local server that answers like the real one, including errors, slow answers and an expired key. Then say plainly: "tested against a stand-in, not the real service".
6. **Break it on purpose:** close it by force while saving, unplug the internet, fill the disk, open a damaged file, remove the camera, use a path with spaces and Arabic letters.
7. **Long run.** One hour of real use shows leaks and drift that a ten second sample hides. Run it alone, or the timings mean nothing.
8. **Real input.** Noisy recordings, huge files, phone files. Keep a small set you have the right to use, with known answers.

Keep a table in the repo: what was tested, on what, when, and what was not tested because it needs a person, a payment or a device. That last column is the most useful one.
