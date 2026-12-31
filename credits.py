#!/usr/bin/env python3
"""Writes index.html from credits.json and covers.json, checking that they agree with what's in music/."""
import html
import json
from itertools import groupby
from pathlib import Path

here = Path(__file__).resolve().parent
rows = json.loads((here / "credits.json").read_text())
files = {str(p.relative_to(here)) for p in (here / "music").rglob("*") if p.is_file() and not p.name.startswith(".")}
assert files == {row["path"] for row in rows}, "credits.json and music/ don't match"
covers = {row["album"]: row for row in json.loads((here / "covers.json").read_text())}
assert covers.keys() <= {f'{row["artist"]}/{row["album"]}' for row in rows}, "covers.json has albums that aren't here"

e = html.escape
sections = []
for (artist, album), tracks in groupby(rows, key=lambda row: (row["artist"], row["album"])):
    tracks = list(tracks)
    first = tracks[0]
    items = "\n".join(f'<li>{e(t["title"])} <small>{e(t["change"])}</small></li>' for t in tracks)
    art = covers.get(f"{artist}/{album}")
    cover = f"""Cover: <a href="{e(art["source"])}"><cite>{e(art["title"])}</cite></a>, {e(art["date"])}, {e(art["artist"])}.
{e(art["museum"])}, <a rel="license" href="{e(art["licence_url"])}">{e(art["licence"])}</a>, cropped""" if art else "No cover, to show what the app does without one"
    sections.append(f"""<section>
<h2>{e(artist)}: <cite>{e(album)}</cite></h2>
<p><a href="{e(first["source"])}">Source</a> · <a href="{e(first["archive"])}">Files from the Internet Archive</a> ·
<a rel="license" href="{e(first["licence_url"])}">{e(first["licence"])}</a></p>
<ul>
{items}
</ul>
<p><small>{cover}</small></p>
</section>""")

(here / "index.html").write_text(f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Segue demo collection</title>
<style>
:root {{ color-scheme: light dark; }}
body {{ font: 1rem/1.5 system-ui, sans-serif; max-width: 42rem; margin: 0 auto; padding: 1.5rem 1rem 4rem; }}
h2 {{ font-size: 1.1rem; margin: 2rem 0 0; }}
p {{ margin: .25rem 0; }}
ul {{ margin: .5rem 0; padding-left: 1.25rem; }}
small {{ opacity: .7; }}
</style>
</head>
<body>
<h1>Segue demo collection</h1>
<p>The {len(rows)} tracks that <a href="https://github.com/NIH-Industries/segue-apple">Segue</a> plays until it's told where your own music is.
Thank you to the people who made them and let everyone share them. None of them have anything to do with Segue, or endorse it.</p>
<p>Every file has had its tags rewritten. Where the sound was converted too, it says so.</p>
<p>The covers aren't the albums' own. They're works of art that <a href="https://www.clevelandart.org/open-access">the Cleveland Museum of Art</a>
has put in the public domain, chosen to suit the titles. Thank you to the museum, which has nothing to do with Segue either.</p>
<p><strong>This is only a demo.</strong> It's public because its music is free to share. Don't put your own collection
on the internet like this: keep it behind a password or a key.</p>
{chr(10).join(sections)}
</body>
</html>
""")
print(f"{len(rows)} tracks credited")
