def C(x, y, r): return f'M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0'
B = '/_blob/'
CSS = ('.mm{display:none;position:absolute;left:0;right:0;top:100%;z-index:50}'
       '.mm-wrap:hover .mm,.mm-wrap:focus-within .mm,.mm.mm-open{display:block}'
       '.mm-wrap:hover .mm-chev,.mm-wrap:focus-within .mm-chev{transform:rotate(180deg)}'
       '.mm a.mm-tile:hover,.mm a.mm-row:hover{background:#f5f5f7}.mm a.mm-item:hover span:first-child{text-decoration:underline}'
       '.mx .pv{position:absolute;top:0;right:0;width:350px;opacity:0;transform:translateY(6px);transition:opacity .18s ease,transform .18s ease;pointer-events:none}'
       '.mx a.mx-l:hover,.mx a.mx-l:focus-visible{color:#c9290b!important}'
       '.mx a.mx-l:hover+.pv,.mx a.mx-l:focus-visible+.pv{opacity:1;transform:none}')
ICON = {
  'rotary': 'M6 5h12a2.5 4 0 0 1 0 8H6a2.5 4 0 0 1 0-8zM18 5a2.5 4 0 0 0 0 8' + C(7, 18, 2) + C(17, 18, 2),
  'fume': 'M5 3.5h14a1.5 1.5 0 0 1 1.5 1.5v14a1.5 1.5 0 0 1-1.5 1.5H5A1.5 1.5 0 0 1 3.5 19V5A1.5 1.5 0 0 1 5 3.5z' + C(12, 12, 4.5) + C(12, 12, 1),
  'chiller': 'M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11zM9.5 15h5M12 12.5v5',
  'optics': C(12, 12, 9) + C(12, 12, 5) + 'M9.6 9.8a3 3 0 0 1 2.4-1.2',
  'upgrade': 'M12 19V5M6 11l6-6 6 6M5 21h14',
  'software': 'M3.5 4.5h17a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1h-17a1 1 0 0 1-1-1v-10a1 1 0 0 1 1-1zM9 20.5h6M12 16.5v4',
  'alert': 'M10.3 3.9 1.8 18a2 2 0 0 0 1.7 3h17a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0zM12 9v4M12 17h.01',
  'grid': 'M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z',
}
MACH = [
  ('XRF Series', 'Desktop RF · air-cooled', 'From $4,499', 'Product-XRF.dc.html', B+'5be666997ed26b6bbe5fc6cf30966de3'),
  ('Cobra Series', 'Big-bed CO₂ cutting on a budget', 'From $3,999', 'Product-Cobra10.dc.html', B+'86625a2389f55d71d48eaf2de4be5769'),
  ('Hydra Gen2', 'Production · fast cut and engrave', 'From $7,999', 'Product-Hydra9.dc.html', B+'0b2a76c9d5cdb1442b31e2bd54d82503'),
  ('VertiGo', 'Tumblers, cups and bottles', '$4,999', 'Product-VertiGo.dc.html', B+'c287efd86bc52263f81ed59a0408461f'),
]
ACC = [
  ('rotary', 'Rotary', 'Engrave tumblers, pens and bottles', [('PiBurn OMNI', '$1,979'), ('PiBurn V', '$1,049'), ('Multi-Function Rotary Axis', '$399')], 'All rotaries'),
  ('fume', 'Fume extraction', 'Filter smoke when you cannot vent outside', [('FiltraBox Micro', '$1,995'), ('FiltraBox Compact X', '$3,875'), ('Replacement filters', 'From $125')], 'All fume extractors'),
  ('chiller', 'Cooling', 'Water chillers for glass-tube machines', [('OneLaser Chiller (Hydra and Cobra)', '$699'), ('CW-5200 Industrial Chiller', '$559')], 'All chillers'),
  ('optics', 'Optics and parts', 'Lenses, mirrors and replacement tubes', [('Focal lens', '$49'), ('3X beam expander', '$128'), ('Mirror and bracket kit', '$39')], 'All optics and parts'),
  ('upgrade', 'Upgrades', 'Add capacity to the machine you have', [('Air Assist Control', '$299'), ('XRF conveyor feeder', '$999'), ('X Series riser base', '$599')], 'All upgrades'),
  ('software', 'Software and training', 'Design software and setup help', [('LightBurn Pro license', '$199'), ('1-on-1 engineer training', '$79.99')], 'All software and training'),
]
MAT = [
  ('Acrylic sheets', '1/8 in thick · 12 × 12 in · pack of 4', B+'7e3b26b80af609d4da4ec179f42a50f3', [('Translucent', '$29.99'), ('Frosted matte', '$35.99'), ('Mirror', '$35.99'), ('Glitter', '$39.99')]),
  ('Leatherette sheets', 'Heat-activated adhesive · 12 × 20 in · pack of 5', B+'39b653f4d779bd337f5867a6a720421e', [('1.0 mm no-foam', '$59'), ('1.5 mm heritage', '$64.90'), ('Carbon fiber', '$64.90'), ('Metallic texture', '$64.90')]),
]

