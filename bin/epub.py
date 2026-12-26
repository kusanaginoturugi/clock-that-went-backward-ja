#!/usr/bin/env python3
"""epub.py: make a vertical EPUB (docs/) through Aozora Bunko text and AozoraEpub3.

Run reader.py first. AOZORAEPUB3 names the directory of AozoraEpub3, AOZORAEPUB3_INI its settings
(default: AozoraEpub3.ini in that directory)."""
import os
import re
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = Path(os.environ['AOZORAEPUB3']).resolve()
INI = Path(os.environ.get('AOZORAEPUB3_INI', TOOL / 'AozoraEpub3.ini')).resolve()
JAVA = next((j for j in ('/usr/lib/jvm/java-21-openjdk/bin/java',) if Path(j).exists()), 'java')
AUTHOR = 'エドワード・ペイジ・ミッチェル'
DIGITS = '〇一二三四五六七八九'


def kanji(match):
    """Numbers for vertical lines: years digit by digit, others as they are read (18 -> 十八)."""
    n = match[0]
    if len(n) > 2:
        return ''.join(DIGITS[int(d)] for d in n)
    tens, ones = divmod(int(n), 10)
    return ('' if tens < 2 else DIGITS[tens]) + ('十' if tens else '') + (DIGITS[ones] if ones or not tens else '')


def vertical(text):
    return re.sub('[A-Z](?=・)', lambda m: chr(ord(m[0]) + 0xFEE0), re.sub(r'\d+', kanji, re.sub(r'(?<=\d)\.(?=\d)', '・', text)))


def heading(text):
    return f'［＃改ページ］\n［＃大見出し］{text}［＃大見出し終わり］\n'


ja = [t for _, t in re.findall(r'^\[(\d+)\] (.*)$', (ROOT / 'text/ja.txt').read_text(), re.M)]
title, body = ja[0], '\n'.join(ja[1:])


def mark(name, text, start):
    """Add ruby (text/ruby*.txt) and note numbers from start (text/notes*.tsv) to a text; return it and its notes."""
    notes = [(line.split('\t') + ['', ''])[:4] for line in (ROOT / f'text/notes{name}.tsv').read_text().splitlines()]
    notes.sort(key=lambda n: text.index(n[0]))
    for i, (word, *_) in enumerate(notes):
        text = text.replace(word, word + chr(0xE000 + i), 1)
    for entry in (ROOT / f'text/ruby{name}.txt').read_text().split():
        word = re.sub('｜|《.*?》', '', entry)
        if word not in text:
            raise SystemExit(f'not in the text: {word}')
        text = text.replace(word, entry, 1)
    for i in range(len(notes)):
        text = text.replace(chr(0xE000 + i), f'［＃行右小書き］（注{kanji([str(start + i)])}）［＃行右小書き終わり］')
    return text, notes


body, notes = mark('', body, 1)
appendix, more = mark('-appendix', (ROOT / 'text/appendix.txt').read_text(), len(notes) + 1)
notes += more
out = ROOT / 'build'
out.mkdir(exist_ok=True)
lines = [heading('一').replace('［＃改ページ］\n', '')]
for text in body.split('\n'):
    lines.append(heading(text) if text in '二三四五' else text if text[0] == '「' else '　' + text)
lines.append(heading('訳者あとがき'))
lines += ['　' + vertical(t) for t in (ROOT / 'text/afterword.txt').read_text().splitlines()]
lines.append(heading('付録　ライデンの救出'))
lines.append('　' + vertical((ROOT / 'text/appendix-intro.txt').read_text().strip()) + '\n')
lines += ['　' + t for t in appendix.splitlines()]
lines.append(heading('注'))
for i, (w, t, img, cap) in enumerate(notes):
    lines.append(f'（{kanji([str(i + 1)])}）{w}　{vertical(t)}\n')
    if img:
        shutil.copy(ROOT / 'images' / img, ROOT / 'build')
        lines.append(f'［＃挿絵（{img}）入る］\n［＃小書き］{vertical(cap)}［＃小書き終わり］\n')
lines.append(heading('奥付'))
lines += [t + '\n' for t in (ROOT / 'text/colophon.txt').read_text().splitlines()]
txt = out / f'{title} - {AUTHOR}.txt'
txt.write_text(f'{title}\n{AUTHOR}\n\n［＃改ページ］\n' + '\n'.join(lines) + '\n')

# The cover is the clock of the reading page.
page = (ROOT / 'docs/index.html').read_text()
svg = re.search('<svg.*?</svg>', page, re.S)[0]
marks = ''.join(f'<path d="M115 124V{130 if i % 3 else 135}" transform="rotate({i * 30} 115 178)"/>' for i in range(12))
svg = re.sub('(<g id="marks"[^>]*>)', lambda m: m[1] + marks, svg)
with tempfile.TemporaryDirectory() as tmp:
    (Path(tmp) / 'cover.html').write_text(f'''<!DOCTYPE html><meta charset="utf-8"><style>
:root{{--edge:#3f1016;--silver:#d3d4d6;--face:#ece7da}}body{{margin:0;width:1200px;height:1600px;overflow:hidden;background:#5b1a22;color:#f3e9e2;font-family:"Noto Serif CJK JP",serif;position:relative}}
h1{{margin:0;position:absolute;right:90px;top:110px;writing-mode:vertical-rl;font-size:150px;line-height:1.25;font-weight:600}}
p{{margin:0;position:absolute;right:300px;top:330px;writing-mode:vertical-rl;font-size:46px}}svg{{position:absolute;left:70px;bottom:0;width:740px}}</style>
<h1>{title}</h1>{svg}''')
    cover = out / 'cover.png'
    subprocess.run(['chromium', '--headless', '--disable-gpu', '--hide-scrollbars', '--window-size=1200,1600',
                    f'--screenshot={cover}', f'file://{tmp}/cover.html'], check=True, capture_output=True)
subprocess.run([JAVA, '-cp', 'AozoraEpub3.jar', 'AozoraEpub3', '-enc', 'UTF-8', '-i', str(INI), '-c', str(cover),
                '-of', '-d', str(out), str(txt)], cwd=TOOL, check=True)


def link_notes(source, target, count):
    """Copy the EPUB, linking each note mark in the text to its note and each note back to its mark."""
    with zipfile.ZipFile(source) as old:
        pages = {i.filename: old.read(i) for i in old.infolist()}
        order = old.infolist()
    names = [n for n in pages if re.search(r'/xhtml/\d+\.xhtml$', n)]
    for i in range(1, count + 1):
        n = kanji([str(i)])
        mark, note = f'<span class="super">（注{n}）</span>', f'<p>（{n}）'
        page = [k for k in names if mark in pages[k].decode()]
        home = [k for k in names if note in pages[k].decode()]
        if len(page) != 1 or len(home) != 1:
            raise SystemExit(f'note {i}: marks on {page}, notes on {home}')
        href = [Path(k[0]).name for k in (page, home)]
        pages[page[0]] = pages[page[0]].decode().replace(
            mark, f'<a id="r{i}" epub:type="noteref" href="{href[1]}#n{i}">{mark}</a>', 1).encode()
        pages[home[0]] = pages[home[0]].decode().replace(
            note, f'<p id="n{i}"><a href="{href[0]}#r{i}">（{n}）</a>', 1).encode()
    with zipfile.ZipFile(target, 'w') as new:
        for item in order:
            new.writestr(item, pages[item.filename], item.compress_type)


target = ROOT / 'docs/clock-that-went-backward-ja.epub'
link_notes(txt.with_suffix('.epub'), target, len(notes))
print(target)
