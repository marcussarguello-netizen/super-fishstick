import re, sys
sys.path.insert(0, '/home/claude/design/gen')
import menu, footer as F, mobile
SUP = open('/home/claude/design/project/Support.dc.html').read()
_h = SUP[min(i for i in (SUP.find('<div class="k-promo"'), SUP.find('<div style="background: #111111; color: #ffffff; padding: 10px 20px')) if i >= 0):SUP.index('</header>') + 9]
_h = _h.replace(' aria-current="page" style="text-decoration: none; box-shadow: inset 0 -3px 0 #E7310E; padding-bottom: 4px">Support</a>', ' style="text-decoration: none">Support</a>')
SEARCH_RE = re.compile(r'<button aria-label="Search" style="background: none; border: 0; padding: 10px; cursor: pointer; display: flex">(.*?)</button>', re.S)
CART_RE = re.compile(r'<button aria-label="Cart" style="background: none; border: 0; padding: 10px; cursor: pointer; display: flex">(.*?)</button>', re.S)
def fix_icons(s):
    s = SEARCH_RE.sub(lambda m: f'<a href="Search.dc.html" aria-label="Search" style="padding: 10px; display: flex">{m.group(1)}</a>', s)
    s = CART_RE.sub(lambda m: f'<a href="Cart.dc.html" aria-label="Cart" style="padding: 10px; display: flex">{m.group(1)}</a>', s)
    s = re.sub(r'<button aria-label="Account" style="background: none; border: 0; padding: 10px; cursor: pointer; display: flex">(.*?)</button>', lambda m: '<a href="https://www.1laser.com/account/login" target="_blank" rel="noopener" aria-label="Account" style="padding: 10px; display: flex">' + m.group(1) + '</a>', s, flags=re.S)
    return mobile.patch_header(s)
def swap_nav(s, mhref='Main.dc.html#machines', holes=('', '', '')):
    a = s.index('<div class="mm-wrap"'); b = s.index('<a href="Support.dc.html"', a)
    return s[:a] + menu.nav_block(mhref, holes) + '\n        ' + s[b:]
HEADER = fix_icons(swap_nav(_h))
def header(current=None):
    h = HEADER
    if current == 'Support':
        h = h.replace('<a href="Support.dc.html" style="text-decoration: none">Support</a>', '<a href="Support.dc.html" aria-current="page" style="text-decoration: none; box-shadow: inset 0 -3px 0 #E7310E; padding-bottom: 4px">Support</a>')
    return h
BASECSS = 'body{margin:0;background:#ffffff}\na{color:#111111}a:hover{color:#c9290b}\n' + F.CSS + '\n' + menu.CSS + '\n' + mobile.CSS
def page(title, body, script, extra_css=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800;900&amp;family=Inter:wght@400;500;600;700&amp;display=swap">
<style>
{BASECSS}
{extra_css}
</style>
</helmet>
<div id="top" style="font-family: Inter, system-ui, sans-serif; color: #111111; background: #ffffff; width: 100%">
  {header()}
{body}
  {F.footer()}
</div>
</x-dc>
{script}
</body>
</html>
'''
H1 = 'margin: 0; font-family: Archivo, Inter, sans-serif; font-weight: 900; text-transform: uppercase; line-height: 0.98'
H2 = 'margin: 0; font-family: Archivo, Inter, sans-serif; font-weight: 800; text-transform: uppercase; letter-spacing: -0.005em'
WRAP = 'max-width: 1280px; margin: 0 auto; padding-left: clamp(20px, 4vw, 40px); padding-right: clamp(20px, 4vw, 40px)'
GREY = 'color: #5d5d64'
def crumbs(parts):
    out = []
    for n, h in parts:
        out.append(f'<a href="{h}" style="color: #5d5d64; text-decoration: none">{n}</a>' if h else f'<span style="color: #111111; font-weight: 600">{n}</span>')
    return f'<nav aria-label="Breadcrumb" style="display: flex; gap: 8px; flex-wrap: wrap; font-size: 13px; color: #9a9aa1">' + '<span aria-hidden="true">/</span>'.join(out) + '</nav>'
def icon_svg(k, s=24, c='#E7310E', w=1.75):
    d = menu.ICON.get(k) or k
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{d}"></path></svg>'
