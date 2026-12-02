import json, sys
sys.path.insert(0, '/home/claude/design/gen')
from items import ITEMS, CATS, MNAME, MPAGE, money
import chrome, drawer, menu
from chrome import H1, H2, WRAP, GREY
menu.ICON['grid'] = menu.ICON.get('grid')
TRUCK = 'M2.5 6.5h11v9h-11zM13.5 9.5h4l3 3v3h-7zM4.7 18a1.8 1.8 0 1 0 3.6 0 1.8 1.8 0 1 0-3.6 0M15.2 18a1.8 1.8 0 1 0 3.6 0 1.8 1.8 0 1 0-3.6 0'
RET = 'M4 12a8 8 0 1 0 2.3-5.7M4 4v4.5h4.5'
HEAD = 'M4 15v-3a8 8 0 0 1 16 0v3M4 14.5h2a1.5 1.5 0 0 1 1.5 1.5v3A1.5 1.5 0 0 1 6 20.5H5.5A1.5 1.5 0 0 1 4 19zM20 14.5h-2a1.5 1.5 0 0 0-1.5 1.5v3a1.5 1.5 0 0 0 1.5 1.5h.5A1.5 1.5 0 0 0 20 19z'
CHK = 'M5 12.5l4.5 4.5L19 7.5'
ALERT = menu.ICON['alert']
ITEMBAR = '\n  <div class="m-only buybar" style="display: none; position: fixed; left: 0; right: 0; bottom: 0; z-index: 60; background: #ffffff; border-top: 1px solid #e6e6ea; padding: 12px 16px; gap: 12px; align-items: center; justify-content: space-between; box-shadow: 0 -8px 24px rgba(0,0,0,.08); font-family: Inter, system-ui, sans-serif"><span style="display: flex; flex-direction: column; min-width: 0"><span style="font-size: 12px; color: #5d5d64; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">__NAME__</span><span style="font-size: 18px; font-weight: 800">{{ priceText }}</span></span><button onClick="{{ openCart }}" style="flex: none; display: inline-flex; align-items: center; justify-content: center; min-height: 48px; padding: 0 22px; border-radius: 999px; background: #111111; color: #ffffff; border: 0; font-family: inherit; font-size: 15px; font-weight: 700; text-decoration: none; cursor: pointer">Add to cart</button></div>'
def catpage(cat):
    return 'Materials.dc.html' if cat == 'materials' else f'Acc-{cat}.dc.html'
def catname(cat):
    return 'Materials' if cat == 'materials' else CATS[cat][0]
def related(it, n=3):
    if it['kind'] == 'material':
        return [ITEMS['leatherette' if it['id'] == 'acrylic' else 'acrylic'], ITEMS['lightburn'], ITEMS['training']][:n]
    others = [j for j in ITEMS.values() if j['id'] != it['id'] and j['kind'] == 'accessory']
    cross = [j for j in others if j['cat'] != it['cat'] and set(j['machines']) & set(it['machines']) and j['id'] not in ('lightburn', 'training')]
    if it['cat'] == 'fume':
        twin = it['id'].replace('fb-', 'flt-') if it['id'].startswith('fb-') else it['id'].replace('flt-', 'fb-')
        cross = [ITEMS[twin]]
        others = [j for j in others if j['cat'] == 'fume' and j['id'].startswith('fb-') and j['id'] != it['id']] if it['id'].startswith('fb-') else []
    pool = cross + [ITEMS[k] for k in ('lightburn', 'training') if k != it['id'] and it['cat'] != 'fume'] + [j for j in others if j['cat'] == it['cat']]
    out = []
    for j in pool:
        if j not in out: out.append(j)
    return out[:n]
def thumb(it, size=56, box='100%'):
    if it['img']:
        return f'<img src="{it["img"]}" alt="" style="width: 100%; height: 100%; object-fit: cover">'
    return chrome.icon_svg(it['icon'], size, '#E7310E', 1.3)
