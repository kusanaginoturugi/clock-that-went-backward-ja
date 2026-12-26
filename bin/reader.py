#!/usr/bin/env python3
"""reader.py: write docs/index.html, the Japanese text for reading on a phone."""
import html
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'docs/index.html'
OUT.parent.mkdir(parents=True, exist_ok=True)
ja = re.findall(r'^\[(\d+)\] (.*)$', (ROOT / 'text/ja.txt').read_text(), re.M)
body, parts = ['<h2>一</h2>'], '二三四五'
for n, text in ja[1:]:
    if text in parts:
        body.append(f'<h2>{text}</h2>')
    else:
        body.append(f'<p>{html.escape(text)}</p>')
title = html.escape(ja[0][1])
intro = html.escape((ROOT / 'text/appendix-intro.txt').read_text().strip())
appendix = '\n'.join(f'<p>{html.escape(t)}</p>' for t in (ROOT / 'text/appendix.txt').read_text().splitlines())
text = '\n'.join(t for _, t in ja[1:])
def marks(name, text):
    """The ruby and the notes of one text (text/ruby*.txt, text/notes*.tsv), checked against it."""
    ruby = (ROOT / f'text/ruby{name}.txt').read_text().split()
    notes = [(line.split('\t') + ['', ''])[:4] for line in (ROOT / f'text/notes{name}.tsv').read_text().splitlines()]
    for word in [re.sub('｜|《.*?》', '', r) for r in ruby] + [n[0] for n in notes]:
        if word not in text:
            raise SystemExit(f'not in the text: {word}')
    return ruby, sorted(notes, key=lambda n: text.index(n[0]))


def picture(name, caption):
    if not name:
        return ''
    shutil.copy(ROOT / 'images' / name, OUT.parent)
    return f'<figure><img src="{name}" alt=""><figcaption>{html.escape(caption)}</figcaption></figure>'


ruby, notes = marks('', text)
ruby2, notes2 = marks('-appendix', (ROOT / 'text/appendix.txt').read_text())
note_items = '\n'.join(f'<li{s} data-a="{html.escape(a)}">{html.escape(t)}{picture(img, cap)}</li>'
                       for s, ns in (('', notes), (' data-s="1"', notes2)) for a, t, img, cap in ns)