def head(label, href):
    return (f'<a href="{href}" aria-haspopup="true" style="text-decoration: none; display: inline-flex; align-items: center; gap: 6px">{label}'
            '<svg class="mm-chev" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="transition: transform .15s"><path d="m6 9 6 6 6-6"></path></svg></a>')

def panel(hole, body, footer):
    cls = 'mm' + (' ' + hole if hole else '')
    return (f'\n          <div class="{cls}" style="background: #ffffff; border-top: 1px solid #e6e6ea; border-bottom: 1px solid #e6e6ea; box-shadow: 0 16px 32px rgba(0,0,0,.10); font-weight: 400">'
            f'\n            <div style="max-width: 1280px; margin: 0 auto; padding: {'24px' if footer else '36px'} clamp(20px, 4vw, 40px) {'20px' if footer else '44px'}">{body}\n            </div>'
            + (f'\n            <div style="border-top: 1px solid #ededf0">\n              <div style="max-width: 1280px; margin: 0 auto; padding: 14px clamp(20px, 4vw, 40px) 16px; display: flex; gap: 28px; flex-wrap: wrap; font-size: 14px; font-weight: 700">{footer}\n              </div>\n            </div>' if footer else '') + '\n          </div>')

def wrap(label, href, pnl):
    return f'<div class="mm-wrap" style="align-self: stretch; display: flex; align-items: center">\n          {head(label, href)}{pnl}\n        </div>'

def icon(k, size=20, box=40):
    return f'<span style="width: {box}px; height: {box}px; flex: none; border-radius: 999px; background: #f5f5f7; display: flex; align-items: center; justify-content: center"><svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="#E7310E" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{ICON[k]}"></path></svg></span>'

def machines(href, hole):
    tiles = ''.join(f'''
                <a class="mm-tile" href="{h}" style="text-decoration: none; color: #111111; border-radius: 14px; padding: 14px; display: flex; flex-direction: column; gap: 10px">
                  <span style="height: 130px; border-radius: 12px; background: #f5f5f7; display: flex; align-items: center; justify-content: center; padding: 12px; box-sizing: border-box"><img src="{img}" alt="" style="max-width: 100%; max-height: 100%; object-fit: contain"></span>
                  <span style="font-size: 16px; font-weight: 700">{n}</span>
                  <span style="font-size: 13px; color: #5d5d64; line-height: 1.35; margin-top: -6px">{s}</span>
                  <span style="font-size: 14px; font-weight: 600">{p}</span>
                </a>''' for n, s, p, h, img in MACH)
    body = f'\n              <div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 8px">{tiles}\n              </div>'
    foot = '\n                <a href="Compare.dc.html" style="text-decoration: none; padding: 0 14px">Compare all machines →</a>\n                <a href="Finder.dc.html" style="text-decoration: none">Not sure? Help me choose →</a>'
    return wrap('Machines', href, panel(hole, body, foot))

ACCPAGE = {'rotary': 'Acc-rotary.dc.html', 'fume': 'Acc-fume.dc.html', 'chiller': 'Acc-cooling.dc.html', 'optics': 'Acc-optics.dc.html', 'upgrade': 'Acc-upgrades.dc.html', 'software': 'Acc-software.dc.html'}
FITPAGE = {'XRF Series': 'Fits-xrf.dc.html', 'Cobra Series': 'Fits-cobra.dc.html', 'Hydra Gen2': 'Fits-hydra.dc.html', 'VertiGo': 'Fits-vertigo.dc.html'}
PIMG = {'rotary': B+'1cbdfb8733cce81cc126518142c23c85', 'fume': B+'0550b69c968c01b8feb6dd1a18d2decb', 'upgrade': B+'aa0a034d0d5f34dac8a928e219885192'}
APICK = {'rotary': 'Top pick: PiBurn OMNI · $1,979', 'fume': 'Top pick: FiltraBox Micro · $1,995', 'chiller': 'Top pick: OneLaser Chiller · $699',
         'optics': 'Lenses from $49 · mirror kits from $39', 'upgrade': 'Top pick: X Series riser base · $599', 'software': 'LightBurn Pro license · $199'}

