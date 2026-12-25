# Being named in AI answers

People call this GEO, AEO or AI SEO. Google says its AI answers use normal search and [need no special file or markup](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide). So most of the work is steps 1 to 4. Three things are different.

## 1. Open the right doors

| Bot | Used for |
|---|---|
| `OAI-SearchBot`, `ChatGPT-User` | [ChatGPT search, and pages a person asks for](https://platform.openai.com/docs/bots) |
| `Claude-SearchBot`, `Claude-User` | [Claude search, and pages a person asks for](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) |
| `PerplexityBot`, `Perplexity-User` | [Perplexity](https://docs.perplexity.ai/guides/bots) |
| `Googlebot` | Google Search and its AI answers |
| `GPTBot`, `ClaudeBot`, `Google-Extended` | Training. The owner decides. Blocking these does not take a site out of search. |

These names change. Check the linked pages before you edit `robots.txt`.

## 2. Measure, because answers change every time

1. Write 10 questions a buyer would ask. No brand name in 8 of them.
2. Ask each one 3 to 5 times in every assistant that matters, in a new chat, with search on. You can ask only the assistants you can reach. Give the person the rest to paste.
3. Log each run: date, assistant, question, who was named, in which order, which pages were cited, and what it got wrong about us.
4. Report counts: "named in 4 of 50 answers". One screenshot proves nothing.
5. Repeat monthly with the same questions.

## 3. Get into what they cite

Sort the cited pages from your log. That list is the plan:

- **Your own pages:** put the plain answer, price and date where a reader without JavaScript sees them.
- **Lists and directories:** ask to be added where you truly fit.
- **Forums, reviews and video:** real customers and your own named account. Never fake either.
- **Wrong facts about you:** correct them at the source the answer cites.

Use one name, one description and the same facts everywhere: site, profiles, directories, code pages. Two spellings of a name look like two companies.

## llms.txt

A short summary file for AI tools. Cheap to make, and some coding tools read it. There is no good proof that it changes who gets named. Do it last.
