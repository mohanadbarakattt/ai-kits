---
name: seo-geo
description: Use to get a site or product found on Google and in answers from ChatGPT, Claude, Gemini and Perplexity. Collects the searches people really make, checks demand, reads the site as a crawler does, and turns both into an ordered plan. Also for "SEO audit", "keyword research", "why am I not on Google" and "AI visibility".
---

# SEO and GEO

Find what people search, find what blocks the site, then fix the few things that matter. Every line you report needs proof. If you have none, write "unknown". The `scripts` and `references` folders are next to this file.

## Pick the job

| They ask | Do |
|---|---|
| "What should I write or sell?" | Step 1, 2, 4 |
| "Why am I not found?" | Step 3 first, then 1 |
| "Does ChatGPT mention us?" | Step 3, then 5 |
| "Do my SEO" | All, in order |

Ask only what you cannot find: what they sell, to whom, in which country and languages, and which one action matters. Ask if they have Search Console or Google Ads. Both give real numbers for free.

## 1. Collect real searches

Write 3 to 8 seed phrases in the customer's words, not the company's. One set for each language: people do not search in translation.

```
python scripts/keywords.py "dog trainer" "puppy classes" --country gb -o keywords.csv
```

Add `--deep` for more, `--volumes export.csv` for real numbers, `--topic "Article title"` for rising or falling interest. Cannot run it? Follow the by-hand steps in `references/keywords.md`.

**The signal column is not a volume.** It says how readily suggestion boxes offer a phrase. Never write it as "searches a month".

## 2. Check the demand

For the best 5 to 10 phrases, open the results and note three things:

1. **What wins:** shops, articles, videos, maps, or an AI answer that ends the search?
2. **Who wins:** can this site honestly be the better answer?
3. **What it means:** drop phrases about jobs, other places, or something else with the same name.

Score each from 0 to 3 for **fit** (do we do exactly this?), **wish** (are they ready to act?), **proof** (volume, or signal from several engines) and **room** (are the winners weak or old?). Fit of 0 ends it. `references/keywords.md` has examples.

## 3. Read the site as a crawler

```
python scripts/site.py https://example.com
```

It reads the HTML without JavaScript and sorts problems into fix first, fix next and nice to have. Then open the main pages yourself. Check that each claim is true, and that a stranger understands the page in 5 seconds. `references/site.md` says how to fix each finding.

## 4. Plan the pages

One wish, one page. Phrases that share a results page share a page on the site. For each page give: address, title, the question it answers, its first two sentences, the proof only this business has, and which pages link to it. `references/pages.md` has the pattern.

Improve a page that exists before you add one. Never make a page for each city or word with only the name changed.

## 5. AI answers

Follow `references/ai-answers.md`: check the doors are open, ask the same questions several times, write down who is named and which sources are cited, then earn a place in those sources.

## Hand over

1. **The answer** in two sentences: what holds the site back, and where the demand is.
2. **Fix now:** at most 5 things, each with its proof and its page.
3. **Phrase table:** phrase, proof, who wins now, our page, order.
4. **First month:** one line a week.
5. **Not known:** what you could not check, and what would settle it.

If you can edit the site, make the fixes, run `site.py` again and show before and after. Ask before anything goes live.

## Never

- Promise a position, a date or an amount of traffic.
- Invent volumes, reviews, ratings, authors or sources.
- Buy links, hide text, write text only for robots, or post as someone else.
- Call `llms.txt`, FAQ markup or any file a trick that puts a site in AI answers.
