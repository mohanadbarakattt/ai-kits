---
name: check-licences
description: Use before shipping or selling an app, video, template or site that includes other people's code, AI models, fonts, music, sounds, icons or stock files. Finds the parts that do not allow it.
---

# Check the licences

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
