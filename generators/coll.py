import sys
sys.path.insert(0, '/home/claude/design/gen')
from items import ITEMS, CATS, MNAME, MPAGE, money, fits
import chrome, menu
from chrome import H1, H2, WRAP, GREY
from itempage import thumb, CHK, HEAD
ACC = [i for i in ITEMS.values() if i['kind'] == 'accessory']
ORDER = ['rotary', 'fume', 'cooling', 'optics', 'upgrades', 'software']
def price_label(j):
    ps = {v['price'] for g in j['groups'] for v in g['variants']} if j['groups'] else {j['price']}
    return ('From ' if len(ps) > 1 else '') + money(min(ps))
def fitline(j):
    if j['id'] == 'galvo-grip': return '<span style="font-size: 12px; font-weight: 600; color: #7a4b00">For fiber and UV galvo lasers</span>'
    if j['fitLabel'] == 'Best for': return f'<span style="font-size: 12px; font-weight: 600; {GREY}">Best for: {j["fit"].lower()}</span>'
    if j['id'] in ('lightburn', 'training'): return f'<span style="font-size: 12px; font-weight: 600; color: #1d6b2a">✓ All OneLaser machines</span>'
    if j['machines']: return f'<span style="font-size: 12px; font-weight: 600; color: #1d6b2a">✓ Fits {", ".join(MNAME[m] for m in j["machines"])}</span>'
    if 'units only' in j['fit']: return f'<span style="font-size: 12px; font-weight: 600; color: #1d6b2a">✓ {j["fit"]}</span>'
    return f'<span style="font-size: 12px; font-weight: 600; {GREY}">Ask which machines it fits</span>'
def card(j):
    return f'''
        <a href="{j['file']}" style="text-decoration: none; color: #111111; border: 1px solid #ededf0; border-radius: 16px; overflow: hidden; display: flex; flex-direction: column; background: #ffffff">
          <span style="height: 220px; background: #f5f5f7; display: flex; align-items: center; justify-content: center; overflow: hidden">{thumb(j, 64)}</span>
          <span style="padding: 16px 18px 20px; display: flex; flex-direction: column; gap: 6px; flex: 1">
            <span style="font-size: 16px; font-weight: 700">{j['name']}</span>
            <span style="font-size: 13px; line-height: 1.45; {GREY}">{j['tagline']}</span>
            {fitline(j)}
            <span style="margin-top: auto; padding-top: 8px; font-size: 16px; font-weight: 800">{price_label(j)}</span>
          </span>
        </a>'''
def grid(items, cols=4):
    return f'<div style="display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); gap: 20px">{"".join(card(j) for j in items)}\n      </div>'
def chips(items, current):
    out = ''
    for n, h, key in items:
        on = key == current
        st = 'background: #111111; color: #ffffff; border: 1px solid #111111' if on else 'background: #ffffff; color: #111111; border: 1px solid #d4d4da'
        out += f'<a href="{h}"{" aria-current=\"page\"" if on else ""} style="display: inline-flex; align-items: center; min-height: 40px; padding: 0 16px; border-radius: 999px; font-size: 14px; font-weight: 600; text-decoration: none; {st}">{n}</a>'
    return f'<nav aria-label="Categories" style="display: flex; flex-wrap: wrap; gap: 8px">{out}</nav>'
ACC_CHIPS = [('All accessories', 'Accessories.dc.html', 'all')] + [(CATS[c][0], f'Acc-{c}.dc.html', c) for c in ORDER]
FIT_CHIPS = [(MNAME[m], f'Fits-{m}.dc.html', m) for m in ('xrf', 'cobra', 'hydra', 'vertigo')]
def note(html, tone='grey'):
    bg = '#f5f5f7' if tone == 'grey' else '#fff4e0'
    return f'<div style="display: flex; gap: 12px; align-items: flex-start; padding: 16px 20px; border-radius: 14px; background: {bg}; font-size: 14px; line-height: 1.55; color: #3f3f46">{chrome.icon_svg(menu.ICON["alert"], 20, "#c9290b", 1.9)}<span>{html}</span></div>'
