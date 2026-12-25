---
name: test-like-a-stranger
description: Use to test a desktop or web app the way a new user meets it, including on a clean computer, without internet, after a crash and with stand-ins for paid services.
---

# Test like a stranger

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
