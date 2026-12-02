# Be Ministries website

**Be who you were made to be.**

## Editing the words or photos (no coding)

1. Go to **https://app.pagescms.org** and sign in with the church's GitHub account.
2. Open the **be-ministries-website** project.
3. In the left menu, pick a page (for example **Pages → Give**), or
   **Every page** for things on every page: the menu, footer, slogan, and the
   visit bar with the address, Sunday times and phone number.
4. Each page is split into **Sections**, numbered from top to bottom.
   Each box is labeled with what it is (*Big title*, *Paragraph*,
   *Button text*, *Link address*, *Photo*) and what it said originally.
5. Change the text and press **Save**. The live website updates by itself
   in about 1–2 minutes.

**Tips**
- Titles and labels show in CAPITALS on the site automatically, so type them normally.
- In a *Paragraph* box, pressing Enter starts a new line.
- **Link address** boxes are where buttons go, for example a giving or sign-up page.
  Paste the full web address, starting with `https://`.
- **Photo** boxes let you upload a new picture. Wide photos work best.
- Made a mistake? Every save is kept. On GitHub, open the file's **History** to see or restore an older version.

## How it works (for whoever helps with the site later)

All files sit side by side in this repository:

| Files | What they are |
|---|---|
| `*.json` | All the words, links and photo choices, one file per page (`site.json` is shared) |
| `*.html` | The page layouts, with `{{section.field}}` placeholders (`_layout.html` and `_visit.html` are shared pieces) |
| `styles.css`, `script.js` | Design and the small script |
| `*.jpg`, `*.png` | Logos and photos; photos uploaded later through the editor go in `img/` |
| `build.py` | Fills the layouts with the content and writes the finished site to `site/` |
| `.pages.yml` | Tells Pages CMS which boxes to show |

**Hosting:** Cloudflare Pages, connected to this GitHub repository.
Build command `python3 build.py`, output folder `site`.

To change the layout or design, edit the `.html` layouts or `styles.css`.
If you add a new text spot to a layout, also add it to that page's
`.json` file and to `.pages.yml`.
