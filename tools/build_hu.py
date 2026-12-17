#!/usr/bin/env python3
"""Generate hu.html (the Hungarian page at /hu) from index.html.

index.html is the only file to edit by hand. Every Hungarian string lives in
data-hu / data-hu-alt / data-hu-label / data-hu-title / data-hu-href attributes;
this script writes those strings into the HTML so search engines see the
Hungarian text without running JavaScript. Run after every change to index.html:

    python3 tools/build_hu.py
"""
import html, pathlib, re, subprocess, sys

root = pathlib.Path(__file__).resolve().parent.parent
def credits_html(lang):
    return subprocess.run(['node', str(root / 'tools' / 'render_credits.js'), lang], check=True, capture_output=True, text=True).stdout

CRED = re.compile(r'<div id="credits">.*?</div><p class="imdbMore">', re.S)
def put_credits(text, lang):
    new, n = CRED.subn(lambda m: '<div id="credits">' + credits_html(lang) + '</div><p class="imdbMore">', text)
    if n != 1:
        sys.exit('build_hu: credits container not found')
    return new

# The English page carries the Film credits as plain HTML too (the script re-renders them on load).
src = put_credits((root / 'index.html').read_text(encoding='utf-8'), 'en')
(root / 'index.html').write_text(src, encoding='utf-8')
s = src

def sub1(old, new):
    global s
    if s.count(old) != 1:
        sys.exit(f'build_hu: expected exactly one match for: {old[:80]!r} (found {s.count(old)})')
    s = s.replace(old, new)

# --- head -------------------------------------------------------------
sub1('<html lang="en">', '<html lang="hu">')
s = re.sub(r'<title>.*?</title>', '<title>Gosztonyi Csaba színész – showreel, szerepek, castingfotók</title>', s, count=1)
s = re.sub(r'<meta name="description" content="[^"]*">',
           '<meta name="description" content="Gosztonyi Csaba színész, Budapest és Belgrád. 190 cm, játszható életkor 45–58, angolul folyékonyan beszél. Showreel, jelenetek, szerepek (Berlin Station, Treadstone, Nem vagyok a barátod), castingfotók és közvetlen elérhetőség.">', s, count=1)
sub1('<link rel="canonical" href="https://csabagosztonyi.com/">', '<link rel="canonical" href="https://csabagosztonyi.com/hu">')
s = re.sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="Gosztonyi Csaba – színész">', s, count=1)
s = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="Aki kézben tartja a helyzetet. És aki már nem. Showreel, jelenetek, szerepek, castingfotók és elérhetőség.">', s, count=1)
sub1('<meta property="og:url" content="https://csabagosztonyi.com/">', '<meta property="og:url" content="https://csabagosztonyi.com/hu">')
s = re.sub(r'<meta property="og:image:alt" content="[^"]*">', '<meta property="og:image:alt" content="Gosztonyi Csaba színész">', s, count=1)
sub1('<meta property="og:locale" content="en_GB"><meta property="og:locale:alternate" content="hu_HU">',
     '<meta property="og:locale" content="hu_HU"><meta property="og:locale:alternate" content="en_GB">')

# --- visible text -----------------------------------------------------
sub1('<h1>Csaba<br>Gosztonyi</h1>', '<h1>Gosztonyi<br>Csaba</h1>')
s = s.replace('Gosztonyi-Csaba-EN.pdf', 'Gosztonyi-Csaba-HU.pdf')

text_re = re.compile(r'<([a-zA-Z][a-zA-Z0-9]*)(\s[^>]*?)\sdata-hu="([^"]*)"([^>]*)>([^<]*)</\1>')
def text_fix(m):
    tag, pre, hu, post, inner = m.groups()
    en = html.escape(html.unescape(inner), quote=True)
    return f'<{tag}{pre} data-hu="{hu}" data-en="{en}"{post}>{hu}</{tag}>'
s, n_text = text_re.subn(text_fix, s)
# elements whose data-hu is the first attribute
text_re2 = re.compile(r'<([a-zA-Z][a-zA-Z0-9]*)\sdata-hu="([^"]*)"([^>]*)>([^<]*)</\1>')
def text_fix2(m):
    tag, hu, post, inner = m.groups()
    en = html.escape(html.unescape(inner), quote=True)
    return f'<{tag} data-hu="{hu}" data-en="{en}"{post}>{hu}</{tag}>'
s, n_text2 = text_re2.subn(text_fix2, s)

# --- attributes -------------------------------------------------------
ATTRS = {'data-hu-alt': 'alt', 'data-hu-label': 'aria-label', 'data-hu-title': 'title', 'data-hu-href': 'href'}
def attr_fix(m):
    t = m.group(0)
    for dk, a in ATTRS.items():
        hv = re.search(r'\s' + dk + r'="([^"]*)"', t)
        av = re.search(r'\s' + a + r'="([^"]*)"', t)
        if hv and av:
            t = t.replace(av.group(0), f' {a}="{hv.group(1)}" data-en-{a.split("-")[-1]}="{av.group(1)}"', 1)
    return t
s, n_attr = re.subn(r'<[a-zA-Z][^>]*\sdata-hu-(?:alt|label|title|href)="[^"]*"[^>]*>', attr_fix, s)

s = put_credits(s, 'hu')
left = len(re.findall(r'\sdata-hu="', s)) - len(re.findall(r'\sdata-en="', s))
s = s.replace('<!doctype html>', '<!doctype html>\n<!-- Generated from index.html by tools/build_hu.py. Do not edit by hand. -->', 1)
(root / 'hu.html').write_text(s, encoding='utf-8')
print(f'hu.html written: {n_text + n_text2} texts, {n_attr} attribute tags, {left} data-hu elements left for JavaScript')