def fitbadge(it):
    base = 'display: inline-flex; align-items: center; gap: 8px; border-radius: 999px; padding: 7px 14px; font-size: 13px; font-weight: 600; align-self: flex-start'
    if it['id'] == 'galvo-grip':
        return f'<span style="{base}; background: #fff4e0; color: #7a4b00">{chrome.icon_svg(ALERT, 16, "#a86400", 2)}For fiber and UV galvo lasers, not OneLaser CO₂ machines</span>'
    if it['fitLabel'] == 'Best for':
        return f'<span style="{base}; background: #f5f5f7; color: #3f3f46">Best for: {it["fit"].lower()}</span>'
    if it['kind'] == 'material':
        return f'<span style="{base}; background: #e5f4e4; color: #1d6b2a">{chrome.icon_svg(CHK, 16, "#1d6b2a", 2.4)}Laser-safe for all OneLaser CO₂ machines</span>'
    if it['machines'] and it['id'] not in ('lightburn', 'training'):
        names = ', '.join(MNAME[m] for m in it['machines'])
        return f'<span style="{base}; background: #e5f4e4; color: #1d6b2a">{chrome.icon_svg(CHK, 16, "#1d6b2a", 2.4)}Fits: {names}</span>'
    if it['id'] in ('lightburn', 'training'):
        return f'<span style="{base}; background: #e5f4e4; color: #1d6b2a">{chrome.icon_svg(CHK, 16, "#1d6b2a", 2.4)}Works with all OneLaser machines</span>'
    if 'units only' in it['fit']:
        return f'<span style="{base}; background: #e5f4e4; color: #1d6b2a">{chrome.icon_svg(CHK, 16, "#1d6b2a", 2.4)}Fits: {it["fit"]}</span>'
    return f'<a href="Engineer.dc.html" style="{base}; background: #f5f5f7; color: #3f3f46; text-decoration: none">Not sure it fits your machine? Ask an engineer →</a>'
def addons_for(it):
    return [{'id': j['id'], 'name': j['name'], 'price': j['price'], 'href': j['file']} for j in related(it, 2)]

