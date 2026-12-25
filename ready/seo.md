# SEO and GEO kit

Finds what people really search, checks what blocks your site, and plans how to be found on Google and in AI answers.

You have been given this kit to work from. Pick the section that fits the request and follow it. If you cannot start helpers, take each role yourself, one after another.

---

# Skill: seo-geo

*Use to get a site or product found on Google and in answers from ChatGPT, Claude, Gemini and Perplexity. Collects the searches people really make, checks demand, reads the site as a crawler does, and turns both into an ordered plan. Also for "SEO audit", "keyword research", "why am I not on Google" and "AI visibility".*

## SEO and GEO

Find what people search, find what blocks the site, then fix the few things that matter. Every line you report needs proof. If you have none, write "unknown". The `scripts` and `references` folders are next to this file.

### Pick the job

| They ask | Do |
|---|---|
| "What should I write or sell?" | Step 1, 2, 4 |
| "Why am I not found?" | Step 3 first, then 1 |
| "Does ChatGPT mention us?" | Step 3, then 5 |
| "Do my SEO" | All, in order |

Ask only what you cannot find: what they sell, to whom, in which country and languages, and which one action matters. Ask if they have Search Console or Google Ads. Both give real numbers for free.

### 1. Collect real searches

Write 3 to 8 seed phrases in the customer's words, not the company's. One set for each language: people do not search in translation.

```
python scripts/keywords.py "dog trainer" "puppy classes" --country gb -o keywords.csv
```

Add `--deep` for more, `--volumes export.csv` for real numbers, `--topic "Article title"` for rising or falling interest. Cannot run it? Follow the by-hand steps in `references/keywords.md`.

**The signal column is not a volume.** It says how readily suggestion boxes offer a phrase. Never write it as "searches a month".

### 2. Check the demand

For the best 5 to 10 phrases, open the results and note three things:

1. **What wins:** shops, articles, videos, maps, or an AI answer that ends the search?
2. **Who wins:** can this site honestly be the better answer?
3. **What it means:** drop phrases about jobs, other places, or something else with the same name.

Score each from 0 to 3 for **fit** (do we do exactly this?), **wish** (are they ready to act?), **proof** (volume, or signal from several engines) and **room** (are the winners weak or old?). Fit of 0 ends it. `references/keywords.md` has examples.

### 3. Read the site as a crawler

```
python scripts/site.py https://example.com
```

It reads the HTML without JavaScript and sorts problems into fix first, fix next and nice to have. Then open the main pages yourself. Check that each claim is true, and that a stranger understands the page in 5 seconds. `references/site.md` says how to fix each finding.

### 4. Plan the pages

One wish, one page. Phrases that share a results page share a page on the site. For each page give: address, title, the question it answers, its first two sentences, the proof only this business has, and which pages link to it. `references/pages.md` has the pattern.

Improve a page that exists before you add one. Never make a page for each city or word with only the name changed.

### 5. AI answers

Follow `references/ai-answers.md`: check the doors are open, ask the same questions several times, write down who is named and which sources are cited, then earn a place in those sources.

### Hand over

1. **The answer** in two sentences: what holds the site back, and where the demand is.
2. **Fix now:** at most 5 things, each with its proof and its page.
3. **Phrase table:** phrase, proof, who wins now, our page, order.
4. **First month:** one line a week.
5. **Not known:** what you could not check, and what would settle it.

If you can edit the site, make the fixes, run `site.py` again and show before and after. Ask before anything goes live.

### Never

- Promise a position, a date or an amount of traffic.
- Invent volumes, reviews, ratings, authors or sources.
- Buy links, hide text, write text only for robots, or post as someone else.
- Call `llms.txt`, FAQ markup or any file a trick that puts a site in AI answers.

## From `references/ai-answers.md`

### Being named in AI answers

People call this GEO, AEO or AI SEO. Google says its AI answers use normal search and [need no special file or markup](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide). So most of the work is steps 1 to 4. Three things are different.

#### 1. Open the right doors

