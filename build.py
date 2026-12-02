"""Builds the Be Ministries website.

All files sit side by side in this repository:
  *.json   the words, links and photo choices (edited with Pages CMS at app.pagescms.org)
  *.html   the page layouts (files starting with _ are shared pieces)
  styles.css, script.js, *.png, *.jpg   design and photos
  img/     photos uploaded later through the editor

Running `python3 build.py` writes the finished website into the `site` folder.
Cloudflare Pages runs this automatically every time something is saved.
"""
import html, json, os, re, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")
PH = re.compile(r"\{\{([a-zA-Z0-9_]+)\.([a-zA-Z0-9_]+)\}\}")
TOP_LEVEL_IMAGES = {"logo.png", "logo-white.png", "favicon.png"}   # served next to the pages
IMAGE_EXT = (".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg")


def load(name):
    with open(os.path.join(ROOT, name + ".json"), encoding="utf-8") as f:
        return json.load(f)


def read(name):
    with open(os.path.join(ROOT, name + ".html"), encoding="utf-8") as f:
        return f.read()


def fill(text, data):
    def sub(m):
        val = data.get(m.group(1), {}).get(m.group(2), "")
        return html.escape(str(val), quote=True).replace("\n", "<br>")
    return PH.sub(sub, text)


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(os.path.join(OUT, "img"))

    # design files and photos
    for f in os.listdir(ROOT):
        src = os.path.join(ROOT, f)
        if not os.path.isfile(src):
            continue
        low = f.lower()
        if low in ("styles.css", "script.js") or low in TOP_LEVEL_IMAGES:
            shutil.copy(src, os.path.join(OUT, f))
        elif low.endswith(IMAGE_EXT):
            shutil.copy(src, os.path.join(OUT, "img", f))
    uploads = os.path.join(ROOT, "img")
    if os.path.isdir(uploads):
        for f in os.listdir(uploads):
            if f.lower().endswith(IMAGE_EXT):
                shutil.copy(os.path.join(uploads, f), os.path.join(OUT, "img", f))

    # pages: every .html file not starting with _ that has a matching .json file
    site = load("site")
    layout = read("_layout")
    visit = read("_visit")
    pages = sorted(f[:-5] for f in os.listdir(ROOT)
                   if f.endswith(".html") and not f.startswith("_")
                   and os.path.exists(os.path.join(ROOT, f[:-5] + ".json")))
    for name in pages:
        data = dict(site)
        data.update(load(name))
        page = layout.replace("{{MAIN}}", read(name).replace("{{VISIT}}", visit))
        page = fill(page, data).replace('"/img/', '"img/')
        with open(os.path.join(OUT, name + ".html"), "w", encoding="utf-8") as f:
            f.write(page)
    print(f"Built {len(pages)} pages into {OUT}")


if __name__ == "__main__":
    main()
