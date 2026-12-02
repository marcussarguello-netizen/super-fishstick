B = lambda i: '/_blob/' + i
IMG = dict(xrf=B('5be666997ed26b6bbe5fc6cf30966de3'), xrfS=B('eb34d5edcc7d72a78f8518fd101851ca'),
  cobra8=B('86625a2389f55d71d48eaf2de4be5769'), cobra10=B('95551831ddeb4e6f9de7713e0dc5c9b4'), cobra14=B('3a832d6b2e8a3ae3c755aa1aa0a11f37'), cobraS=B('9f625dc95b9cfd49c4babe1804c93489'),
  hydra7=B('e7a31a8c3ff7e371a3862aafb14adc30'), hydra9=B('0b2a76c9d5cdb1442b31e2bd54d82503'), hydra13=B('783d9d6883279d14a7f347bcd03b5c2e'), hydra16=B('2540af737902d86af04cb92dc5f6e544'), hydraS=B('1276c09dbb5e67256e42cd502f73a1dd'),
  vertigo=B('c287efd86bc52263f81ed59a0408461f'), vertigoS=B('fee6215b5486b9a9b0c940fe5cfb21d4'))
FILE = dict(xrf='Product-XRF.dc.html', cobra8='Product-Cobra8.dc.html', cobra10='Product-Cobra10.dc.html', cobra14='Product-Cobra14.dc.html',
  hydra7='Product-Hydra7.dc.html', hydra9='Product-Hydra9.dc.html', hydra13='Product-Hydra13.dc.html', hydra16='Product-Hydra16.dc.html', vertigo='Product-VertiGo.dc.html')

W = {
 'x': ('3/2/1-year limited warranty', '3 yr mechanical, 2 yr electrical, 1 yr optical and power-source parts.', '3 yr mechanical · 2 yr electrical · 1 yr optical and power-source parts'),
 'cobra': ('1-year limited warranty', '1 yr mechanical and electrical. Optical lenses are not covered.', '1 yr mechanical and electrical · optical lenses not covered'),
 'vertigo': ('VertiGo limited warranty', '1 yr mechanical and electrical, 6 months laser source, 1 month lens and mirror.', '1 yr mechanical and electrical · 6 months laser source · 1 month lens and mirror'),
}
RETURNS = '30 days; 25% restocking fee unless defective; shipping isn’t refunded'

