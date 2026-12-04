#!/usr/bin/env python3
"""Build an interview prep EPUB from chapters.py in the same folder.

chapters.py defines OUT_NAME, BOOK_ID, TITLE, TITLE_LINES and CHAPTERS.
CHAPTERS is a list of (stem, title, items). Each item is one of:
  ("p", text)                    a plain paragraph
  ("scene", text)                one italic scene line
  ("qa", question, answer, why)  a spoken answer and the reasoning under it
The EPUB is written to the parent folder (the application pack).
"""
from __future__ import annotations

import html
import re
import shutil
import sys
import zipfile
from pathlib import Path

BUILD = Path(__file__).resolve().parent
sys.path.insert(0, str(BUILD))
import chapters as content  # noqa: E402

OUT = BUILD.parent / content.OUT_NAME

CSS = """
body { font-family: Georgia, "Times New Roman", serif; line-height: 1.55; margin: 1.2em; color: #111; }
h1 { font-size: 1.5em; color: #0b1f3a; margin: 0 0 0.6em; }
h2 { font-size: 1.1em; color: #0b1f3a; margin: 1.6em 0 0.4em; }
p { margin: 0.6em 0; }
.scene { font-style: italic; color: #444; }
.say { background: #f4f1ea; border-left: 4px solid #c9a66b; padding: 0.6em 0.9em; }
.why { color: #243b55; }
"""


def esc(text: str) -> str:
    return html.escape(text, quote=False)


def render(item: tuple) -> str:
    kind = item[0]
    if kind == "p":
        return f"<p>{esc(item[1])}</p>"
    if kind == "scene":
        return f'<p class="scene">{esc(item[1])}</p>'
    if kind == "qa":
        _, question, answer, why = item
        return (
            f"<h2>{esc(question)}</h2>\n"
            f'<p class="say">{esc(answer)}</p>\n'
            f'<p class="why"><strong>Why it works.</strong> {esc(why)}</p>'
        )
    raise ValueError(f"unknown item type {kind!r}")


def page(title: str, body: str) -> str:
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
        '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" lang="en">\n'
        f'<head><meta charset="utf-8"/><title>{esc(title)}</title>'
        '<link rel="stylesheet" type="text/css" href="style.css"/></head>\n'
        f"<body>\n{body}\n</body>\n</html>\n"
    )


def build() -> Path:
    oebps = BUILD / "OEBPS"
    meta = BUILD / "META-INF"
    if oebps.exists():
        shutil.rmtree(oebps)
    oebps.mkdir(parents=True)
    meta.mkdir(parents=True, exist_ok=True)

    (BUILD / "mimetype").write_text("application/epub+zip", encoding="utf-8")
    (meta / "container.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">\n'
        '  <rootfiles><rootfile full-path="OEBPS/content.opf" '
        'media-type="application/oebps-package+xml"/></rootfiles>\n</container>\n',
        encoding="utf-8",
    )
    (oebps / "style.css").write_text(CSS, encoding="utf-8")

    title_body = f"<h1>{esc(content.TITLE)}</h1>\n" + "\n".join(
        f"<p>{esc(line)}</p>" for line in content.TITLE_LINES
    )
    (oebps / "title.xhtml").write_text(page(content.TITLE, title_body), encoding="utf-8")

    manifest = [
        '<item id="css" href="style.css" media-type="text/css"/>',
        '<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
        '<item id="title" href="title.xhtml" media-type="application/xhtml+xml"/>',
    ]
    spine = ['<itemref idref="title"/>']
    nav_items, ncx_points = [], []

    for i, (stem, title, items) in enumerate(content.CHAPTERS, start=1):
        fname = f"{stem}.xhtml"
        body = f"<h1>{esc(title)}</h1>\n" + "\n".join(render(item) for item in items)
        (oebps / fname).write_text(page(title, body), encoding="utf-8")
        manifest.append(f'<item id="{stem}" href="{fname}" media-type="application/xhtml+xml"/>')
        spine.append(f'<itemref idref="{stem}"/>')
        nav_items.append(f'<li><a href="{fname}">{esc(title)}</a></li>')
        ncx_points.append(
            f'<navPoint id="n{i}" playOrder="{i}"><navLabel><text>{esc(title)}</text></navLabel>'
            f'<content src="{fname}"/></navPoint>'
        )

    nav_body = '<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>' + "".join(nav_items) + "</ol></nav>"
    (oebps / "nav.xhtml").write_text(page("Contents", nav_body), encoding="utf-8")
    manifest.append('<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>')

    (oebps / "content.opf").write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<package xmlns="http://www.idpf.org/2007/opf" unique-identifier="BookId" version="3.0" xml:lang="en">\n'
        '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
        f'<dc:identifier id="BookId">{content.BOOK_ID}</dc:identifier>'
        f"<dc:title>{esc(content.TITLE)}</dc:title><dc:creator>Meshack Ariri</dc:creator>"
        '<dc:language>en</dc:language><meta property="dcterms:modified">2026-11-26T07:00:00Z</meta></metadata>\n'
        "<manifest>" + "".join(manifest) + "</manifest>\n"
        '<spine toc="ncx">' + "".join(spine) + "</spine>\n</package>\n",
        encoding="utf-8",
    )
    (oebps / "toc.ncx").write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">'
        f'<head><meta name="dtb:uid" content="{content.BOOK_ID}"/></head>'
        f"<docTitle><text>{esc(content.TITLE)}</text></docTitle><navMap>" + "".join(ncx_points) + "</navMap></ncx>\n",
        encoding="utf-8",
    )

    if OUT.exists():
        OUT.unlink()
    with zipfile.ZipFile(OUT, "w") as zf:
        zf.write(BUILD / "mimetype", "mimetype", compress_type=zipfile.ZIP_STORED)
        zf.write(meta / "container.xml", "META-INF/container.xml", compress_type=zipfile.ZIP_DEFLATED)
        for path in sorted(oebps.iterdir()):
            zf.write(path, f"OEBPS/{path.name}", compress_type=zipfile.ZIP_DEFLATED)
    return OUT


def report() -> None:
    texts = [t for _, _, items in content.CHAPTERS for item in items for t in item[1:]]
    joined = " ".join(texts)
    questions = sum(1 for _, _, items in content.CHAPTERS for item in items if item[0] == "qa")
    print("chapters", len(content.CHAPTERS), "questions", questions, "words", len(joined.split()))
    print("long dashes", len(re.findall("[\u2014\u2013]", joined)))
    for _, _, items in content.CHAPTERS:
        for item in items:
            if item[0] == "qa" and len(item[2].split()) > 95:
                print("long answer:", item[1], len(item[2].split()), "words")


if __name__ == "__main__":
    print(build())
    report()
