import re, sys, json
sys.path.insert(0, '/home/claude/design/gen')
CSS = ('.m-only{display:none}'
 '@media (max-width: 760px){'
 'body{overflow-x:hidden}'
 'body *{max-width:100%;box-sizing:border-box}'
 '.d-only{display:none!important}'
 '.m-only{display:flex!important}'
 'nav[aria-label="Main"]{display:none!important}'
 'h1{font-size:clamp(30px,9vw,40px)!important;line-height:1.04!important}'
 'h2{font-size:clamp(19px,5.6vw,24px)!important}'
 '[style*="grid-template-columns"]:not([style*="repeat(auto-fit"]){grid-template-columns:minmax(0,1fr)!important}'
 '[style*="grid-template-columns"][style*="repeat(4, minmax(0, 1fr))"],[style*="grid-template-columns: repeat(4, 1fr)"],.m2[style*="grid-template-columns"]{grid-template-columns:repeat(2,minmax(0,1fr))!important}'
 '.mkeep[style*="grid-template-columns"]{grid-template-columns:repeat(3,minmax(0,1fr))!important}'
 '.mcmp[style*="grid-template-columns"]{grid-template-columns:72px repeat(3,minmax(0,1fr))!important;gap:0 8px!important;font-size:12px}'
 '.mcmp *{font-size:12px!important}'
 '.m-span{grid-column:1/-1!important}'
 '[style*="grid-template-columns"]{gap:14px!important}'
 '[style*="display: flex"]{flex-wrap:wrap}'
 '[style*="display: flex"][style*="flex-direction: column"]{flex-wrap:nowrap}'
 '[style*="flex: 1 1 58%"],[style*="flex: 1 1 42%"]{flex-basis:100%!important}'
 'main[style*="padding: 40px 56px"],aside[style*="padding: 40px 56px"]{padding:24px 20px!important}'
 'aside[style*="position: sticky"],div[style*="position: sticky"]{position:static!important}'
 'table{display:block;overflow-x:auto}'
 '[style*="padding-top: 88px"],[style*="padding-top: 80px"],[style*="padding-top: 72px"],[style*="padding-top: 64px"],[style*="padding-top: 56px"]{padding-top:36px!important}'
 '[style*="padding-bottom: 96px"],[style*="padding-bottom: 80px"],[style*="padding-bottom: 72px"],[style*="padding-bottom: 64px"],[style*="padding-bottom: 56px"]{padding-bottom:36px!important}'
 '[style*="gap: 64px"],[style*="gap: 56px"],[style*="gap: 48px"]{gap:28px!important}'
 '[style*="padding: 56px"],[style*="padding: 40px;"]{padding:24px!important}'
 '[style*="font-size: 52px"],[style*="font-size: 44px"],[style*="font-size: 40px"]{font-size:32px!important}'
 '.has-bar{padding-bottom:88px}'
 '}')
HAMBURGER = '<a class="m-only" href="M-Menu.dc.html" aria-label="Menu" style="display: none; padding: 10px"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#111111" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M3.5 6.5h17M3.5 12h17M3.5 17.5h17"></path></svg></a>'
def patch_header(s):
    s = s.replace('<a href="Finder.dc.html" style="background: #111111; color: #ffffff; text-decoration: none; border-radius: 999px; padding: 0 18px; min-height: 40px;', '<a class="d-only" href="Finder.dc.html" style="background: #111111; color: #ffffff; text-decoration: none; border-radius: 999px; padding: 0 18px; min-height: 40px;')
    s = s.replace('<a href="Engineer.dc.html" style="background: #D92D0C; color: #ffffff; text-decoration: none; border-radius: 999px; padding: 0 18px; min-height: 40px;', '<a class="d-only" href="Engineer.dc.html" style="background: #D92D0C; color: #ffffff; text-decoration: none; border-radius: 999px; padding: 0 18px; min-height: 40px;')
    s = s.replace('<a href="https://www.1laser.com/account/login" target="_blank" rel="noopener" aria-label="Account"', '<a class="d-only" href="https://www.1laser.com/account/login" target="_blank" rel="noopener" aria-label="Account"')
    if 'M-Menu.dc.html' not in s:
        i = s.find('aria-label="Cart"')
        if i > 0:
            j = s.index('</a>', i) + 4
            s = s[:j] + '\n        ' + HAMBURGER + s[j:]
    return s
