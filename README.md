# martiandino.github.io

Arnab Pal's portfolio. Live at https://martiandino.github.io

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
JPGs under about 500 KB keep the page fast.

To hide anything again, set `enabled` back to `false`.
