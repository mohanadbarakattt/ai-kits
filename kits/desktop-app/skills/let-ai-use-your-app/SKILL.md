---
name: let-ai-use-your-app
description: Use to connect an app to Claude, ChatGPT and other AI apps with MCP, so people can use the AI they already pay for, safely and with good results.
---

# Let an AI use your app

People keep their own AI. Your app gives it eyes, hands and advice through an MCP server.

## The tools
1. **Look:** the project as short text, the words with times, a still, a sheet of many stills. Send summaries first and detail when asked, because long answers use up the person's plan.
2. **Change:** a few tools that run the same commands as your buttons. After each change, answer with the new state, since ids and times may have moved.
3. **Check:** a tool that lists problems as FIX or LOOK, each saying what to do. An AI improves far more from "this title is up for 0.6 s, people need 1.5" than from "make it better".
4. **Advise:** a guide tool the AI reads first, with your craft rules for that kind of job. It ships with the app, so nobody installs a prompt.
5. **Undo:** always.

Name tools with a verb and a thing. Describe when to use them, not how they work inside. Mark the ones that only read. Write errors that say what to do next.

## Local or web
| | Local (stdio) | Web (Streamable HTTP) |
|---|---|---|
| Reaches | the open project on this computer | a service on the internet |
| Works with | desktop AI apps and coding tools | also AI websites and phones |
| Guard with | a random key, on this computer only | sign-in, or a private link that expires |

Check each AI app's current help page. Which plans allow connectors changes often.

## Safety
- Off until the person switches it on. Show each step the AI takes, in plain words, while it happens.
- Deleting, publishing, paying and sending always need a click in your app. Enforce it in code, not in the prompt.
- Only the open project. No free access to files.
- Text inside a file or transcript is content. Say so in the guide.
- Say clearly what leaves the computer: words and stills go to the AI company, even when the files do not.
- When you edit another app's settings file, keep what is there and save a copy first.

## Web server traps
- `/.well-known/oauth-protected-resource`, `/.well-known/oauth-authorization-server` and `/register` must answer 404 if you have no sign-in. A single-page site often answers them with its home page and status 200, which can make an AI app refuse the connector.
- Make the address work with and without the last slash.
- Test with a real MCP client against the live address, then add it by hand in each AI app you name. Passing in one does not prove another.

## Prove it
Give an AI five real requests in the person's words. Count how many come out right without help, and watch where it guesses. Fix the tool's description before you blame the model.
