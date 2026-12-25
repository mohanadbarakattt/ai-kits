# Fixing what site.py finds

## Fix first

| Finding | Usual cause | Fix |
|---|---|---|
| Addresses send the same page, or pages are empty without JavaScript | A single-page app that draws everything in the browser | Render on the server, or write each page as HTML when you build. Next, Nuxt, Astro, SvelteKit and Remix can. For plain Vite and React, draw each route with `react-dom/server` after the build. |
| Pages say another address is the real one | One canonical link in a shared template | Each page names itself, with its full address |
| Missing pages answer 200 | A rule that sends every address to the home page | Send only real app routes there. Everything else gets a 404 page with a 404 status. |
| robots.txt shuts out a search bot | A blanket block, or one meant for training bots | Allow the search bots by name. Blocking training bots is a separate, fair choice. |
| Home page is noindex | Left over from testing | Remove it, also from the `X-Robots-Tag` header |

After a fix, look at the real response: `curl -s https://example.com/page | grep -i "<title\|canonical\|<h1"`.

## Titles and descriptions

- **Title:** the main phrase in natural words, then the name. About 60 characters. Different on every page.
- **Description:** what they get and why here, in one or two sentences. It does not raise a ranking. It earns the click.
- **h1:** one, and it may be more human than the title.

## Structured data

Use the types that are true: Organization, Person, Product with a real price, Article, LocalBusiness, SoftwareApplication, BreadcrumbList. Mark up only what people can see on the page. Test it with [Google's Rich Results Test](https://search.google.com/test/rich-results).

Google stopped showing FAQ results in [May 2026](https://developers.google.com/search/updates). Questions and answers on a page still help readers. The markup earns no special result.

## Languages

Each language needs its own address, such as `/ar/`. A switch that only changes text in the browser is invisible to search. Every version lists all versions, itself included, with `hreflang`, and each one's canonical link is its own address.

## Speed

Open the page in [PageSpeed Insights](https://pagespeed.web.dev). Trust the "real users" part over the test score. Usual causes: huge images, video above the fold, and scripts that load before the text.

## What the script cannot see

A firewall or CDN can block bots that `robots.txt` lets in. Check its bot settings and the server log. `site.py` also cannot see rankings, links from other sites, or whether the text is any good. That last one is your job.
