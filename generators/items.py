import json, re
CAT = json.load(open('/home/claude/onelaser-shopify/src/data/catalog.json'))['products']
BY = {p['handle']: p for p in CAT}
B = '/_blob/'
IMG = {'piburn-omni-for-onelaser': B+'1cbdfb8733cce81cc126518142c23c85', 'filtrabox-micro': B+'0550b69c968c01b8feb6dd1a18d2decb',
       'onelaser-x-series-riser-base': B+'aa0a034d0d5f34dac8a928e219885192'}
# id, handle, short name, category key, extra machines (from fit text / variant names)
LIST = [
 ('omni', 'piburn-omni-for-onelaser', 'PiBurn OMNI', 'rotary', ['hydra']),
 ('piburn-v', 'piburn-v-for-onelaser', 'PiBurn V', 'rotary', []),
 ('grip', 'piburn-grip-for-onelaser', 'PiBurn Grip', 'rotary', []),
 ('grip-lite', 'piburn-grip-lite-for-onelaser', 'PiBurn Grip Lite', 'rotary', []),
 ('multi-rotary', 'multi-function-rotary-axis-57-motor', 'Multi-Function Rotary Axis', 'rotary', ['hydra']),
 ('galvo-grip', 'piburn-galvo-grip-rotary', 'PiBurn Galvo Grip', 'rotary', []),
 ('fb-micro', 'filtrabox-micro', 'FiltraBox Micro', 'fume', []),
 ('fb-compact', 'filtrabox-compact-x', 'FiltraBox Compact X', 'fume', []),
 ('fb-x2', 'filtrabox-expand-x-2', 'FiltraBox Expand X-2', 'fume', []),
 ('fb-x3', 'filtrabox-expand-x-3', 'FiltraBox Expand X-3', 'fume', []),
 ('flt-micro', 'micro-filtrabox-replacement-filters', 'Micro replacement filters', 'fume', []),
 ('flt-compact', 'compact-x-filtrabox-replacement-filters', 'Compact X replacement filters', 'fume', []),
 ('flt-x2', 'expand-x-2-filtrabox-replacement-filters', 'Expand X-2 replacement filters', 'fume', []),
 ('flt-x3', 'expand-x-3-filtrabox-replacement-filters', 'Expand X-3 replacement filters', 'fume', []),
 ('ol-chiller', 'onelaser-industrial-chiller-for-hydra-laser-engraver', 'OneLaser Industrial Chiller', 'cooling', ['hydra']),
 ('cw5200', 'cw-5200-industrial-water-chiller', 'CW-5200 Industrial Chiller', 'cooling', []),
 ('focal-lens', '2-inch-focal-lens-laser-engraver', 'Focal lens (20 mm ZnSe)', 'optics', ['hydra']),
 ('hydra-lens-tube', 'hydra-focal-lens-tube', 'Hydra focal lens tube', 'optics', ['hydra']),
 ('expander', '3x-laser-beam-expander', '3X beam expander', 'optics', []),
 ('combiner', '25mm-co2-laser-beam-combiner-lens', '25 mm beam combiner lens', 'optics', []),
 ('mirror-kit', 'mirror-mounting-bracket-replacement-kit', 'Mirror and bracket kit', 'optics', ['hydra']),
 ('magswitch', 'magswitch-lens-holder-replacement-kit', 'MagSwitch lens holder kit', 'optics', []),
 ('rf-tube', 'co2-rf-metal-laser-tube', 'CO₂ RF metal laser tube (XRF)', 'optics', []),
 ('glass-tube', 'co2-glass-laser-tube', 'CO₂ glass laser tube (Hydra)', 'optics', []),
 ('air-assist', 'air-assist-for-laser-engraver-cutter', 'Air Assist Control', 'upgrades', []),
 ('conveyor', 'onelaser-automatic-conveyor-feeder', 'Automatic conveyor feeder', 'upgrades', []),
 ('riser', 'onelaser-x-series-riser-base', 'X Series riser base', 'upgrades', []),
 ('lightburn', 'lightburn-software-pro-license-key', 'LightBurn Pro license', 'software', ['xrf', 'cobra', 'hydra', 'vertigo']),
 ('training', 'engineer-1-on-1-training-support', '1-on-1 engineer training', 'software', ['xrf', 'cobra', 'hydra', 'vertigo']),
]
CATS = {
 'rotary': ('Rotary', 'Engrave tumblers, pens, bottles and other round items.', 'rotary'),
 'fume': ('Fume extraction', 'Filter smoke and odor when you cannot vent outside.', 'fume'),
 'cooling': ('Cooling', 'Water chillers for glass-tube CO₂ machines.', 'chiller'),
 'optics': ('Optics and parts', 'Lenses, mirrors and replacement laser tubes.', 'optics'),
 'upgrades': ('Upgrades', 'Add capacity and convenience to the machine you have.', 'upgrade'),
 'software': ('Software and training', 'Design software and hands-on setup help.', 'software'),
}
LEAD = {
 'grip-lite': 'Ships in about 2–3 weeks.', 'piburn-v': 'Ships with a 1–3 week lead time.', 'grip': 'Ships in about 1–3 business days.',
}
for k in ('fb-micro', 'fb-compact', 'fb-x2', 'fb-x3'): LEAD[k] = 'Drop-shipped from the manufacturer. Typical lead time 3–5 weeks.'
for k in ('flt-micro', 'flt-compact', 'flt-x2', 'flt-x3'): LEAD[k] = 'Drop-shipped from the manufacturer. Typical lead time 1–3 weeks.'
for k in ('lightburn',): LEAD[k] = 'License key delivered digitally. [Delivery time: team to confirm]'
for k in ('training',): LEAD[k] = 'A 1-hour live video session, booked after purchase.'
MACH_OF = {'xrf': 'xrf', 'xt': 'xrf', 'cobra': 'cobra', 'hydra-gen2': 'hydra', 'vertigo': 'vertigo'}
MNAME = {'xrf': 'XRF Series', 'cobra': 'Cobra Series', 'hydra': 'Hydra Gen2', 'vertigo': 'VertiGo'}
MPAGE = {'xrf': 'Product-XRF.dc.html', 'cobra': 'Product-Cobra10.dc.html', 'hydra': 'Product-Hydra9.dc.html', 'vertigo': 'Product-VertiGo.dc.html'}

