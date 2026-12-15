# martiandino.github.io

Arnab Pal's portfolio. Live at https://martiandino.github.io

How the code works, file by file: [docs/CODE-GUIDE.md](docs/CODE-GUIDE.md).

Everything optional is switched on in **`config.json`**. To edit it on GitHub, open the file, click the pencil icon, change it, then click **Commit changes**. The site updates within a minute or two.

## Preview before going live

Open **https://martiandino.github.io/?preview** to see every hidden section with sample content. Normal visitors don't see them.

## Features and how to switch them on

| Feature | What to do in `config.json` |
|---|---|
| **"Open to" badge** (next to the tag at the top) | `openTo`: write your line in `text`, set `enabled: true` |
| **CV download** (hero + contact) | Upload your CV as `cv.pdf` (**Add file → Upload files**), then `cv`: `enabled: true` |
| **Case studies** | Add entries to `caseStudies.items` (format below), then `enabled: true` |
| **Writing** (Substack) | `writing`: paste your Substack address in `substackUrl`, `enabled: true`. Posts refresh daily at 7:00 IST, or straight away via **Actions → Update writing from Substack → Run workflow** |
| **Longform essays** | Add entries to `longform.items` (format below), then `enabled: true`. Visitors can filter by Science, Politics, Marketing or Psychology; a new topic name you use gets its own filter automatically |
| **Art gallery** | Upload images into an `art/` folder, add entries to `art.pieces` (format below), `enabled: true` |
| **Contact form** | Sign up free at formspree.io, create a form, copy its ID (the part after `/f/`, e.g. `xyzabcde`) into `contactForm.formspreeId`, `enabled: true` |
| **Visitor analytics** | Sign up free at goatcounter.com. Your code is the first part of your dashboard address (`arnab` in `arnab.goatcounter.com`). Put it in `analytics.goatcounterCode` |

Dark mode (moon button, top right) and the link-preview image (`og.png`) are always on.

### Case study format

```json
{
  "tag": "Product launch",
  "title": "Launching a new diagnostic test to a sceptical audience",
  "hook": "One line that makes someone click.",
  "challenge": "What the problem was and what made it hard.",
  "approach": "What you did.",
  "result": "What changed, in numbers where you can.",
  "metrics": [ { "value": "3×", "label": "media pickups vs target" } ]
}
```
The first case study opens automatically. Leave `metrics` as `[]` if you have no numbers to show.

### Art piece format

```json
{ "file": "art/sunset.jpg", "title": "Sunset over the Hooghly", "year": "2023", "medium": "Watercolour" }
```
JPGs under about 500 KB keep the page fast. The galleries show small WebP copies kept in a `t/` folder inside `art/`, `photos/` and `design/`; the lightbox opens your original. A GitHub Action makes these copies by itself when you push new pictures (or run `python3 scripts/make_thumbs.py`). Until they exist, the original shows instead.

To hide anything again, set `enabled` back to `false`.

### Longform essay format

```json
{ "title": "Why your gut has opinions", "topic": "Science", "date": "2026-11-02", "minutes": 12,
  "excerpt": "One or two lines on what the essay argues.", "link": "https://yourname.substack.com/p/..." }
```
Newest essays show first. The link can point anywhere: Substack, Medium, a PDF in this repo.

### What changes on each visit

The scrolling band picks two word pairs from a pool, the "click to open" hints under each gallery rotate, the contact line and Longform intro have a few versions, and gallery cards land at slightly different angles. Edit the pools in `index.html` (search for `data-pick`, and the `lab` and `desk` word lists).
