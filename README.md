# martiandino.github.io

Arnab Pal's portfolio. Live at https://martiandino.github.io

## Preview hidden sections

Open **https://martiandino.github.io/?preview** to see the Writing and Art sections, with sample content, before they go live. Normal visitors don't see them.

## Switch on Writing (Substack)

1. Open `config.json` on GitHub and click the pencil icon to edit it.
2. Under `"writing"`, set `"enabled": true` and paste your Substack address, for example `"substackUrl": "https://blanckanvass.substack.com"`.
3. Commit. Your latest posts are pulled in within a few minutes, then updated every morning at 7:00 IST.
   - To refresh straight away, open **Actions → Update writing from Substack → Run workflow**.

## Switch on Art

1. Upload your images into an `art/` folder (**Add file → Upload files**, then type `art/` before the file name). JPGs under about 500 KB each keep the page fast.
2. In `config.json`, under `"art"`, add one entry for each piece:
   ```json
   { "file": "art/sunset.jpg", "title": "Sunset over the Hooghly", "year": "2023", "medium": "Watercolour" }
   ```
   Delete the `example.jpg` entry.
3. Set `"enabled": true` and commit.

To hide a section again, set `"enabled": false`.