VID = {
 'xrf': {'feat': ['OneLaser XRF Overview | The Best Budget Friendly Desktop RF Laser', 'ESENTL LASERHYDE', 'indie'],
   'list': [['Hobby Laser vs. OneLaser XRF: Does Speed Actually Matter?', 'OneLaser', 'brand'], ['Behind The Maker Ep. 001 | Holly Whiteside', 'OneLaser', 'story'],
            ['I Was Wrong About the One Laser X Desktop Laser', 'Make or Break Shop', 'indie'], ['Pro Desktop Laser at a Budget Price - OneLaser X Series Review', 'Make or Break Shop', 'indie']], 'more': 'XRF'},
 'hydra': {'feat': ['The Machine Behind His Best-Selling Maps', 'Hydra 16 testimonial · OneLaser', 'story'],
   'list': [['Is the OneLaser Hydra 13 Worth It? A Pottery Owner’s Honest Review', 'OneLaser', 'story'], ['Year review ONELaser Hydra 9', 'Ash&Ember Woodshop', 'indie'],
            ['Should You Get an Industrial Size Laser?', 'Make or Break Shop', 'indie'], ['Onelaser Hydra 9 | Ultimate Setup Guide', 'Rise N Grind Workshop', 'setup']], 'more': 'Hydra'},
 'cobra': {'feat': ['Perfecting Leatherette Hat Patches with the OneLaser Cobra 10 & XRF RF Tube', 'ESENTL LASERHYDE', 'indie'],
   'list': [['I Spent 10 Years Evaluating Lasers—Here’s Why I Chose the Cobra', 'OneLaser', 'story'], ['Meet the COBRA™: Official Product Tour & Launch Announcement', 'OneLaser', 'brand']], 'more': 'Cobra'},
 'vertigo': {'feat': ['Vertigo is the World’s BEST Tumbler Machine', 'LensDigital', 'indie'],
   'list': [['If You Sell Tumblers, Buy This Laser', 'Make or Break Shop', 'indie']], 'more': 'VertiGo'},
}
TP = [5, 5, 4]
REV = {
 'xrf': {'intro': 'What XRF owners say on Trustpilot.', 'items': [
    {'stars': 5, 'text': '“Everything related to my XRF has been great … fit and finish are excellent, easy to work with and results have been excellent.”', 'who': 'Steve Griggs · XRF owner · Trustpilot, Jul 2026'},
    {'stars': 5, 'text': '“It arrived as scheduled with only minor issues that were quickly resolved. … No company is perfect but it’s obvious this company is working hard …”', 'who': 'Robert Parkhill · XRF owner · Trustpilot, Aug 2026'},
    {'stars': 4, 'text': '“I like having the RF tube because I’m able to run the laser at higher power and not having any water cooling.”', 'who': 'David F · XRF owner · Trustpilot, May 2026'}]},
 'hydra': {'intro': 'Hydra Gen2 is new, so it has no reviews yet. Here is what owners say about OneLaser and the previous-generation Hydra.', 'items': [
    {'stars': 0, 'text': '“Finally got to use my glass tube (100w) in my Hydra 9 today! Man what a difference it makes when cutting!”', 'who': 'Chris Vaughn · Hydra 9 (previous generation) · store review, May 2025'},
    {'stars': 0, 'text': '“Needed a laser that could keep up with my growing business, and this one delivers. The airflow control makes a huge difference, no more annoying burn marks.”', 'who': 'Emily R. · Hydra 16 (previous generation) · store review, Mar 2025'}]},
 'new': {'intro': '{name} has no reviews yet. Here is what an owner says about OneLaser support.', 'items': [
    {'stars': 5, 'text': '“Tech support is not only here in America but the team is dedicated and passionate and it shows! Tech support either picks up and answers, or calls me right back, typically within an hour.”', 'who': 'Jason Olsen · XRF owner · Trustpilot, May 2026'}]},
}
CMP = {
 'cobra': {'title': 'Compare Cobra sizes', 'cols': ['cobra8', 'cobra10', 'cobra14'], 'rows': [
    ['Laser', ['90W glass CO₂', '100W glass CO₂', '130W glass CO₂']], ['Work area', ['31.5 × 19.7 in', '39.4 × 23.6 in', '55.1 × 35.4 in']],
    ['Price', ['$3,999', '$4,999', '$6,999']], ['Best for', ['Growing workshops cutting wood, acrylic and leather', 'Sign shops balancing size with throughput', 'Large-format work and higher-power cutting']]]},
 'hydra': {'title': 'Compare Hydra Gen2 sizes', 'cols': ['hydra7', 'hydra9', 'hydra13', 'hydra16'], 'rows': [
    ['Work area', ['27.6 × 19.7 in', '35.4 × 23.6 in', '51.2 × 35.4 in', '63 × 39.4 in']], ['Pro (70W RF)', ['$7,999', '$9,999', '$11,999', '$12,999']],
    ['Hybrid (38W RF + glass)', ['Not offered', '$10,999 · 100W glass', '$12,999 · 130W glass', '$13,999 · 150W glass']],
    ['Best for', ['High-volume engraving where RF detail comes first', 'Moving between fine engraving and cutting', 'Established shops with larger work', 'High-output teams needing maximum capacity']]]},
 'rf': {'title': 'Compare RF machines', 'cols': ['xrf', 'vertigo', 'hydra7'], 'rows': [
    ['Laser', ['38W RF', '38W RF', '70W RF']], ['Works on', ['Flat pieces up to 23.6 × 11.8 in', 'Round items Ø 16–230 mm', 'Flat pieces up to 27.6 × 19.7 in']],
    ['Max speed', ['1,200 mm/s', '800 mm/s', '2,000 mm/s']], ['Price', ['$4,499', '$4,999', '$7,999']],
    ['Best for', ['Personalized goods, photo engraving, compact shops', 'Tumblers, cups, bottles and repeat drinkware jobs', 'High-volume engraving where RF detail comes first']]]},
}
HL = {
 'xrf': [['fan', 'Air-cooled RF tube', 'No water chiller to fill or maintain, and fine detail stays sharp.'], ['wind', 'Smart Air Assist', 'Sets the right air pressure for each mode automatically.'], ['grow', 'Room to grow', 'Add the riser base, a conveyor feeder or a rotary as your work grows.']],
 'cobra': [['crosshair', 'Autofocus and red-dot positioning', 'Set focus and line up each job without guesswork.'], ['door', 'Through-feed doors', 'Feed longer material through the machine.'], ['screen', 'Touch-screen control and camera', 'A GT5c full touch-screen panel and a higher-precision camera.']],
 'hydra': [['fan', 'Chiller-free RF power', 'The air-cooled 70W RF tube needs no water chiller: no leaks, no condensation, less upkeep.'], ['camera', 'Full-frame top camera', 'Camera-assisted positioning lets you place artwork on the material you can see.'], ['power', 'Picks up after a power cut', 'Auto resume continues the job after a power loss, so a batch is not wasted.']],
 'vertigo': [['cup', 'Vertical, rotary built in', 'Tumblers stand upright, so there is no separate rotary to set up.'], ['crosshair', 'Autofocus and red dot', 'Focus and alignment without guesswork.'], ['clock', 'Ready in 15 minutes', 'One-touch setup gets you from the box to your first job fast.']],
}
HYDRA_EXTRA = [['Camera', 'Full-frame top camera'], ['Connectivity', 'Wi-Fi, USB, Ethernet'], ['Software', 'LightBurn, RDWorks, MakerBoost AI'], ['Safety', 'Class 1 enclosed operation']]

