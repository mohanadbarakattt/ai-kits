---
name: set-up-studio
description: Use to choose free tools for recording, captions, voices, animation, export and posting on your own computer, or to organise the files of video projects.
---

# Set up a studio on your own computer

1. **Ask what they make and on which computer.** Install only what the next video needs.
2. **Choose from this list.** Check the licence again on the project's page before you sell anything made with it.

| Job | Tool | Watch out for |
|---|---|---|
| Cut, mix, export | [FFmpeg](https://ffmpeg.org) | Fine to use. If you ship it inside an app, use an LGPL build, since common downloads are GPL |
| Captions from speech | [whisper.cpp](https://github.com/ggml-org/whisper.cpp) (MIT) | Models ending in `.en` know only English. Word times drift, so check them |
| Offline voices | [Supertonic 3](https://huggingface.co/Supertone/supertonic-3) | The model's terms ban impersonation and ask you to say the voice is made by a machine |
| Run voice and caption models | [ONNX Runtime](https://github.com/microsoft/onnxruntime) (MIT) | Each model has its own licence |
| 3D pictures | [three.js](https://github.com/mrdoob/three.js) (MIT) | |
| Titles from web pages | [HyperFrames](https://github.com/heygen-com/hyperframes) (Apache 2.0) | Slow for long videos. Render only the seconds with titles |
| Make an MP4 in the browser | [mediabunny](https://github.com/Vanilagy/mediabunny) (MPL 2.0) | Keep its files unchanged, or share your changes |
| Copy the timing of a motion | [reanimate](https://github.com/NiazMorshed2007/reanimate) (MIT) | Copy the movement, never the artwork |
| Test an app or read a page | [Playwright](https://github.com/microsoft/playwright) (Apache 2.0) | |
| Schedule posts | [Postiz](https://github.com/gitroomhq/postiz-app) (AGPL 3.0) | AGPL has duties if you change it and offer it to others |
| Sounds | [Kenney](https://kenney.nl/assets), [Freesound](https://freesound.org) | On Freesound, filter by CC0 |
| Fonts | [Google Fonts](https://fonts.google.com) | Nearly all are open. Keep the licence file |

Good reading for an AI that edits: [video-use](https://github.com/browser-use/video-use), [cinetic](https://github.com/Leonxlnx/cinetic), [cpp-motion-guide](https://github.com/cth9191/cpp-motion-guide), [claude-animated-shorts](https://github.com/mromidev/claude-animated-shorts) (all MIT). For Arabic: [awesome-claude-arabic](https://github.com/AmjadShakhshir/awesome-claude-arabic).

3. **Make one folder for each video:** `2026-01-15 Name`, with `01 Raw`, `02 References`, `03 B-roll`, `04 Audio`, `05 Graphics`, `06 Script`, `07 Exports`.
   - Never edit or move what is in `01 Raw`.
   - References are for looking at. Ask before one goes into an export.
   - Keep a licence note beside every stock file.
   - Keep the brand's logo, colours, fonts and characters in one shared folder.
4. **Prove it with ten seconds.** Take a short clip through every step, from recording to export, before the real one.

Give the person a list of what you installed, how big it is and how to remove it.
