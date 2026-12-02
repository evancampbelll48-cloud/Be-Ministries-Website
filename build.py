"""Builds the Be Ministries website.

The words live in content/*.json (edited with Pages CMS at app.pagescms.org).
The design lives in templates/ and static/. Running `python3 build.py`
writes the finished website into the `site` folder. Cloudflare Pages runs
this automatically every time something is saved.
"""
import html, json, os, re, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "site")
PH = re.compile(r"\{\{([a-zA-Z0-9_]+)\.([a-zA-Z0-9_]+)\}\}")


def load(name):
    with open(os.path.join(ROOT, "content", name + ".json"), encoding="utf-8") as f:
        return json.load(f)


def read(name):
    with open(os.path.join(ROOT, "templates", name + ".html"), encoding="utf-8") as f:
        return f.read()


def fill(text, data):
    def sub(m):
        val = data.get(m.group(1), {}).get(m.group(2), "")
        return html.escape(str(val), quote=True).replace("\n", "<br>")
    return PH.sub(sub, text)


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(os.path.join(ROOT, "static"), OUT)
    site = load("site")
    layout = read("_layout")
    visit = read("_visit")
    pages = [f[:-5] for f in sorted(os.listdir(os.path.join(ROOT, "templates"))) if not f.startswith("_")]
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