def add_css(s):
    if '.m-only{display:none}' in s: 
        s = re.sub(r'\.m-only\{display:none\}@media \(max-width: 760px\)\{.*?\}\}', lambda m: CSS, s, count=1, flags=re.S)
        return s
    return s.replace('</style>\n</helmet>', CSS + '\n</style>\n</helmet>', 1)
def bar(left, button):
    return ('\n  <div class="m-only" style="display: none; position: fixed; left: 0; right: 0; bottom: 0; z-index: 60; background: #ffffff; border-top: 1px solid #e6e6ea; padding: 12px 16px; gap: 12px; align-items: center; justify-content: space-between; box-shadow: 0 -8px 24px rgba(0,0,0,.08); font-family: Inter, system-ui, sans-serif">'
            f'<span style="display: flex; flex-direction: column; min-width: 0">{left}</span>{button}</div>')
BTN = 'flex: none; display: inline-flex; align-items: center; justify-content: center; min-height: 48px; padding: 0 22px; border-radius: 999px; background: #111111; color: #ffffff; border: 0; font-family: inherit; font-size: 15px; font-weight: 700; text-decoration: none; cursor: pointer'
# ---------- mobile copies ----------
NAME = re.compile(r'(["\'])(?!M-)([A-Z][A-Za-z0-9-]*\.dc\.html)')
def to_mobile(s, h):
    s = NAME.sub(lambda m: m.group(1) + 'M-' + m.group(2), s)
    s = re.sub(r'"\$preview":\s*\{"width":\s*1440,\s*"height":\s*(?:\d+|__H__)\}', f'"$preview":{{"width":390,"height":{h}}}', s)
    return s

def menu_page():
    import menu, chrome
    from items import ITEMS
    chev = '<svg class="chev" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#111111" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"></path></svg>'
    def sec(title, inner, open_=False):
        return f'''
    <details{' open' if open_ else ''} style="border-bottom: 1px solid #ededf0">
      <summary style="list-style: none; display: flex; justify-content: space-between; align-items: center; padding: 18px 20px; font-family: Archivo, Inter, sans-serif; font-size: 22px; font-weight: 900; text-transform: uppercase; cursor: pointer">{title}{chev}</summary>
      <div style="padding: 0 20px 20px; display: flex; flex-direction: column; gap: 6px">{inner}
      </div>
    </details>'''
    def row(href, name, sub='', thumb=''):
        return f'''
        <a href="{href}" style="display: flex; gap: 14px; align-items: center; padding: 10px 0; text-decoration: none; color: #111111">{thumb}<span style="display: flex; flex-direction: column; gap: 2px"><span style="font-size: 16px; font-weight: 700">{name}</span>{f'<span style="font-size: 13px; color: #5d5d64">{sub}</span>' if sub else ''}</span></a>'''
    def img(src): return f'<span style="width: 56px; height: 56px; flex: none; border-radius: 12px; background: #f5f5f7; display: flex; align-items: center; justify-content: center; overflow: hidden"><img src="{src}" alt="" style="max-width: 90%; max-height: 90%; object-fit: contain"></span>'
    def ico(k): return f'<span style="width: 56px; height: 56px; flex: none; border-radius: 12px; background: #f5f5f7; display: flex; align-items: center; justify-content: center">{chrome.icon_svg(k, 26)}</span>'
    small = lambda h, n: f'<a href="{h}" style="font-size: 15px; font-weight: 600; padding: 8px 0; text-decoration: none">{n}</a>'
    mach = ''.join(row(h, n, f'{s} · {p}', img(i)) for n, s, p, h, i in menu.MACH) + small('Compare.dc.html', 'Compare all machines →')
    acc = ''.join(row(menu.ACCPAGE[k], n, sub, ico(k)) for k, n, sub, items, allx in menu.ACC) + small('Accessories.dc.html', 'All accessories →')
    acc += '<span style="margin-top: 10px; font-size: 12px; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; color: #5d5d64">Shop by machine</span>' + ''.join(small(h, n) for n, h in menu.FITPAGE.items())
    mat = row('Item-acrylic.dc.html', 'Acrylic sheets', '4 finishes · from $29.99', img(ITEMS['acrylic']['img'])) + row('Item-leatherette.dc.html', 'Leatherette sheets', '4 finishes · from $59', img(ITEMS['leatherette']['img'])) + small('Materials.dc.html', 'All materials →') + small('https://www.1laser.com/pages/laser-cutter-engraving-settings-for-different-materials', 'Material settings chart ↗')
    links = ''.join(f'<a href="{h}" style="display: flex; justify-content: space-between; padding: 16px 20px; border-bottom: 1px solid #ededf0; font-size: 17px; font-weight: 700; text-decoration: none">{n}<span aria-hidden="true">→</span></a>' for n, h in [('Support', 'Support.dc.html'), ('Financing', 'Financing.dc.html'), ('Reviews', 'Reviews.dc.html'), ('Questions and answers', 'FAQ.dc.html'), ('About OneLaser', 'About.dc.html')])
    body = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Menu | OneLaser</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800;900&amp;family=Inter:wght@400;500;600;700&amp;display=swap">