def build(it):
    rel = related(it)
    media = (f'<img src="{it["img"]}" alt="{it["name"]}" style="width: 100%; height: 100%; object-fit: cover">' if it['img'] else
             f'<span style="display: flex; flex-direction: column; align-items: center; gap: 14px">{chrome.icon_svg(it["icon"], 120, "#E7310E", 1)}<span style="font-size: 13px; {GREY}">[Product photo]</span></span>')
    was = f'<span style="font-size: 18px; color: #6a6a71; text-decoration: line-through">{money(it["was"])}</span>' if it['was'] else ''
    SEL = 'width: 100%; border: 1.5px solid #d4d4da; border-radius: 12px; padding: 0 40px 0 14px; min-height: 50px; font-family: inherit; font-size: 15px; font-weight: 600; color: #111111; background: #ffffff; appearance: none; -webkit-appearance: none; cursor: pointer'
    CHEV = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#111111" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="position: absolute; right: 14px; bottom: 17px; pointer-events: none"><path d="m6 9 6 6 6-6"></path></svg>'
    def sel(label, hole_val, hole_set, hole_list, n):
        return (f'\n            <label style="position: relative; display: flex; flex-direction: column; gap: 6px; font-size: 14px; font-weight: 700">{label}'
                f'\n              <select value="{{{{{{{{ {hole_val} }}}}}}}}" onChange="{{{{{{{{ {hole_set} }}}}}}}}" style="{SEL}">'
                f'\n                <sc-for list="{{{{{{{{ {hole_list} }}}}}}}}" as="o" hint-placeholder-count="{n}"><option value="{{{{{{{{ o.key }}}}}}}}">{{{{{{{{ o.label }}}}}}}}</option></sc-for>'
                f'\n              </select>{CHEV}</label>')
    fields = ''
    if it['groupLabel']:
        fields += sel(it['groupLabel'], 'gKey', 'setGroup', 'groups', len(it['groups']))
    if it['groups']:
        fields += sel(it['optLabel'] or 'Option', 'vKey', 'setVar', 'variants', 4)
    groups_ui = ''
    var_ui = (f'\n          <div style="display: grid; grid-template-columns: {"1fr 1fr" if it["groupLabel"] else "1fr"}; gap: 12px">{fields}\n          </div>').replace('{{{{', '{{').replace('}}}}', '}}') if fields else ''
    works = ''
    if it['machines']:
        chips = ''.join(f'<a href="{MPAGE[m]}" style="display: inline-flex; align-items: center; gap: 8px; border: 1px solid #e6e6ea; border-radius: 999px; padding: 8px 14px; font-size: 14px; font-weight: 600; text-decoration: none">{chrome.icon_svg(CHK, 15, "#1d6b2a", 2.4)}{MNAME[m]}</a>' for m in it['machines'])
        works = f'<div style="display: flex; flex-wrap: wrap; gap: 8px">{chips}</div><span style="font-size: 13px; {GREY}">From the product listing. Machine not shown? <a href="Engineer.dc.html" style="font-weight: 600">Ask an engineer</a>.</span>'
    else:
        works = f'<span style="font-size: 14px; line-height: 1.55; color: #3f3f46">{it["fit"] + ". " if it["fit"] and it["fit"] != "OneLaser" else ""}The listing doesn’t name specific machines yet. <a href="Engineer.dc.html" style="font-weight: 600">Ask an engineer</a> before you order.</span>'
    relc = ''.join(f'''
        <a href="{j['file']}" style="text-decoration: none; color: #111111; border: 1px solid #ededf0; border-radius: 16px; overflow: hidden; display: flex; flex-direction: column">
          <span style="height: 200px; background: #f5f5f7; display: flex; align-items: center; justify-content: center">{thumb(j, 64)}</span>
          <span style="padding: 16px 18px 18px; display: flex; flex-direction: column; gap: 4px"><span style="font-size: 16px; font-weight: 700">{j['name']}</span><span style="font-size: 13px; {GREY}; line-height: 1.4">{j['tagline']}</span><span style="font-size: 15px; font-weight: 700; margin-top: 4px">{('From ' if j['groups'] and len({v['price'] for g in j['groups'] for v in g['variants']}) > 1 else '') + money(j['price'])}</span></span>
        </a>''' for j in rel)
    row = lambda ic, html: f'<div style="display: flex; gap: 12px; align-items: flex-start; font-size: 14px; line-height: 1.5">{chrome.icon_svg(ic, 20, "#E7310E", 1.8)}<span>{html}</span></div>'
    body = f'''
  <div style="{WRAP}; padding-top: 22px">{chrome.crumbs([('Home', 'Main.dc.html'), ('Accessories' if it['kind'] == 'accessory' else 'Materials', 'Accessories.dc.html' if it['kind'] == 'accessory' else 'Materials.dc.html')] + ([(catname(it['cat']), catpage(it['cat']))] if it['kind'] == 'accessory' else []) + [(it['name'], None)])}</div>
  <section style="{WRAP}; padding-top: 24px; padding-bottom: 56px; display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr); gap: 56px; align-items: start">
    <div style="aspect-ratio: 1 / 1; border-radius: 24px; background: #f5f5f7; overflow: hidden; display: flex; align-items: center; justify-content: center">{media}</div>
    <div style="display: flex; flex-direction: column; gap: 20px">
      <div style="display: flex; flex-direction: column; gap: 10px">
        <span style="font-size: 13px; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #c9290b">{catname(it['cat'])}</span>
        <h1 style="{H1}; font-size: 44px">{it['name']}</h1>
        <p style="margin: 0; font-size: 17px; line-height: 1.5; {GREY}">{it['tagline']}</p>
      </div>
      <div style="display: flex; align-items: baseline; gap: 12px"><span style="font-size: 30px; font-weight: 800">{{{{ priceText }}}}</span>{was}</div>
      {fitbadge(it)}{groups_ui}{var_ui}
      <div style="display: flex; gap: 12px; align-items: stretch">
        <div style="display: flex; align-items: center; border: 1.5px solid #d4d4da; border-radius: 999px">
          <button onClick="{{{{ minus }}}}" aria-label="One fewer" style="width: 48px; height: 54px; background: none; border: 0; font-size: 22px; cursor: pointer">−</button>
          <span aria-live="polite" style="min-width: 28px; text-align: center; font-size: 16px; font-weight: 700">{{{{ qty }}}}</span>
          <button onClick="{{{{ plus }}}}" aria-label="One more" style="width: 48px; height: 54px; background: none; border: 0; font-size: 22px; cursor: pointer">+</button>
        </div>
        <button onClick="{{{{ openCart }}}}" style="flex: 1; background: #111111; color: #ffffff; border: 0; border-radius: 999px; font-family: inherit; font-size: 16px; font-weight: 700; min-height: 56px; cursor: pointer">Add to cart · {{{{ lineTotal }}}}</button>
      </div>
      <div style="display: flex; flex-direction: column; gap: 12px; padding: 18px 20px; border-radius: 16px; background: #f5f5f7">
        {row(TRUCK, it['lead'])}
        {row(RET, '30-day returns. A 25% restocking fee applies unless the item is defective, and shipping isn’t refunded. <a href="Returns.dc.html" style="font-weight: 700">How returns work</a>')}
        {row(HEAD, 'Questions before you buy? <a href="Engineer.dc.html" style="font-weight: 700">Talk to an engineer</a> or call (626) 800-4130.')}
      </div>
    </div>
  </section>
  <section style="background: #f5f5f7">
    <div style="{WRAP}; padding-top: 56px; padding-bottom: 56px; display: grid; grid-template-columns: minmax(0, 1.4fr) minmax(0, 1fr); gap: 56px">
      <div style="display: flex; flex-direction: column; gap: 14px">
        <h2 style="{H2}; font-size: 24px">About this {'item' if it['kind'] == 'accessory' else 'material'}</h2>
        <p style="margin: 0; font-size: 16px; line-height: 1.65; color: #3f3f46">{{{{ aboutText }}}}</p>
        <a href="{it['source']}" target="_blank" rel="noopener" style="font-size: 14px; font-weight: 700; color: #c9290b; text-decoration: none">Full details on 1laser.com ↗</a>
      </div>
      <div style="display: flex; flex-direction: column; gap: 14px">
        <h2 style="{H2}; font-size: 24px">Works with</h2>
        {works}
      </div>
    </div>
  </section>
  <section style="{WRAP}; padding-top: 64px; padding-bottom: 80px; display: flex; flex-direction: column; gap: 24px">
    <div style="display: flex; justify-content: space-between; align-items: baseline; gap: 16px"><h2 style="{H2}; font-size: 28px">Pairs well with</h2><a href="{catpage(it['cat'])}" style="font-size: 15px; font-weight: 700; text-decoration: none">All {catname(it['cat']).lower()} →</a></div>
    <div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px">{relc}
    </div>
  </section>
'''+ITEMBAR.replace('__NAME__', it['name'])+drawer.markup()
    data = {'groups': it['groups'], 'price': it['price'], 'name': it['name'], 'img': it['img'] or '', 'icon': menu.ICON.get(it['icon'], ''),
            'about': it['about'], 'addons': addons_for(it), 'grouped': bool(it['groupLabel'])}
    script = '''<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":1440,"height":2400}}'>
''' + drawer.JS + '''
var D = ''' + json.dumps(data, ensure_ascii=False) + ''';
class Component extends DCLogic {
  constructor(props) { super(props); this.state = { g: 0, v: 0, qty: 1, cart: false, added: {} }; }
  renderVals() {
    var self = this, st = this.state;
    var chip = function (on) { return 'min-height: 44px; padding: 0 16px; border-radius: 12px; font-family: inherit; font-size: 14px; font-weight: 600; cursor: pointer; background: ' + (on ? '#ffffff; border: 2px solid #111111; color: #111111' : '#ffffff; border: 1px solid #d4d4da; color: #3f3f46'); };
    var grp = D.groups.length ? D.groups[Math.min(st.g, D.groups.length - 1)] : null;
    var vars = grp ? grp.variants : [];
    var vi = Math.min(st.v, Math.max(vars.length - 1, 0));
    var price = vars.length ? vars[vi].price : D.price;
    var varName = vars.length ? (vars[vi].name || '') : '';
    var subParts = []; if (D.grouped && grp) subParts.push(grp.name); if (varName) subParts.push(varName); if (st.qty > 1) subParts.push('Qty ' + st.qty);
    return {
      priceText: money(price),
      lineTotal: money(price * st.qty),
      qty: String(st.qty),
      minus: function () { self.setState({ qty: Math.max(1, st.qty - 1) }); },
      plus: function () { self.setState({ qty: st.qty + 1 }); },
      groupName: grp ? grp.name : '',
      groups: D.grouped ? D.groups.map(function (g, i) { return { key: String(i), label: g.name }; }) : [],
      gKey: String(st.g), setGroup: function (e) { self.setState({ g: parseInt(e.target.value, 10) || 0, v: 0 }); },
      vKey: String(vi), setVar: function (e) { self.setState({ v: parseInt(e.target.value, 10) || 0 }); },
      varName: varName,
      variants: vars.map(function (o, i) {
        var same = vars.every(function (x) { return x.price === vars[0].price; });
        return { key: String(i), label: o.name + (same ? '' : ' · ' + money(o.price)) };
      }),
      aboutText: (D.grouped && grp && grp.about) ? grp.about : D.about,
      openCart: function () { self.setState({ cart: true }); },
      closeCart: function () { self.setState({ cart: false }); },
      cartOpen: st.cart,
      dr: drawerVals(self, { name: D.name, sub: subParts.join(' · ') || 'Qty 1', price: price * st.qty, img: D.img, icon: D.icon, addons: D.addons, ship: 'Shipping is calculated by ZIP code in your cart. [Accessory shipping rates: team to confirm]' })
    };
  }
}
</script>'''
    return chrome.page(f'{it["name"]} | OneLaser', body, script)

if __name__ == '__main__':
    for it in ITEMS.values():
        open('/home/claude/design/project/' + it['file'], 'w').write(build(it))
    print(len(ITEMS))
