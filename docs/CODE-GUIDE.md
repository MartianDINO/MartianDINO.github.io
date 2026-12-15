# How the site's code works

A map of every file in this repo, what each part of the page does, and how to change things safely. For switching sections on and off, the [README](../README.md) is the quicker read; this guide is for when you want to know what is going on underneath.

## The big picture

The site is a **static page**. There is no server, database or build step of its own:

1. GitHub Pages serves the files in this repo exactly as they are, straight from the `main` branch.
2. The browser loads `index.html`, which holds all the HTML, CSS and JavaScript in one file.
3. The JavaScript reads `config.json` (your on/off switches and content) and `writing.json` (Substack posts) and fills in the sections.
4. Two GitHub Actions do small jobs in the background: making gallery thumbnails and fetching Substack posts. They commit their results back into the repo.

A few outside services plug in through `config.json`: Formspree (contact form), GoatCounter (visitor counts), Substack (writing), a Google Apps Script web app (CV by email), and jsDelivr (the Archivo font). Each is explained below.

## Files at a glance

| Path | What it is | Edit it when |
|---|---|---|
| `index.html` | The whole page: markup, styles and scripts | Changing text that is not in `config.json`, layout, colours, behaviour |
| `config.json` | Switches and content for the optional sections | Adding case studies, gallery pictures, essays; turning sections on/off |
| `writing.json` | Latest Substack posts | Never by hand; the Substack Action rewrites it |
| `og.png` | The 1200×630 picture shown when the link is shared | Changing the link preview |
| `.nojekyll` | Tells GitHub Pages to serve files as they are, without Jekyll | Leave it |
| `art/`, `photos/`, `design/` | Original images for the three galleries | Adding or removing pictures |
| `art/t/`, `photos/t/`, `design/t/` | Small WebP copies (400 and 800 px) of those images | Never by hand; made by the thumbnails script |
| `scripts/make_thumbs.py` | Makes the WebP copies | Changing thumbnail sizes |
| `scripts/fetch_substack.py` | Reads your Substack feed into `writing.json` | Changing what a post shows |
| `.github/workflows/thumbs.yml` | Runs `make_thumbs.py` when pictures are pushed to `main` | Rarely |
| `.github/workflows/substack.yml` | Runs `fetch_substack.py` daily at 7:00 IST, on demand, and when `config.json` changes | Changing the schedule |
| `README.md` | How to switch features on | Adding a new feature switch |
| `docs/CODE-GUIDE.md` | This guide | When the code changes in a way this guide no longer describes |

## Inside `index.html`

The file runs top to bottom in this order. The easiest way to find a part is to search for the comment headings quoted below (they look like `/* ---------- Art ---------- */`).

### 1. `<head>`: title, sharing tags, theme, font

- **Title and description**: what Google and browser tabs show.
- **`og:` and `twitter:` tags**: the title, description and picture used when the link is shared on LinkedIn, WhatsApp, X and so on. They point at `og.png`.
- **Theme script** (search `apply saved or system theme`): a tiny script that runs before anything is drawn. It picks dark or light from your last choice (saved in the browser) or from the visitor's system setting, so the page never flashes the wrong colours.
- **Font**: Archivo, loaded from jsDelivr without holding up the first paint. Until it arrives, text shows in Arial.

### 2. `<style>`: all the CSS

The CSS is grouped by section, each with a comment heading:

| Heading | Controls |
|---|---|
| `light palette` (`:root`) | The colour variables. Change a colour here and it changes everywhere |
| `dark palette` (`[data-theme="dark"]`) | The same variables for dark mode. The bright colours stay bright on purpose |
| `shared neobrutal pieces` | Buttons, cards, pills: the thick black outlines and hard shadows |
| `nav` | The top bar and phone menu |
| `hero: the one bold moment` | Headline, intro and the floating stickers |
| `scroll-linked band` | The black strip of moving words under the hero |
| `case studies`, `projects`, `writing`, `timeline`, `longform`, `off hours`, `contact` | One block per section |
| `horizontal scroller`, `short gallery rows`, `live-tile mosaic` | The three gallery layouts |
| `section patterns` | The textures: dots on Builds, stripes on Design, halftone on Art, ruled lines on Photos, zigzag on Contact. The strength is set by `--pat` |
| `@media (max-width:980px)` and smaller | Tablet and phone layouts |

**The palette variables** have lab-themed names. This is the key:

