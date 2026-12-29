"""Build the static site with `uv run build.py`."""

import json
from pathlib import Path
from shutil import copyfile
from urllib.parse import urlsplit

from jinja2 import Environment, FileSystemLoader, StrictUndefined
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "dist"
DEFAULT = "fr"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def build():
    policies = read_json(ROOT / "shared/privacy_policies.json")
    app = policies.pop("mintPlayer")
    locales = {p.parent.name: read_json(p) for p in sorted((ROOT / "content").glob("*/labels.json"))}
    hosting = read_json(ROOT / "hosting.json")
    if locales.keys() != hosting.keys():
        raise ValueError(f"Missing locale or hosting notice: {locales.keys() ^ hosting.keys()}")
    pages = {code: "index.html" if code == DEFAULT else f"{code}.html" for code in locales}
    if DEFAULT not in pages:
        raise ValueError(f"Missing default language: {DEFAULT}")
    env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=True,
                      undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)
    template = env.get_template("index.html")
    markdown = MarkdownIt("commonmark", {"html": False})
    rendered = {}
    for code, labels in locales.items():
        folder = ROOT / "content" / code
        if labels.keys() != locales[DEFAULT].keys() or not all(
            isinstance(value, str) and value.strip() for value in [*labels.values(), hosting[code]]
        ):
            raise ValueError(f"Incomplete labels or hosting notice: {code}")

        def article(key):
            path = folder / f"{key}.md"
            text = path.read_text(encoding="utf-8").strip()
            if not text or "{{" in text or "[à compléter]" in text:
                raise ValueError(f"Incomplete policy: {path}")
            return markdown.render(text)

        groups = {}
        for group, providers in policies.items():
            groups[group] = []
            for key, provider in providers.items():
                url = urlsplit(provider["url"])
                if url.scheme != "https" or not url.hostname:
                    raise ValueError(f"Expected an HTTPS URL for {key}")
                groups[group].append(dict(provider, id=key, body=article(key)))
        rendered[pages[code]] = template.render(
            lang=code, labels=labels, locales=locales, pages=pages, app=app,
            body=article("mintPlayer"), groups=groups, hosting=hosting[code],
        )

    OUT.mkdir(exist_ok=True)
    for filename, html in rendered.items():
        (OUT / filename).write_text(html, encoding="utf-8")
    for asset in ("logo.svg", "style.css"):
        copyfile(ROOT / asset, OUT / asset)
    print(f"{len(rendered)} pages → {OUT}")


if __name__ == "__main__":
    build()