def clean(t):
    t = re.sub(r'[\U0001F300-\U0001FAFF☀-➿⬀-⯿️]', '', t or '')
    t = re.sub(r'(Important Note on Fulfillment Time[^.]*\.)|(Available now!\s*\([^)]*\))|Notes?:|Base Boost™ \(Riser Base\)', '', t)
    t = re.sub(r'\s+', ' ', t).strip()
    return t
def about(t, n=330):
    t = clean(t); out = ''
    for sent in re.split(r'(?<=[.!?])\s+', t):
        if len(out) + len(sent) > n and out: break
        out += (' ' if out else '') + sent
    return out
def money(x):
    s = f'{x:,.2f}'
    return '$' + (s[:-3] if s.endswith('.00') else s)

ITEMS = {}
for iid, h, name, cat, extra in LIST:
    p = BY[h]
    ms = []
    for m in p.get('machines') or []:
        mm = MACH_OF.get(m)
        if mm and mm not in ms: ms.append(mm)
    for m in extra:
        if m not in ms: ms.append(m)
    vs = [(v.get('title') or '', v.get('price')) for v in p['variants']]
    opt = p.get('optionName') or ''
    if opt == 'Filter Options': opt = 'Filter'
    groups = [{'name': '', 'variants': [{'name': t, 'price': pr} for t, pr in vs]}] if len(vs) > 1 else []
    fit = p.get('fit') or ''
    if iid in ('lightburn', 'training'): fit = 'All OneLaser machines'
    if iid == 'galvo-grip': fit = 'Fiber and UV galvo lasers, not OneLaser CO₂ machines'
    ITEMS[iid] = dict(id=iid, file=f'Item-{iid}.dc.html', name=name, cat=cat, price=p['price'], was=p.get('compareAt'),
                      tagline=clean(p.get('tagline') or '')[:110] if iid != 'lightburn' else 'The full LightBurn license: design, layout and control for your laser, on Windows and macOS.',
                      about=about(p.get('description')), fit=fit, machines=ms, img=IMG.get(h), icon=CATS[cat][2],
                      optLabel=opt, groupLabel='', groups=groups, lead=LEAD.get(iid, '[Ship time: team to confirm]'),
                      source=p['sourceUrl'], kind='accessory')