after = '\n'.join(f'<p>{html.escape(t)}</p>' for t in (ROOT / 'text/afterword.txt').read_text().splitlines())
page = f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8">
<title>{title}</title>
<meta name="description" content="エドワード・ペイジ・ミッチェルの短編小説「The Clock That Went Backward」（1881年）の日本語訳。ルビと注つき。">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#1b1012);--ink:light-dark(#231618,#e6d9d2);--dim:light-dark(#8b7376,#957e7c);--wood:light-dark(#5b1a22,#3d1117);--edge:light-dark(#3f1016,#260a0e);--silver:#d3d4d6;--face:#ece7da;--size:18px}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:var(--size)/2 "Hiragino Mincho ProN","Noto Serif JP","Noto Serif CJK JP","Yu Mincho",serif;overflow-x:clip}}
header{{background:var(--wood);color:#f3e9e2;padding:28px 20px 0;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:16px;justify-content:center}}
header div{{align-self:center;justify-self:end;max-width:17rem;padding-bottom:28px}}
h1{{margin:0 0 .6rem;font-size:clamp(32px,8vw,52px);line-height:1.2;font-weight:600;word-break:keep-all}}
header p{{margin:0;word-break:keep-all;font-size:14px;line-height:1.7}}
svg{{display:block;width:100%;max-width:230px}}
main,section{{max-width:36em;margin:auto;padding:8px 20px 48px}}
section p{{margin:0;text-indent:1em}}ol{{padding-left:2em;font-size:.85em;line-height:1.8}}li{{margin-bottom:.8em}}
.intro{{font-size:.85em;color:var(--dim);margin-bottom:1.5em}}figure{{margin:.8em 0}}figure img{{display:block;max-width:100%;max-height:70vh}}figcaption{{color:var(--dim)}}rt{{font-size:.5em}}sup{{font:12px/1 system-ui,sans-serif}}sup a,li a{{color:var(--dim);padding:8px 4px}}
h2{{margin:3.5rem 0 1.5rem;text-align:center;font-size:1.25em;font-weight:600}}
main p{{margin:0;text-indent:1em;line-break:strict;overflow-wrap:anywhere}}
main p.s{{text-indent:0}}
main i{{float:right;margin:0 -2px 0 8px;font:13px/2.6 system-ui,sans-serif;color:var(--dim);text-indent:0;user-select:none}}
footer a{{color:inherit}}footer{{max-width:36em;margin:auto;padding:0 20px 96px;font-size:14px;line-height:1.8;color:var(--dim)}}
nav{{display:flex;width:max-content;margin:20px auto 0;border-radius:22px;overflow:hidden;background:var(--wood)}}
button{{width:48px;height:44px;border:0;background:none;color:#f3e9e2;font:600 16px system-ui,sans-serif;cursor:pointer}}
button:focus-visible{{outline:2px solid var(--silver);outline-offset:-4px}}
</style></head><body>
<header>
<div><h1>逆に<wbr>進んだ<wbr>時計</h1><p>エドワード・ペイジ・<wbr>ミッチェル<br>1881年<br><br>kusanagi<wbr>noturugi　訳<br>本邦初訳!?</p></div>
<svg viewBox="0 0 230 330" role="img" aria-label="三時十五分で止まった、丈の高いオランダ時計">
<path d="M22 330V92Q22 26 115 20Q208 26 208 92V330Z" fill="var(--edge)"/>
<path d="M34 330V96Q34 38 115 32Q196 38 196 96V330Z" fill="#7a2831"/>
<path d="M34 330V96Q34 38 115 32V330Z" fill="#8a323b"/>
<path d="M44 292V106Q44 52 115 45Q186 52 186 106V292Z" fill="none" stroke="var(--silver)" stroke-width="1.5"/>
<path d="M75 104A40 40 0 0 1 155 104Z" fill="#1f3350"/>
<path d="M75 104Q92 95 108 101T155 97V104Z" fill="#47604a"/>
<path d="M115 70A12 12 0 0 0 115 94Z" fill="#f1dfa4"/>
<circle cx="115" cy="178" r="64" fill="#a9abb0"/><circle cx="115" cy="178" r="59" fill="var(--face)"/>
<g id="marks" stroke="#231618" stroke-width="3"></g>
<path d="M115 178L149 187" stroke="#231618" stroke-width="6" stroke-linecap="round"/>
<path d="M115 178H165" stroke="#231618" stroke-width="3.5" stroke-linecap="round"/>
<circle cx="115" cy="178" r="5" fill="#231618"/>
<path d="M66 330V262H164V330Z" fill="var(--edge)"/>
<path d="M95 262V300M135 262V286" stroke="var(--silver)" stroke-width="1.5"/>
<path d="M87 300H103V330H87ZM127 286H143V322H127Z" fill="#a9abb0"/><path d="M95 300H103V330H95ZM135 286H143V322H135Z" fill="#7d8086"/>
</svg>
</header>
<nav aria-label="文字の大きさ"><button id="smaller" aria-label="文字を小さく">A−</button><button id="larger" aria-label="文字を大きく">A＋</button></nav>
<main>
{chr(10).join(body)}
</main>
<section>
<h2>訳者あとがき</h2>
{after}
<h2>付録　ライデンの救出</h2>
<p class="intro">{intro}</p>
{appendix}
<h2>注</h2>
<ol id="notes">
{note_items}
</ol>
</section>
<footer>原作 Edward Page Mitchell, “The Clock That Went Backward” (The Sun, 1881)。<br>翻訳 kusanaginoturugi、<a href="https://creativecommons.org/licenses/by/4.0/deed.ja">CC BY 4.0</a>。下訳と注の下書きには AI（Claude）を使った。<br><a href="clock-that-went-backward-ja.epub">ePub</a>　<a href="https://github.com/kusanaginoturugi/clock-that-went-backward-ja">原文・訳のメモ・誤りの連絡先</a>（右端の段落番号をそえてほしい）</footer>
<script>
{{
const get=k=>{{try{{return localStorage.getItem(k)}}catch{{return null}}}},put=(k,v)=>{{try{{localStorage.setItem(k,v)}}catch{{}}}};
const ps=[...document.querySelectorAll('main > *')].slice(1);
const RUBY='{' '.join(ruby)}';
const RUBY2='{' '.join(ruby2)}';
const app=[...document.querySelectorAll('.intro ~ p')],scope=l=>l.dataset.s?app:ps;
const notes=[...document.querySelectorAll('#notes li')];
const first=(w,f,s)=>{{const p=s.find(p=>p.innerHTML.includes(w));if(p)p.innerHTML=p.innerHTML.replace(w,f)}};
notes.forEach((l,i)=>{{first(l.dataset.a,l.dataset.a+String.fromCharCode(0xE000+i),scope(l));l.id='n'+(i+1);l.innerHTML=`<b>${{l.dataset.a}}</b>　${{l.innerHTML}}`;l.insertAdjacentHTML('beforeend',` <a href="#r${{i+1}}" aria-label="本文へ戻る">↩</a>`)}});
[[RUBY,ps],[RUBY2,app]].forEach(([list,s])=>list.split(' ').map(r=>/^(.*)｜(.*)《(.*)》$/.exec(r)).forEach(([,pre,w,r])=>first(pre+w,`${{pre}}<ruby>${{w}}<rt>${{r}}</rt></ruby>`,s)));
notes.forEach((l,i)=>first(String.fromCharCode(0xE000+i),`<sup id="r${{i+1}}"><a href="#n${{i+1}}">注${{i+1}}</a></sup>`,scope(l)));
ps.forEach((p,i)=>{{p.id='p'+(i+1);if(p.tagName!=='P')return;if(p.textContent[0]==='「')p.className='s';const n=document.createElement('i');n.textContent=i+1;p.prepend(n)}});
const here=()=>ps.find(p=>p.getBoundingClientRect().bottom>8);
let size=+get('size')||18;
const apply=()=>document.documentElement.style.setProperty('--size',size+'px');
const step=d=>{{const p=scrollY>200&&here(),a=p&&p.getBoundingClientRect(),r=p&&-a.top/a.height;size=Math.min(30,Math.max(14,size+d));apply();put('size',size);if(p){{const b=p.getBoundingClientRect();scrollBy(0,b.top+r*b.height)}}}};
document.getElementById('smaller').onclick=()=>step(-2);
document.getElementById('larger').onclick=()=>step(2);
apply();
document.getElementById('marks').innerHTML=[...Array(12)].map((_,i)=>`<path d="M115 124V${{i%3?130:135}}" transform="rotate(${{i*30}} 115 178)"/>`).join('');
const at=get('at');
if(at&&!location.hash)document.getElementById(at)?.scrollIntoView();
let t;addEventListener('scroll',()=>{{clearTimeout(t);t=setTimeout(()=>put('at',scrollY<200?'':here()?.id||''),300)}},{{passive:true}});
}}
</script></body></html>
'''
OUT.write_text(page)
print(OUT, len(ja))