HELP = f'''
  <section style="background: #111111; color: #ffffff">
    <div style="{WRAP}; padding-top: 56px; padding-bottom: 56px; display: flex; justify-content: space-between; align-items: center; gap: 32px; flex-wrap: wrap">
      <div style="display: flex; flex-direction: column; gap: 8px; max-width: 640px">
        <h2 style="{H2}; font-size: 28px; color: #ffffff">Not sure what fits your machine?</h2>
        <p style="margin: 0; font-size: 16px; line-height: 1.55; color: #c9c9cf">Tell us your model and what you want to make. An engineer will point you to the parts that fit.</p>
      </div>
      <div style="display: flex; gap: 12px; flex-wrap: wrap">
        <a href="Engineer.dc.html" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 24px; border-radius: 999px; background: #D92D0C; color: #ffffff; font-size: 15px; font-weight: 700; text-decoration: none">Talk to an engineer</a>
        <a href="tel:+16268004130" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 24px; border-radius: 999px; border: 1.5px solid #ffffff; color: #ffffff; font-size: 15px; font-weight: 700; text-decoration: none">Call (626) 800-4130</a>
      </div>
    </div>
  </section>'''
def hero(crumb, eyebrow, title, text, chiprow, extra=''):
    return f'''
  <div style="{WRAP}; padding-top: 22px">{chrome.crumbs(crumb)}</div>
  <section style="{WRAP}; padding-top: 28px; padding-bottom: 32px; display: flex; flex-direction: column; gap: 18px">
    <span style="font-size: 13px; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #c9290b">{eyebrow}</span>
    <h1 style="{H1}; font-size: 56px">{title}</h1>
    <p style="margin: 0; font-size: 18px; line-height: 1.5; {GREY}; max-width: 720px">{text}</p>
    {chiprow}{extra}
  </section>'''
SCRIPT = '''<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1440,"height":__H__}}'>
class Component extends DCLogic {
  renderVals() { return {}; }
}
</script>'''
def pg(title, body, h):
    return chrome.page(title, body, SCRIPT.replace('__H__', str(h)))