<style>
body{{margin:0;background:#ffffff}}
a{{color:#111111}}
details summary::-webkit-details-marker{{display:none}}
details[open] .chev{{transform:rotate(180deg)}}
</style>
</helmet>
<div style="font-family: Inter, system-ui, sans-serif; color: #111111; background: #ffffff; width: 100%; min-height: 100%">
  <div style="display: flex; justify-content: space-between; align-items: center; padding: 14px 10px 14px 20px; border-bottom: 1px solid #e6e6ea">
    <a href="Main.dc.html" aria-label="OneLaser home" style="display: flex"><img src="/_blob/d23fee44bd17d5c7ce5f2bea09344bbd" alt="OneLaser" style="height: 20px; width: auto"></a>
    <a href="Main.dc.html" aria-label="Close menu" style="padding: 10px; display: flex"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#111111" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"></path></svg></a>
  </div>
  <div style="padding: 16px 20px; display: grid; grid-template-columns: 1fr 1fr; gap: 10px">
    <a href="Finder.dc.html" style="display: flex; align-items: center; justify-content: center; gap: 6px; min-height: 48px; border-radius: 999px; background: #111111; color: #ffffff; font-size: 14px; font-weight: 700; text-decoration: none">Help me choose</a>
    <a href="Engineer.dc.html" style="display: flex; align-items: center; justify-content: center; min-height: 48px; border-radius: 999px; background: #D92D0C; color: #ffffff; font-size: 14px; font-weight: 700; text-decoration: none">Talk to an engineer</a>
  </div>
  <div style="border-top: 1px solid #ededf0">{sec('Machines', mach, True)}{sec('Accessories', acc)}{sec('Materials', mat)}
  </div>
  {links}
  <div style="padding: 24px 20px 40px; display: flex; flex-direction: column; gap: 12px; font-size: 15px">
    <a href="tel:+16268004130" style="font-weight: 700; text-decoration: none">Call (626) 800-4130</a>
    <a href="https://www.1laser.com/account/login" target="_blank" rel="noopener" style="font-weight: 600; color: #5d5d64; text-decoration: none">Sign in to your account ↗</a>
  </div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":390,"height":1500}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
    return to_mobile(body, 1500)