def cfg(id, name, price, was, note, laser, cooling, spec, chiller=False):
    return dict(id=id, name=name, price=price, was=was, note=note, laser=laser, cooling=cooling, spec=spec, chiller=chiller)

def hydra(n, area, areaSpec, glass, pro, hyb, was, best):
    return dict(name=f'Hydra {n} Gen2', fam='hydra', famName='Hydra Gen2', img=IMG[f'hydra{n}'], scene=IMG['hydraS'], area=area, areaSpec=areaSpec,
      speed='2,000 mm/s', accel='4G', dpi='2,000 DPI', acc='≤ 0.01 mm', best=best, ship='freight', w='x', cmp='hydra', vid='hydra', rev='hydra', hl='hydra',
      configs=[cfg('pro', 'Pro · 70W RF', pro, was, 'Air-cooled RF tube for fine detail and fast engraving. No water chiller needed.', '70W RF', 'air', '70W RF CO₂, air-cooled'),
               cfg('hybrid', f'Hybrid · 38W RF + {glass}W glass', hyb, None, f'Adds a {glass}W glass CO₂ tube for faster cutting of thicker material. Needs a water chiller.', f'38W RF + {glass}W glass', 'water', f'38W RF CO₂ + {glass}W glass CO₂', True)],
      models=['hydra7', 'hydra9', 'hydra13', 'hydra16'])

def cobra(n, w, area, areaSpec, price, was, best):
    return dict(name=f'Cobra {n}', fam='cobra', famName='Cobra Series', img=IMG[f'cobra{n}'], scene=IMG['cobraS'], area=area, areaSpec=areaSpec,
      speed='1,200 mm/s', accel='2G', dpi='1,000 DPI', acc='± 0.02 mm', best=best, ship='freight', w='cobra', cmp='cobra', vid='cobra', rev='new', hl='cobra',
      configs=[cfg('std', f'{w}W glass CO₂', price, was, '', f'{w}W glass CO₂', 'water', f'{w}W glass CO₂; 2W / 3W / 5W IR module optional', True)],
      models=['cobra8', 'cobra10', 'cobra14'])