NOTES = {
 'rotary': 'Rotaries plug into specific machines. Each product shows the machines its listing names; if yours isn’t listed, <a href="Engineer.dc.html" style="font-weight: 700">ask an engineer</a> first. The PiBurn Galvo Grip is for fiber and UV galvo lasers, not OneLaser CO₂ machines.',
 'fume': 'Can’t vent out a window? A FiltraBox cleans the air indoors. Replacement filters fit one FiltraBox model only, so match the filter to your unit. All FiltraBox products ship from the manufacturer.',
 'cooling': 'Hydra and Cobra use glass CO₂ tubes that need a water chiller. The XRF and VertiGo are air-cooled and don’t. [Is a chiller included with Hydra and Cobra? Team to confirm.]',
 'optics': 'Lenses, mirrors and tubes are machine-specific. Check the “Fits” line on each part. Lenses and mirrors are consumables, so it’s worth keeping a spare.',
}
def acc_cat(c):
    items = [j for j in ACC if j['cat'] == c]
    n, sub, _ = CATS[c]
    body = hero([('Home', 'Main.dc.html'), ('Accessories', 'Accessories.dc.html'), (n, None)], f'Accessories · {len(items)} products', n, sub, chrome_chips(c))
    if c in NOTES: body += f'\n  <div style="{WRAP}; padding-bottom: 28px">{note(NOTES[c])}</div>'
    body += f'\n  <section style="{WRAP}; padding-bottom: 72px">\n      {grid(items)}\n  </section>' + HELP
    rows = -(-len(items) // 4)
    return pg(f'{n} | OneLaser accessories', body, 1700 + 470 * rows)
def chrome_chips(c): return chips(ACC_CHIPS, c)
def acc_all():
    body = hero([('Home', 'Main.dc.html'), ('Accessories', None)], f'Accessories · {len(ACC)} products', 'Accessories', 'Rotaries, fume extraction, cooling, optics, upgrades and software for OneLaser machines.', chrome_chips('all'),
                '\n    <div style="display: flex; gap: 10px; flex-wrap: wrap; align-items: center; margin-top: 6px"><span style="font-size: 14px; font-weight: 700">Shop by machine:</span>' + ''.join(f'<a href="{h}" style="font-size: 14px; font-weight: 600; color: #c9290b; text-decoration: none; margin-right: 10px">{n} →</a>' for n, h, k in FIT_CHIPS) + '</div>')
    secs = ''
    rows = 0
    for c in ORDER:
        items = [j for j in ACC if j['cat'] == c]
        rows += -(-len(items) // 4)
        secs += f'''
  <section id="{c}" style="{WRAP}; padding-bottom: 56px; display: flex; flex-direction: column; gap: 20px">
    <div style="display: flex; justify-content: space-between; align-items: baseline; gap: 16px; border-top: 1px solid #e6e6ea; padding-top: 28px">
      <div style="display: flex; gap: 14px; align-items: center"><span style="width: 44px; height: 44px; border-radius: 999px; background: #f5f5f7; display: flex; align-items: center; justify-content: center">{chrome.icon_svg(CATS[c][2], 22)}</span><div><h2 style="{H2}; font-size: 26px">{CATS[c][0]}</h2><span style="font-size: 14px; {GREY}">{CATS[c][1]}</span></div></div>
      <a href="Acc-{c}.dc.html" style="font-size: 15px; font-weight: 700; text-decoration: none">See {len(items)} →</a>
    </div>
      {grid(items)}
  </section>'''
    return pg('Accessories | OneLaser', body + secs + HELP, 1500 + 470 * rows + 140 * len(ORDER))
def fits_page(m):
    items = fits(m)
    others = '' 
    extra = {'vertigo': ' The VertiGo has its rotary built in, so you won’t need one.', 'xrf': '', 'cobra': '', 'hydra': ''}[m]
    body = hero([('Home', 'Main.dc.html'), ('Accessories', 'Accessories.dc.html'), (f'For {MNAME[m]}', None)], f'Shop by machine · {len(items)} products', f'For your {MNAME[m]}',
                f'Accessories whose product listings name the {MNAME[m]}, plus software and training that work with every OneLaser machine.{extra}', chips(FIT_CHIPS, m))
    body += f'\n  <div style="{WRAP}; padding-bottom: 28px">{note("This list comes from each product’s listing. Some accessories don’t name machines yet, so they aren’t shown here. <a href=\"Engineer.dc.html\" style=\"font-weight: 700\">Ask an engineer</a> if you’re looking for something specific. [Compatibility list: sales to confirm]")}</div>'
    groups = ''
    rows = 0
    for c in ORDER:
        its = [j for j in items if j['cat'] == c]
        if not its: continue
        rows += -(-len(its) // 4)
        groups += f'\n  <section style="{WRAP}; padding-bottom: 48px; display: flex; flex-direction: column; gap: 18px"><h2 style="{H2}; font-size: 22px">{CATS[c][0]}</h2>\n      {grid(its)}\n  </section>'
    return pg(f'Accessories for {MNAME[m]} | OneLaser', body + groups + f'\n  <div style="height: 24px"></div>' + HELP, 1750 + 470 * rows + 90 * rows)
def materials():
    A, L = ITEMS['acrylic'], ITEMS['leatherette']
    def big(it):
        fin = ''.join(f'<li style="display: flex; justify-content: space-between; gap: 12px; padding: 10px 0; border-top: 1px solid #ededf0; font-size: 15px"><span>{g["name"]}</span><span style="font-weight: 700">{price_label({"groups": [g], "price": 0})}</span></li>' for g in it['groups'])
        return f'''
      <a href="{it['file']}" style="text-decoration: none; color: #111111; border: 1px solid #ededf0; border-radius: 20px; overflow: hidden; display: grid; grid-template-columns: 1fr 1fr">
        <img src="{it['img']}" alt="" style="width: 100%; height: 100%; min-height: 380px; object-fit: cover">
        <span style="padding: 28px; display: flex; flex-direction: column; gap: 10px">
          <span style="{H2}; font-size: 28px">{it['name']}</span>
          <span style="font-size: 14px; line-height: 1.5; {GREY}">{it['tagline']}</span>
          <ul style="list-style: none; margin: 8px 0 0; padding: 0">{fin}</ul>
          <span style="margin-top: auto; display: inline-flex; align-self: flex-start; align-items: center; min-height: 46px; padding: 0 22px; border-radius: 999px; background: #111111; color: #ffffff; font-size: 15px; font-weight: 700">Shop {it['name'].lower()}</span>
        </span>
      </a>'''
    tips = [('alert', 'Never laser PVC or vinyl', 'They release chlorine gas that harms you and corrodes the machine. If a sheet isn’t labeled, don’t cut it.'),
            ('grid', 'Start from tested settings', 'The settings chart lists starting speed and power for common materials.'),
            ('optics', 'Run a test card first', 'A small grid of speeds and powers on scrap shows the best result before you cut the real piece.')]
    tip = ''.join(f'<div style="display: flex; flex-direction: column; gap: 10px; padding: 22px; border-radius: 16px; background: #ffffff"><span style="width: 44px; height: 44px; border-radius: 999px; background: #f5f5f7; display: flex; align-items: center; justify-content: center">{chrome.icon_svg(k, 22)}</span><span style="font-size: 16px; font-weight: 700">{t}</span><span style="font-size: 14px; line-height: 1.5; {GREY}">{d}</span></div>' for k, t, d in tips)
    body = hero([('Home', 'Main.dc.html'), ('Materials', None)], 'Materials · laser-ready sheets', 'Materials', 'MakerDepot acrylic and leatherette, cut and engraved on OneLaser machines. Every sheet here is laser-safe.', '')
    body += f'''
  <section style="{WRAP}; padding-bottom: 64px; display: grid; grid-template-columns: 1fr; gap: 24px">{big(A)}{big(L)}
  </section>
  <section style="background: #f5f5f7">
    <div style="{WRAP}; padding-top: 56px; padding-bottom: 56px; display: flex; flex-direction: column; gap: 24px">
      <div style="display: flex; justify-content: space-between; align-items: baseline; gap: 16px; flex-wrap: wrap"><h2 style="{H2}; font-size: 28px">New to lasering materials?</h2><a href="https://www.1laser.com/pages/laser-cutter-engraving-settings-for-different-materials" target="_blank" rel="noopener" style="font-size: 15px; font-weight: 700; text-decoration: none">Material settings chart ↗</a></div>
      <div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px">{tip}</div>
      <a href="Finder.dc.html" style="align-self: flex-start; font-size: 15px; font-weight: 700; color: #c9290b; text-decoration: none">Which machine suits my materials? Help me choose →</a>
    </div>
  </section>''' + HELP
    return pg('Materials | OneLaser', body, 2650)
PAGES = {}
if __name__ == '__main__':
    P = '/home/claude/design/project/'
    for c in ORDER: open(P + f'Acc-{c}.dc.html', 'w').write(acc_cat(c))
    open(P + 'Accessories.dc.html', 'w').write(acc_all())
    for m in ('xrf', 'cobra', 'hydra', 'vertigo'): open(P + f'Fits-{m}.dc.html', 'w').write(fits_page(m))
    open(P + 'Materials.dc.html', 'w').write(materials())
    print('ok')