| Variable | Colour | Hex |
|---|---|---|
| `--paper` | Off-white background | `#FFFDF5` |
| `--ink`, `--line` | Black text, outlines and shadows | `#000` |
| `--agar` | Bold yellow | `#FFD23F` |
| `--stain` | Coral pink | `#FF6B6B` |
| `--litmus` | Sky blue | `#74B9FF` |
| `--chloro` | Soft green | `#88D498` |
| `--orange` | Orange | `#FFA552` |
| `--lilac` | Lavender | `#B8A9FA` |
| `--grid` | The faint notebook grid on the background | `#E6EEF9` |
| `--b`, `--sh`, `--sh-lg`, `--r` | Border, shadow, large shadow, corner radius | |

### 3. `<body>`: the sections, in page order

| Order | Element | Filled from | Notes |
|---|---|---|---|
| 1 | `<nav>` | HTML | Menu links, theme button (☾/☀) |
| 2 | `<header class="hero" id="top">` | HTML + `openTo`, `cv`, `cvRequest` | Headline, intro, buttons and the sticker collage (`.layer` elements with a `data-depth` for parallax) |
| 3 | `.band` | HTML + script | Two lanes of word pairs that slide as you scroll |
| 4 | `#about` | HTML | |
| 5 | `#cases` | `caseStudies` | Stats strip plus expandable case cards |
| 6 | `#build` | HTML | Your app projects. Each is an `<article class="proj">`; copy one to add another |
| 7 | `#design` | `design` | Two swipeable rows: `kind: "deck"` on top, `kind: "print"` below |
| 8 | `#longform` | `longform` | Essay list with topic filters |
| 9 | `#writing` | `writing` + `writing.json` | Substack posts |
| 10 | `#path` | HTML | The education and career timeline |
| 11 | `#photos` | `photos` | Live-tile mosaic |
| 12 | `#art` | `art` | Live-tile mosaic |
| 13 | `#cv-request`, `#allview`, `#lightbox` | script | Pop-ups: the CV form, the "View all" grid, and the full-size picture viewer |
| 14 | `#offhours` | HTML | |
| 15 | `#contact` | HTML + `contactForm` | Links plus the optional Formspree form |
| 16 | `<footer>` | HTML | The year fills itself in |

Anything with a `data-section="..."` attribute starts **hidden** and is shown by the script only when its switch in `config.json` is on, or when you open the page with `?preview`.

**Text that lives in the HTML, not in `config.json`**: the hero headline and intro, About, the Build projects, the Path timeline, Off hours, and the contact links. Edit those directly in `index.html`.

### 4. `<script>`: the behaviour

The script is a set of small blocks, each wrapped in its own function so they don't interfere with each other.

**Helpers at the top**
- `window.__timg(file, alt)` builds a gallery `<img>` that loads the small WebP from the `t/` folder (400 px, or 800 px on sharper screens). If the WebP is missing, it falls back to the original JPG.
- The nav block opens and closes the phone menu (Escape closes it too).

**The config loader** (the big `async function` starting with `const preview = ...`) reads `config.json` once, then runs one part per section:

| Heading | What it does |
|---|---|
| `Writing` | Shows posts from `writing.json` (up to `maxPosts`, 4 if unset) and points the Subscribe button at your Substack |
| `Art` | Builds the art mosaic and wires up the lightbox, arrows and keyboard (← → Esc) |
| `Photos` | Same for photos, with the place as the caption |
| `Design` | Splits items into the deck row and the print row; each opens in the lightbox |
| `Longform` | Builds the topic chips (fixed colours per topic; a new topic gets yellow), sorts essays newest first, filters on click |
| `Open to` | Puts your line in the badge by the tag at the top |
| `CV` | Points the Download CV button at `cv.file` |
| `CV by email` | Opens the "Get my CV" pop-up and sends the email address to the CV-request web app (see below) |
| `Case studies` | Draws the stats strip and the Challenge, Approach, Result cards; the first one opens by itself |
| `Contact form` | Sends the form to Formspree and shows a thank-you or an error |
| `Analytics` | Adds the GoatCounter counter, except in preview mode |

Every piece of text from `config.json` goes through a small `esc()` function before it reaches the page, so a stray `<` or `"` in your content can't break the layout or inject code.

**Blocks after the loader**

| Heading | What it does |
|---|---|
| `Theme toggle` | Switches dark and light, remembers the choice, and updates the phone's browser-bar colour |
| `Parallax` | Moves the hero stickers at different speeds and slides the word band as you scroll. Switched off for visitors who ask their system for reduced motion |
| `Gallery rows` | The arrow buttons, progress bar and "View all N" grid for the gallery sections |
| `Live tiles` (`window.__mosaic`) | Packs the mosaic with tiles of random sizes (6×4 grid on desktop, 4×6 on phones), deals every picture onto some tile, then slides one tile at a time to its next picture, only while the mosaic is on screen |
| `Light randomisation` | Makes each visit a little different: picks one of several lines wherever `data-pick` is used, fills the band with a shuffled mix of lab words (`lab`) and desk words (`desk`), and gives cards and stickers small random tilts |