# Materials: one product per material family, finishes as the first option
def matitem(iid, name, cat, handles, finishes, img, sub):
    gs = []
    for h, f in zip(handles, finishes):
        p = BY[h]
        gs.append({'name': f, 'variants': [{'name': v.get('title'), 'price': v.get('price')} for v in p['variants']], 'about': about(p.get('description'), 260)})
    lo = min(v['price'] for g in gs for v in g['variants'])
    return dict(id=iid, file=f'Item-{iid}.dc.html', name=name, cat=cat, price=lo, was=None, tagline=sub, about=gs[0]['about'], fit='All OneLaser CO₂ machines',
                machines=['xrf', 'cobra', 'hydra', 'vertigo'], img=img, icon='grid', optLabel='Color', groupLabel='Finish', groups=gs,
                lead='[Ship time: team to confirm]', source=BY[handles[0]]['sourceUrl'], kind='material')
ITEMS['acrylic'] = matitem('acrylic', 'Acrylic sheets', 'materials',
    ['1-8-translucent-acrylic-sheets-12-12-4-pack-for-laser-engraving-cutting', '1-8-frosted-matte-acrylic-sheets-12-12-4-pack-for-laser-engraving-cutting', '1-8-mirror-acrylic-sheets-12-12-4-pack-for-laser-engraving-cutting', '1-8-glitter-acrylic-sheets-12-12-4-pack-for-laser-engraving-cutting'],
    ['Translucent', 'Frosted matte', 'Mirror', 'Glitter'], B+'7e3b26b80af609d4da4ec179f42a50f3', 'MakerDepot cast acrylic · 1/8 in thick · 12 × 12 in · pack of 4')
ITEMS['leatherette'] = matitem('leatherette', 'Leatherette sheets', 'materials',
    ['makerdepot-1-0mm-no-foam-leatherette-sheets-12-20-5-pack-for-laser-engraving-cutting', 'makerdepot-1-5mm-heritage-leatherette-sheets-12-20-5-pack-for-laser-engraving-cutting', 'makerdepot-carbon-fiber-leatherette-sheets-12-20-5-pack-for-laser-engraving-cutting', 'makerdepot-metallic-texture-leatherette-sheets-12-20-5-pack-for-laser-engraving-cutting'],
    ['1.0 mm no-foam', '1.5 mm heritage', 'Carbon fiber', 'Metallic texture'], B+'39b653f4d779bd337f5867a6a720421e', 'MakerDepot leatherette · heat-activated adhesive · 12 × 20 in · pack of 5')
ITEMS['acrylic']['lead'] = ITEMS['leatherette']['lead'] = '[Ship time: team to confirm]'

ITEMS['ol-chiller']['about'] = 'Cooling for one 150W or two 100W CO₂ glass laser tubes, with 1400W of cooling capacity and intelligent temperature control.'
for k in ('fb-micro', 'fb-compact', 'fb-x2', 'fb-x3'):
    ITEMS[k]['fitLabel'] = 'Best for'
    ITEMS[k]['fit'] = ITEMS[k]['fit'].replace(' applications', ' work').capitalize()
for k in ('flt-micro', 'flt-compact', 'flt-x2', 'flt-x3'):
    ITEMS[k]['fit'] = ITEMS[k]['fit'] + ' units only'
ITEMS['riser']['about'] = 'Raises your X Series machine for more vertical room, so you can engrave 40 oz tumblers and other tall items. It also adds straight-through pass-through access, up to 160 mm, for longer pieces.'
for i in ITEMS.values(): i.setdefault('fitLabel', 'Fits')
def fits(m):
    return [i for i in ITEMS.values() if i['kind'] == 'accessory' and m in i['machines']]
if __name__ == '__main__':
    for i in ITEMS.values(): print(i['id'], i['machines'], money(i['price']), i['fit'][:40], '|', i['about'][:90])
    for m in MNAME: print(m, [i['id'] for i in fits(m)])