| Bot | Used for |
|---|---|
| `OAI-SearchBot`, `ChatGPT-User` | [ChatGPT search, and pages a person asks for](https://platform.openai.com/docs/bots) |
| `Claude-SearchBot`, `Claude-User` | [Claude search, and pages a person asks for](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) |
| `PerplexityBot`, `Perplexity-User` | [Perplexity](https://docs.perplexity.ai/guides/bots) |
| `Googlebot` | Google Search and its AI answers |
| `GPTBot`, `ClaudeBot`, `Google-Extended` | Training. The owner decides. Blocking these does not take a site out of search. |

These names change. Check the linked pages before you edit `robots.txt`.

#### 2. Measure, because answers change every time

1. Write 10 questions a buyer would ask. No brand name in 8 of them.
2. Ask each one 3 to 5 times in every assistant that matters, in a new chat, with search on. You can ask only the assistants you can reach. Give the person the rest to paste.
3. Log each run: date, assistant, question, who was named, in which order, which pages were cited, and what it got wrong about us.
4. Report counts: "named in 4 of 50 answers". One screenshot proves nothing.
5. Repeat monthly with the same questions.

#### 3. Get into what they cite

Sort the cited pages from your log. That list is the plan:

- **Your own pages:** put the plain answer, price and date where a reader without JavaScript sees them.
- **Lists and directories:** ask to be added where you truly fit.
- **Forums, reviews and video:** real customers and your own named account. Never fake either.
- **Wrong facts about you:** correct them at the source the answer cites.

Use one name, one description and the same facts everywhere: site, profiles, directories, code pages. Two spellings of a name look like two companies.

#### llms.txt

A short summary file for AI tools. Cheap to make, and some coding tools read it. There is no good proof that it changes who gets named. Do it last.

## From `references/keywords.md`

### Keywords and demand

#### Where proof comes from, strongest first

1. **Search Console** (free, their own site): searches that already show the site. Phrases with many views, few clicks and a place between 5 and 20 are the quickest win.
2. **Google Keyword Planner** (free with a Google Ads account): monthly searches, as ranges if they do not run ads. Set the country and language first.
3. **Suggestions from several engines:** proof that people type it, not how many.
4. **Questions in forums, reviews and support mail:** the real words, and the worry behind them.
5. **Your own guess:** not proof. Use it only as a seed.

Search Console: Performance, Export, CSV, then use `Queries.csv`. Keyword Planner: Get search volume, Download, CSV. Pass either to `--volumes`.

#### By hand, without the script

Search in a private window set to the customer's country. For each seed:

1. Type it and write down the suggestions. Do the same with `best`, `price`, `how to`, `vs` and `for`.
2. Copy "People also ask" and the related searches at the end.
3. Repeat on YouTube if people would rather watch, and on Amazon or an app store if they would rather buy there.

#### What the person wants

| Wants | Words | Give them |
|---|---|---|
| buy | price, company, near me, quote | A service or product page with price, proof and one action |
| compare | best, vs, alternative | An honest comparison that says where the other one wins |
| learn | how, what, why | A short answer first, then steps from real experience |
| free | free, template, download | Something truly free, or skip it |
| job | salary, careers | Skip it, unless you are hiring |

"Unclear" means look at the results page. Google has already worked out what most people meant.

#### Worked example

A dog trainer in Leeds. Three phrases, scored 0 to 3.

| Phrase | Fit | Wish | Proof | Room | Total | Choice |
|---|---|---|---|---|---|---|
| puppy classes leeds | 3 | 3 | 2 | 2 | 10 | Main page |
| how to stop a puppy biting | 2 | 1 | 3 | 0 | 6 | Later, as a video of their own class |
| dog trainer salary | 0 | 0 | 3 | 1 | - | Drop, wrong person |

A small phrase that fits beats a big one that does not.

#### Other languages

- Collect suggestions again in each language. Do not translate the English list.
- For Arabic try the spoken and the formal word, with and without ال, and both spellings of أ and ا.
- People mix scripts: `بوت واتساب chatgpt`, or Arabic in Latin letters. Keep the spelling they use.

## From `references/pages.md`

### A page that deserves to be found

1. **Title and h1** say what it is, for whom and, if it matters, where.
2. **First two sentences answer the question.** Someone who reads only those is helped. They are also what an AI can quote.
3. **Proof only you have:** your price, your photos, your numbers with a date and how you counted, a customer who agreed to be named, a mistake you made.
4. **The details that decide it:** cost, time, what is not included, who it is not for.
5. **One next step.**
6. **Who wrote it, and when it was last true.** Change the date only when the content changes.

#### Test before you write

- Read the three winners. What do people still not know after them? If the answer is "nothing", pick another phrase.
- Could a rival put their name on this page unchanged? Then it has no proof yet.

#### Links inside the site

Every page worth finding is linked from the menu or a related page, with words that say what is behind the link. A page that is only in the sitemap looks unimportant, because it is.

#### Order of work

Pages that sell, then pages that answer the last doubt before buying (price, comparison, how it works), then guides. Most sites do it the other way round and earn visits that never buy.

## From `references/site.md`

### Fixing what site.py finds

#### Fix first

| Finding | Usual cause | Fix |
|---|---|---|
| Addresses send the same page, or pages are empty without JavaScript | A single-page app that draws everything in the browser | Render on the server, or write each page as HTML when you build. Next, Nuxt, Astro, SvelteKit and Remix can. For plain Vite and React, draw each route with `react-dom/server` after the build. |
| Pages say another address is the real one | One canonical link in a shared template | Each page names itself, with its full address |
| Missing pages answer 200 | A rule that sends every address to the home page | Send only real app routes there. Everything else gets a 404 page with a 404 status. |
| robots.txt shuts out a search bot | A blanket block, or one meant for training bots | Allow the search bots by name. Blocking training bots is a separate, fair choice. |
| Home page is noindex | Left over from testing | Remove it, also from the `X-Robots-Tag` header |

After a fix, look at the real response: `curl -s https://example.com/page | grep -i "<title\|canonical\|<h1"`.

#### Titles and descriptions

- **Title:** the main phrase in natural words, then the name. About 60 characters. Different on every page.
- **Description:** what they get and why here, in one or two sentences. It does not raise a ranking. It earns the click.
- **h1:** one, and it may be more human than the title.

#### Structured data

Use the types that are true: Organization, Person, Product with a real price, Article, LocalBusiness, SoftwareApplication, BreadcrumbList. Mark up only what people can see on the page. Test it with [Google's Rich Results Test](https://search.google.com/test/rich-results).

Google stopped showing FAQ results in [May 2026](https://developers.google.com/search/updates). Questions and answers on a page still help readers. The markup earns no special result.

#### Languages

Each language needs its own address, such as `/ar/`. A switch that only changes text in the browser is invisible to search. Every version lists all versions, itself included, with `hreflang`, and each one's canonical link is its own address.

#### Speed

Open the page in [PageSpeed Insights](https://pagespeed.web.dev). Trust the "real users" part over the test score. Usual causes: huge images, video above the fold, and scripts that load before the text.

#### What the script cannot see

A firewall or CDN can block bots that `robots.txt` lets in. Check its bot settings and the server log. `site.py` also cannot see rankings, links from other sites, or whether the text is any good. That last one is your job.