## `config.json` reference

Every section has `enabled: true/false`. The fields:

| Key | Fields |
|---|---|
| `openTo` | `text` |
| `cv` | `file` (defaults to `cv.pdf`) |
| `cvRequest` | `endpoint` (the web app address) |
| `caseStudies` | `stats` (list of `{value, label}`), `statsNote`, `items` (see README for the case format) |
| `writing` | `substackUrl`, `maxPosts` |
| `art` | `instagram`, `pieces`: `{file, title, year, medium}` |
| `photos` | `instagram`, `items`: `{file, title, place}` |
| `design` | `items`: `{file, title, note, year, kind}`, where `kind` is `"deck"` or `"print"` |
| `longform` | `topics` (the filter order), `items`: `{title, topic, date, minutes, excerpt, link}` |
| `contactForm` | `formspreeId` |
| `analytics` | `goatcounterCode` |

`config.json` must stay valid JSON: double quotes, commas between items and none after the last one. If it breaks, the optional sections simply stay hidden. Paste it into any JSON checker if a section disappears after an edit.

## The background jobs

**Gallery thumbnails** (`thumbs.yml` → `scripts/make_thumbs.py`). When you push pictures into `art/`, `photos/` or `design/` on `main`, the Action makes `NAME-400.webp` and `NAME-800.webp` in that folder's `t/` and commits them. It only makes missing or out-of-date copies. To run it yourself: `pip install pillow`, then `python3 scripts/make_thumbs.py`.

**Substack posts** (`substack.yml` → `scripts/fetch_substack.py`). Every day at 7:00 IST, and whenever `config.json` changes, it reads `your-substack/feed` and saves the newest 12 posts (title, link, date, short excerpt, image) to `writing.json`. It does nothing while `writing` is off. Run it now from **Actions → Update writing from Substack → Run workflow**.

## Outside services

| Service | Used for | What the site sends |
|---|---|---|
| GitHub Pages | Hosting | |
| jsDelivr | The Archivo font | A normal font request |
| Formspree | Contact form | Whatever the visitor types in the form |
| GoatCounter | Visitor counts | Page views, without cookies; also a "cv-request" event when someone asks for the CV |
| Substack | Writing | Nothing from visitors; the Action reads your public feed |
| Google Apps Script | CV by email | The visitor's email, name and the page address |

### CV by email, in short

The "Get my CV" form posts to a small Google Apps Script web app that you own. The app checks the request, emails your CV to the visitor from your Google account and logs the request in a private Sheet. The CV file, the Sheet and the script's code stay in your Google account; they are not part of this repo. The form has a hidden decoy field (`company_url`) that only bots fill in, and those submissions are quietly dropped. To change how the emails read or who can ask, edit the script in Google Apps Script and deploy a new version of the same deployment, so the address in `config.json` stays the same.

## How to make common changes

- **Change a colour**: edit the variable in the `light palette` block (and in `dark palette` if it differs there).
- **Add a gallery picture**: upload the JPG into `art/`, `photos/` or `design/`, add an entry to the matching list in `config.json`, commit to `main`. Thumbnails follow a minute later. Keep JPGs under about 500 KB.
- **Add an app to Build**: copy an `<article class="proj">` block in `#build` and change the text, chips and link.
- **Change the hero stickers**: edit the `.layer` elements inside `.collage`. `data-depth` sets the parallax speed (negative values move the other way).
- **Change the word band**: edit the `lab` and `desk` word lists in the `Light randomisation` block.
- **Add a new section**: add the HTML with `data-section="yourname" hidden`, a switch in `config.json`, and a part in the config loader that calls `show('yourname')` when it is on.
- **Check before going live**: open `https://martiandino.github.io/?preview` to see hidden sections with sample content.

## Is any of this private?

No. This repository is public, so everything in it, including this guide and every value in `config.json`, can be read by anyone. That is normal for a GitHub Pages site and nothing secret is kept here. Keep it that way: never commit passwords, API keys, your CV file, phone numbers or confidential work figures. The private parts of the CV-by-email feature (the script, the CV and the log) live in your Google account, not here.

## Testing on your computer

Because the page fetches `config.json`, opening `index.html` by double-clicking won't load the sections. Run a tiny local server from the repo folder instead:

```
python3 -m http.server 8000
```

then open `http://localhost:8000` (add `?preview` to see hidden sections).
