#!/usr/bin/env python3
"""side-by-side.py: write build/side-by-side.html, the original beside the translation."""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def paragraphs(name):
    return dict(re.findall(r'^\[(\d+)\] (.*)$', (ROOT / name).read_text(), re.M))


en, ja = paragraphs('source/en.txt'), paragraphs('text/ja.txt')
if en.keys() != ja.keys():
    raise SystemExit(f'paragraphs differ: {sorted(en.keys() ^ ja.keys(), key=int)}')
rows = '\n'.join(f'<section id="p{n}"><a href="#p{n}">{n}</a><p lang="ja">{html.escape(ja[n])}</p>'
                 f'<p lang="en">{html.escape(en[n])}</p></section>' for n in en)
(ROOT / 'build').mkdir(exist_ok=True)
(ROOT / 'build/side-by-side.html').write_text(f'''<!DOCTYPE html>
<html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>逆に進んだ時計（対訳）</title>
<style>
:root {{ color-scheme: light dark }}
body {{ max-width: 72rem; margin: auto; padding: 1rem; font-family: serif; line-height: 1.8 }}
section {{ display: grid; grid-template-columns: 2.5rem 1fr 1fr; gap: 1.5rem; border-top: 1px solid #8884 }}
section > a {{ padding-top: 1rem; color: #888; font: .8rem sans-serif; text-decoration: none }}
[lang=en] {{ opacity: .75; line-height: 1.5 }}
@media (max-width: 45rem) {{ section {{ display: block }} }}
</style>
{rows}
</html>
''')
print(ROOT / 'build/side-by-side.html')