P = {
 'xrf': dict(name='XRF 38W', fam='xrf', famName='XRF Series', img=IMG['xrf'], scene=IMG['xrfS'], area='23.6 × 11.8 in', areaSpec='23.6 × 11.8 in',
   speed='1,200 mm/s', accel='True 3G', dpi='2,000 DPI', acc='≤ 0.01 mm', best='Personalized goods and photo engraving', ship='free', w='x', cmp='rf', vid='xrf', rev='xrf', hl='xrf',
   configs=[cfg('solo', 'XRF', 4499, 5499, 'The desktop machine on its own.', '38W RF', 'air', '38W RF CO₂, air-cooled · 0.07 mm laser spot'),
            cfg('riser', 'XRF + Riser Base', 4999, 5999, 'Includes the XRF riser base.', '38W RF', 'air', '38W RF CO₂, air-cooled · 0.07 mm laser spot')],
   models=[], title='Studio-sized. Production-minded.',
   text='XRF puts an air-cooled 38W RF tube in a desktop machine: a 23.6 × 11.8 in bed, up to 1,200 mm/s with true 3G acceleration, and 2,000 DPI for photos and fine detail.'),
 'cobra8': dict(cobra(8, 90, '31.5 × 19.7 in', '31.50 × 19.69 in (800 × 500 mm)', 3999, 5999, 'Wood, acrylic and leather cutting'), title='Big-bed cutting at an entry price.',
   text='Cobra 8 pairs a 90W glass CO₂ tube with a 31.5 × 19.7 in bed, up to 1,200 mm/s and 2G acceleration. An optional 2W, 3W or 5W IR module extends what it can mark.'),
 'cobra10': dict(cobra(10, 100, '39.4 × 23.6 in', '39.37 × 23.62 in (1,000 × 600 mm)', 4999, 6999, 'Signs and mid-size production'), title='Balanced cutting power.',
   text='Cobra 10 pairs a 100W glass CO₂ tube with a 39.4 × 23.6 in bed, up to 1,200 mm/s and 2G acceleration. An optional 2W, 3W or 5W IR module extends what it can mark.'),
 'cobra14': dict(cobra(14, 130, '55.1 × 35.4 in', '55.12 × 35.43 in (1,400 × 900 mm)', 6999, 8999, 'Large-format, higher-power cutting'), title='The biggest Cobra.',
   text='Cobra 14 pairs a 130W glass CO₂ tube with a 55.1 × 35.4 in bed, up to 1,200 mm/s and 2G acceleration. An optional 2W, 3W or 5W IR module extends what it can mark.'),
 'hydra7': dict(name='Hydra 7 Gen2', fam='hydra', famName='Hydra Gen2', img=IMG['hydra7'], scene=IMG['hydraS'], area='27.6 × 19.7 in', areaSpec='27.56 × 19.69 in',
   speed='2,000 mm/s', accel='4G', dpi='2,000 DPI', acc='≤ 0.01 mm', best='High-volume RF engraving', ship='freight', w='x', cmp='hydra', vid='hydra', rev='hydra', hl='hydra',
   configs=[cfg('pro', '70W RF', 7999, 10999, '', '70W RF', 'air', '70W RF CO₂, air-cooled')], models=['hydra7', 'hydra9', 'hydra13', 'hydra16'],
   title='RF detail at industrial speed.', text='Hydra 7 Gen2 is a dedicated 70W RF machine: a 27.6 × 19.7 in bed, up to 2,000 mm/s and 4G acceleration, air-cooled with no chiller to maintain.'),
 'hydra9': dict(hydra(9, '35.4 × 23.6 in', '35.43 × 23.62 in', 100, 9999, 10999, 11999, 'Engraving and cutting'), title='Engrave fine detail. Cut big sheets.',
   text='Hydra 9 Gen2 gives a growing shop a 35.4 × 23.6 in bed, up to 2,000 mm/s and 4G acceleration. Choose the Pro for air-cooled RF detail, or the Hybrid to add a 100W glass tube for faster cutting of thicker material.'),
 'hydra13': dict(hydra(13, '51.2 × 35.4 in', '51.18 × 35.43 in', 130, 11999, 12999, 13999, 'Larger work and varied orders'), title='More room for mixed production.',
   text='Hydra 13 Gen2 adds a 51.2 × 35.4 in bed for larger work, with up to 2,000 mm/s and 4G acceleration. Choose the Pro for air-cooled RF detail, or the Hybrid to add a 130W glass tube for faster cutting of thicker material.'),
 'hydra16': dict(hydra(16, '63 × 39.4 in', '62.99 × 39.37 in', 150, 12999, 13999, 14999, 'Maximum production capacity'), title='The largest Gen2 for full production.',
   text='Hydra 16 Gen2 is the biggest Gen2: a 63 × 39.4 in bed with up to 2,000 mm/s and 4G acceleration. Choose the Pro for air-cooled RF detail, or the Hybrid to add a 150W glass tube for faster cutting of thicker material.'),
 'vertigo': dict(name='VertiGo 38W', fam='vertigo', famName='VertiGo', img=IMG['vertigo'], scene=IMG['vertigoS'], area='Ø 16–230 mm', areaSpec='300 mm X travel · Ø 16–230 mm items (Ø 89–230 mm autofocus)',
   speed='800 mm/s', accel='3G', dpi='1,000 DPI', acc='≤ 0.01 mm', best='Tumblers, cups and bottles', ship='free', w='vertigo', cmp='rf', vid='vertigo', rev='new', hl='vertigo',
   configs=[cfg('std', '38W RF', 4999, 5999, '', '38W RF', 'air', '38W RF CO₂, air-cooled · integrated rotary')], models=[],
   title='Built for drinkware, not adapted to it.', text='VertiGo engraves tumblers, cups and bottles standing upright, with the rotary built in: a 38W RF tube, items from Ø 16 to 230 mm, up to 800 mm/s and 3G acceleration.'),
}
for k, p in P.items():
    p['id'] = k; p['file'] = FILE[k]
    p['warranty'] = W[p['w']]
    p['returns'] = RETURNS
    p['hlist'] = HL[p['hl']]
    p['videos'] = VID[p['vid']]
    r = REV[p['rev']]
    p['reviews'] = {'intro': r['intro'].replace('{name}', p['name']), 'items': r['items']}
    c = CMP[p['cmp']]
    p['compare'] = {'title': c['title'], 'cols': [{'name': P2 if False else None} for _ in []]}
    p['specs'] = [['Work area', p['areaSpec']], ['Max engraving speed', p['speed']], ['Acceleration', p['accel']], ['Positioning accuracy', p['acc']], ['Max resolution', p['dpi']]] + (HYDRA_EXTRA if p['fam'] == 'hydra' else []) + [['Warranty', p['warranty'][2]], ['Returns', RETURNS]]