def pv(title, sub, line, img=None, k=None, fit='cover'):
    if img:
        pad = 'padding: 18px; box-sizing: border-box; ' if fit == 'contain' else ''
        pic = f'<img src="{img}" alt="" style="{pad}width: 100%; height: 100%; object-fit: {fit}">'
    else:
        pic = f'<svg width="72" height="72" viewBox="0 0 24 24" fill="none" stroke="#E7310E" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{ICON[k]}"></path></svg>'
    return (f'\n                  <div class="pv" aria-hidden="true">'
            f'<div style="height: 220px; border-radius: 16px; overflow: hidden; background: #f5f5f7; display: flex; align-items: center; justify-content: center">{pic}</div>'
            f'<div style="margin-top: 14px; font-size: 15px; font-weight: 700; color: #111111">{title}</div>'
            f'<div style="margin-top: 3px; font-size: 13px; color: #5d5d64; line-height: 1.4">{sub}</div>'
            f'<div style="margin-top: 8px; font-size: 13px; font-weight: 600; color: #111111">{line}</div></div>')

def col(heading, inner, w):
    return (f'\n                <div style="flex: none; width: {w}px; display: flex; flex-direction: column; gap: 4px">'
            f'\n                  <span style="font-size: 12px; color: #5d5d64; margin-bottom: 8px">{heading}</span>{inner}\n                </div>')

def big(label, href, prev=''):
    return f'\n                  <a class="mx-l" href="{href}" style="text-decoration: none; color: #111111; font-size: 22px; font-weight: 700; letter-spacing: -0.015em; line-height: 1.2; padding: 5px 0">{label}</a>{prev}'

def small(label, href, prev='', bold=True):
    return f'\n                  <a class="mx-l" href="{href}" style="text-decoration: none; color: #111111; font-size: 14px; font-weight: {600 if bold else 400}; line-height: 1.35; padding: 5px 0">{label}</a>{prev}'

def flyout(cols):
    return f'\n              <div class="mx" style="position: relative; min-height: 300px; display: flex; gap: 36px; padding-right: 390px">{cols}\n              </div>'

def accessories(hole):
    c1 = ''.join(big(n, ACCPAGE[k], pv(n, sub, APICK[k], PIMG.get(k), k)) for k, n, sub, items, allx in ACC)
    c1 += small('All accessories →', 'Accessories.dc.html')
    c2 = ''.join(small(n, FITPAGE[n], pv('Accessories for ' + n, 'Filtered to the parts that fit the ' + n + '.', 'Rotaries · fume extraction · upgrades', img, fit='contain')) for n, s, p, h, img in MACH)
    c3 = (small('Will it fit my machine?', 'Engineer.dc.html') + small('Talk to an engineer', 'Engineer.dc.html')
          + small('Setup guides and videos', 'Support.dc.html') + small('Warranty and returns', 'Warranty.dc.html'))
    body = flyout(col('Shop accessories', c1, 300) + col('Shop by machine', c2, 180) + col('Help', c3, 200))
    return wrap('Accessories', 'Accessories.dc.html', panel(hole, body, ''))

def materials(hole):
    (an, asub, aimg, aitems), (ln, lsub, limg, litems) = MAT
    c1 = big(an, 'Item-acrylic.dc.html', pv(an, asub, '4 finishes · from $29.99', aimg)) + big(ln, 'Item-leatherette.dc.html', pv(ln, lsub, '4 finishes · from $59', limg))
    c1 += small('All materials →', 'Materials.dc.html')
    c1 += ('\n                  <div style="margin-top: 18px; display: flex; gap: 10px; align-items: flex-start; max-width: 270px">'
           f'<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#E7310E" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex: none; margin-top: 1px"><path d="{ICON["alert"]}"></path></svg>'
           '<span style="font-size: 12px; line-height: 1.5; color: #3f3f46"><b style="color: #111111">Never laser PVC or vinyl.</b> They release chlorine gas that harms you and the machine.</span></div>')
    c2 = ''.join(small(f, 'Item-acrylic.dc.html', pv(f + ' acrylic', asub, p, aimg), bold=False) for f, p in aitems)
    c3 = ''.join(small(f, 'Item-leatherette.dc.html', pv(f + ' leatherette', lsub, p, limg), bold=False) for f, p in litems)
    c4 = small('Material settings chart ↗', 'https://www.1laser.com/pages/laser-cutter-engraving-settings-for-different-materials') + small('Which machine suits my materials?', 'Finder.dc.html') + small('Ask an engineer', 'Engineer.dc.html')
    body = flyout(col('Shop materials', c1, 260) + col('Acrylic finishes', c2, 120) + col('Leatherette finishes', c3, 150) + col('Help', c4, 170))
    return wrap('Materials', 'Materials.dc.html', panel(hole, body, ''))

def nav_block(mhref, holes=('', '', '')):
    return machines(mhref, holes[0]) + '\n        ' + accessories(holes[1]) + '\n        ' + materials(holes[2])
