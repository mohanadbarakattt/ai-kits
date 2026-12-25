---
name: one-project-file
description: Use when building an editor or any app where people change a project. Gives undo, crash safety, repeatable results and fast exports from one project file and one list of commands.
---

# One project file

**One file describes the whole project.** The originals are never changed. Every screen, preset, shortcut and AI tool changes that file through the same list of commands.

## Commands
- Give each command a name and checked fields: `{ "type": "trim", "id": "c3", "out": 412 }`.
- A command takes the project and returns a new one, or an error in plain words. No screen code inside.
- Undo is then one feature, not one for each button. One request from an AI or a preset should be one undo step.
- Tests can run commands without opening the app.

## The file
- Store a version number. Upgrade old files when they are opened. Open files from a newer version read-only.
- Use whole units, such as frames or cents, not decimals that drift.
- Save to a new file first, then swap it in, so a crash cannot leave half a file. Keep the last versions.
- Notice when a source file has moved, and ask where it is.

## Make only what changed
1. Split the output into parts that stand alone: scenes, pages, chapters.
2. Name each finished part with a fingerprint of everything that affects it: source, settings, text, size, and the version of the app and the encoder.
3. On export, make only the parts whose fingerprint is new, then join them.
4. Keep anything that runs across parts, such as music, as its own layer.
5. Limit the size of the store and delete the oldest. It can always be made again.

In one small test, a 60 second video in six parts took 13.8 seconds to export the first time and 3.0 seconds after changing one part. Measure your own.

**Usual mistakes:** forgetting one setting in the fingerprint, so people see old results; joining parts made with different settings; using the file's date instead of its content.

## Prove it
- Close the app by force while it records, saves and exports. Nothing already saved may be lost.
- Change one thing and check that only one part is made again.
- Undo everything and compare with the start. It must be identical.
- Copy the project and its sources to another computer. The result must match.