NAMES = {k: v['name'] for k, v in P.items()}
for k, p in P.items():
    c = CMP[p['cmp']]
    p['compare'] = {'title': c['title'], 'cols': [{'name': NAMES[i], 'href': FILE[i], 'here': i == k} for i in c['cols']],
                    'rows': [{'label': r[0], 'cells': [{'v': v, 'here': c['cols'][j] == k} for j, v in enumerate(r[1])]} for r in c['rows']]}
    p['modelChips'] = [{'label': NAMES[m].replace(' Gen2', ''), 'href': FILE[m], 'here': m == k} for m in p['models']]

# "What it does best" card. Levels are relative across the OneLaser line-up (1 to 3), from tube type, power and DPI:
# engraving: RF + 2,000 DPI = 3, glass or 1,000 DPI = 2. Cutting: 38W RF = 1, 70W RF = 2, glass 90-150W = 3, VertiGo = 0.
ENG = {3: 'Fine detail and photos', 2: 'Clear, crisp detail'}
CUT = {0: 'Does not cut', 1: 'Thin sheets', 2: 'Medium sheets, clean edges', 3: 'Thick sheets, fastest cutting'}
MATS = {
  'xrf': ['Wood', 'Acrylic', 'Leather', 'Slate and stone', 'Glass', 'Coated metal'],
  'cobra': ['Wood', 'Acrylic', 'Leatherette', 'Paper and fabric', 'Glass and stone'],
  'hydra': ['Wood', 'Acrylic', 'Leather', 'Glass', 'Stone', 'Coated metal'],
  'vertigo': ['Coated tumblers', 'Glassware', 'Coated mugs', 'Bottles'],
}
for k, p in P.items():
    p['mats'] = MATS[p['fam']]
    p['eng'] = 2 if p['fam'] in ('cobra', 'vertigo') else 3
    p['engLabel'] = 'Detail on round items' if p['fam'] == 'vertigo' else ENG[p['eng']]
    p['sizeLine'] = 'Round items Ø 16–230 mm' if p['fam'] == 'vertigo' else 'Pieces up to ' + p['area']
    for c in p['configs']:
        if p['fam'] == 'vertigo': c['cut'] = 0
        elif p['fam'] == 'cobra' or c['id'] == 'hybrid': c['cut'] = 3
        elif p['fam'] == 'hydra': c['cut'] = 2
        else: c['cut'] = 1
        c['cutLabel'] = CUT[c['cut']]
