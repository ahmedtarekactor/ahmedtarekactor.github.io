# ahmedtarekactor.github.io

Source for Ahmed Tarek's bilingual one-page site (Arabic + English), served with GitHub Pages.

- Live mirror: https://ahmedtarekactor.github.io/
- Primary site: https://ahmedtarekofficial.netlify.app/ (indexed in Google, linked from Instagram)

## What is in here

| Path | What it is |
| --- | --- |
| `index.html` | Arabic page (RTL), the default entry point |
| `en.html` | English page |
| `assets/img/` | Photographs used on both pages |
| `404.html` | Not-found page, styled to match |
| `scripts/check_site.py` | Checks the pages parse and every local link resolves |
| `.github/workflows/site-check.yml` | Runs that check on every push and pull request |
| `.nojekyll` | Tells Pages to serve the files as they are, no Jekyll build |
| `robots.txt` | Keeps this mirror out of search results while the Netlify site is the primary one |

## Editing

Both pages are one self-contained HTML file each: the CSS sits in a `<style>` block at the top and the
text is plain HTML below it. Change the text in place, keep the Arabic page `dir="rtl"`, and run:

```bash
python3 scripts/check_site.py
```

## Deployment

Pages serves this repository from the `main` branch, root folder. A push to `main` is live within a
minute or two. No build step, no dependencies.

## Making this the primary site

This copy is a mirror: its `<link rel="canonical">` still points at the Netlify site and `robots.txt`
disallows crawling, so the two copies never compete in search. To switch:

1. In `index.html` and `en.html`, set `rel="canonical"`, `og:url`, the `hreflang` links and the JSON-LD
   `url` to `https://ahmedtarekactor.github.io/`.
2. Change `robots.txt` to `User-agent: *` / `Allow: /` and set `<meta name="robots" content="index,follow">`.
3. Point the Instagram bio link and elCinema "official website" field at the new address.

## Rights

Code: MIT (see `LICENSE`). Photographs and biography text: (c) Ahmed Tarek, all rights reserved.
