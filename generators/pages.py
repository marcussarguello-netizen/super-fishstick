import json, sys
sys.path.insert(0, '/home/claude/design/gen')
from data import P, FILE
from items import ITEMS, money
import chrome, menu, drawer
from chrome import H1, H2, WRAP, GREY
from coll import HELP, card as icard, note
from itempage import CHK, TRUCK, RET, HEAD
OUT = '/home/claude/design/project/'
MONEYJS = drawer.JS.split('function drawerVals')[0]
def script(props, js, data=None):
    d = ('var D = ' + json.dumps(data, ensure_ascii=False) + ';\n') if data is not None else ''
    return f"<script type=\"text/x-dc\" data-dc-script data-props='{json.dumps(props)}'>\n{MONEYJS}\n{d}{js}\n</script>"
BTN = 'display: inline-flex; align-items: center; justify-content: center; min-height: 52px; padding: 0 26px; border-radius: 999px; font-size: 16px; font-weight: 700; text-decoration: none'

# ------------------------------- CART -------------------------------
def cart():
    lines = [
        {'id': 'xrf', 'name': 'XRF 38W', 'sub': 'Desktop machine · 38W RF, air-cooled', 'price': 4499, 'was': 5499, 'img': P['xrf']['img'], 'href': 'Product-XRF.dc.html', 'note': '3-2-1 warranty included · ships by freight', 'machine': True},
        {'id': 'piburn-v', 'name': 'PiBurn V', 'sub': 'Roller rotary · fits XRF Series', 'price': 1049, 'was': None, 'img': '', 'icon': menu.ICON['rotary'], 'href': 'Item-piburn-v.dc.html', 'note': 'Ships with a 1–3 week lead time', 'machine': False},
        {'id': 'lightburn', 'name': 'LightBurn Pro license', 'sub': 'Software · delivered digitally', 'price': 199, 'was': None, 'img': '', 'icon': menu.ICON['software'], 'href': 'Item-lightburn.dc.html', 'note': '', 'machine': False},
    ]
    adds = [{'id': k, 'name': ITEMS[k]['name'], 'price': ITEMS[k]['price'], 'href': ITEMS[k]['file'], 'img': ITEMS[k]['img'] or '', 'icon': menu.ICON[ITEMS[k]['icon']], 'tag': ITEMS[k]['tagline']} for k in ('riser', 'air-assist', 'fb-compact')]
    body = f'''
  <section style="{WRAP}; padding-top: 40px; padding-bottom: 24px; display: flex; justify-content: space-between; align-items: flex-end; gap: 16px">
    <div><h1 style="{H1}; font-size: 52px">Your cart</h1><p style="margin: 8px 0 0; font-size: 16px; {GREY}">{{{{ countText }}}}</p></div>
    <a href="Main.dc.html" style="font-size: 15px; font-weight: 700; text-decoration: none">Continue shopping →</a>
  </section>
  <sc-if value="{{{{ isEmpty }}}}" hint-placeholder-val="{{{{ false }}}}">
    <section style="{WRAP}; padding-bottom: 96px">
      <div style="border-radius: 20px; background: #f5f5f7; padding: 56px; display: flex; flex-direction: column; align-items: center; gap: 16px; text-align: center">
        <h2 style="{H2}; font-size: 28px">Your cart is empty</h2>
        <p style="margin: 0; font-size: 16px; {GREY}">Not sure where to start? Answer a few questions and we’ll suggest a machine.</p>
        <div style="display: flex; gap: 12px"><a href="Finder.dc.html" style="{BTN}; background: #111111; color: #ffffff">Help me choose</a><a href="Main.dc.html#machines" style="{BTN}; border: 1.5px solid #111111">Shop machines</a></div>
      </div>
    </section>
  </sc-if>
  <sc-if value="{{{{ hasItems }}}}" hint-placeholder-val="{{{{ true }}}}">
  <section style="{WRAP}; padding-bottom: 80px; display: grid; grid-template-columns: minmax(0, 1fr) 400px; gap: 48px; align-items: start">
    <div style="display: flex; flex-direction: column; gap: 28px">
      <div style="display: flex; flex-direction: column; border-top: 1px solid #e6e6ea">
        <sc-for list="{{{{ lines }}}}" as="l" hint-placeholder-count="3">
          <div style="display: flex; gap: 20px; padding: 24px 0; border-bottom: 1px solid #e6e6ea; align-items: flex-start">
            <a href="{{{{ l.href }}}}" style="width: 120px; height: 120px; flex: none; border-radius: 16px; background: #f5f5f7; display: flex; align-items: center; justify-content: center; overflow: hidden">
              <sc-if value="{{{{ l.hasImg }}}}" hint-placeholder-val="{{{{ true }}}}"><img src="{{{{ l.img }}}}" alt="" style="max-width: 90%; max-height: 90%; object-fit: contain"></sc-if>
              <sc-if value="{{{{ l.noImg }}}}" hint-placeholder-val="{{{{ false }}}}"><svg width="48" height="48" viewBox="0 0 24 24" fill="none" stroke="#E7310E" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{{{{ l.icon }}}}"></path></svg></sc-if>
            </a>
            <div style="flex: 1; display: flex; flex-direction: column; gap: 6px">
              <a href="{{{{ l.href }}}}" style="font-size: 18px; font-weight: 700; text-decoration: none">{{{{ l.name }}}}</a>
              <span style="font-size: 14px; {GREY}">{{{{ l.sub }}}}</span>
              <sc-if value="{{{{ l.hasNote }}}}" hint-placeholder-val="{{{{ true }}}}"><span style="font-size: 13px; font-weight: 600; color: #1d6b2a">{{{{ l.note }}}}</span></sc-if>
              <div style="display: flex; gap: 16px; align-items: center; margin-top: 8px">
                <div style="display: flex; align-items: center; border: 1.5px solid #d4d4da; border-radius: 999px">
                  <button onClick="{{{{ l.minus }}}}" aria-label="One fewer" style="width: 40px; height: 40px; background: none; border: 0; font-size: 20px; cursor: pointer">−</button>
                  <span style="min-width: 24px; text-align: center; font-weight: 700">{{{{ l.qty }}}}</span>
                  <button onClick="{{{{ l.plus }}}}" aria-label="One more" style="width: 40px; height: 40px; background: none; border: 0; font-size: 20px; cursor: pointer">+</button>
                </div>
                <button onClick="{{{{ l.remove }}}}" style="background: none; border: 0; padding: 0; font-family: inherit; font-size: 14px; font-weight: 600; color: #5d5d64; text-decoration: underline; cursor: pointer">Remove</button>
              </div>
            </div>
            <div style="display: flex; flex-direction: column; align-items: flex-end; gap: 2px">
              <span style="font-size: 18px; font-weight: 800">{{{{ l.total }}}}</span>
              <sc-if value="{{{{ l.hasWas }}}}" hint-placeholder-val="{{{{ false }}}}"><span style="font-size: 14px; color: #6a6a71; text-decoration: line-through">{{{{ l.was }}}}</span></sc-if>
            </div>
          </div>
        </sc-for>
      </div>
      <sc-if value="{{{{ hasMachine }}}}" hint-placeholder-val="{{{{ true }}}}">
        <div style="border: 1px solid #e6e6ea; border-radius: 20px; padding: 24px; display: flex; flex-direction: column; gap: 16px">
          <div style="display: flex; gap: 12px; align-items: center">{chrome.icon_svg(TRUCK, 24, '#E7310E', 1.8)}<h2 style="{H2}; font-size: 20px">Freight delivery</h2></div>
          <p style="margin: 0; font-size: 14px; line-height: 1.55; {GREY}">Machines ship by freight in a crate. Enter your ZIP code to see when it could arrive.</p>
          <div style="display: flex; gap: 10px; max-width: 460px">
            <input value="{{{{ zip }}}}" onChange="{{{{ setZip }}}}" inputmode="numeric" maxlength="5" placeholder="ZIP code" aria-label="ZIP code" style="flex: 1; border: 1px solid #d4d4da; border-radius: 999px; padding: 0 18px; min-height: 48px; font-family: inherit; font-size: 15px">
            <button onClick="{{{{ checkZip }}}}" style="min-height: 48px; padding: 0 22px; border-radius: 999px; border: 0; background: #111111; color: #ffffff; font-family: inherit; font-size: 15px; font-weight: 700; cursor: pointer">Check delivery</button>
          </div>
          <sc-if value="{{{{ showEta }}}}" hint-placeholder-val="{{{{ false }}}}">
            <div style="display: flex; gap: 10px; align-items: center; font-size: 15px; font-weight: 600; color: #1d6b2a">{chrome.icon_svg(CHK, 18, '#1d6b2a', 2.4)}<span>Free freight to {{{{ zip }}}}. Ships in 3–5 business days, then arrives in about 3–14 business days.</span></div>
          </sc-if>
          <div style="display: flex; gap: 12px; align-items: flex-start; padding: 16px; border-radius: 14px; background: #f5f5f7">
            {chrome.icon_svg(CHK, 20, '#1d6b2a', 2.4)}
            <span style="display: flex; flex-direction: column; gap: 4px"><span style="font-size: 15px; font-weight: 700">Lift gate service on most deliveries</span><span style="font-size: 14px; line-height: 1.5; {GREY}">No loading dock? Most freight deliveries come with a lift gate to lower the crate to the ground. Someone must be there to receive and inspect it.</span></span>
          </div>
        </div>
      </sc-if>
      <sc-if value="{{{{ hasMachine }}}}" hint-placeholder-val="{{{{ true }}}}">
      <div style="display: flex; flex-direction: column; gap: 14px">
        <h2 style="{H2}; font-size: 20px">Fits your XRF</h2>
        <div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px">
          <sc-for list="{{{{ adds }}}}" as="a" hint-placeholder-count="3">
            <div style="border: 1px solid #ededf0; border-radius: 16px; padding: 16px; display: flex; flex-direction: column; gap: 8px">
              <a href="{{{{ a.href }}}}" style="font-size: 15px; font-weight: 700; text-decoration: none">{{{{ a.name }}}}</a>
              <span style="font-size: 13px; line-height: 1.45; {GREY}">{{{{ a.tag }}}}</span>
              <div style="margin-top: auto; display: flex; justify-content: space-between; align-items: center"><span style="font-weight: 800">{{{{ a.price }}}}</span><button onClick="{{{{ a.toggle }}}}" aria-pressed="{{{{ a.pressed }}}}" style="{{{{ a.style }}}}">{{{{ a.label }}}}</button></div>
            </div>
          </sc-for>
        </div>
      </div>
      </sc-if>
    </div>
    <aside style="position: sticky; top: 24px; border-radius: 20px; background: #f5f5f7; padding: 28px; display: flex; flex-direction: column; gap: 14px">
      <h2 style="{H2}; font-size: 22px">Order summary</h2>
      <div style="display: flex; justify-content: space-between; font-size: 15px"><span>Subtotal</span><span style="font-weight: 600">{{{{ subtotal }}}}</span></div>
      <sc-if value="{{{{ hasSaving }}}}" hint-placeholder-val="{{{{ true }}}}"><div style="display: flex; justify-content: space-between; font-size: 15px; color: #c9290b"><span>Black Friday savings</span><span style="font-weight: 600">{{{{ saving }}}}</span></div></sc-if>
      <div style="display: flex; justify-content: space-between; font-size: 15px"><span>Freight shipping</span><span style="font-weight: 600">{{{{ freight }}}}</span></div>
      <div style="display: flex; justify-content: space-between; font-size: 15px"><span>Sales tax</span><span style="{GREY}">From your address at checkout</span></div>
      <div style="display: flex; justify-content: space-between; align-items: baseline; border-top: 1px solid #dcdce1; padding-top: 14px"><span style="font-size: 17px; font-weight: 800">Estimated total</span><span style="font-size: 26px; font-weight: 800">{{{{ total }}}}</span></div>
      <a href="Financing.dc.html" style="font-size: 14px; line-height: 1.5; color: #3f3f46; text-decoration: none">Pay over time: 3, 6 or 12 monthly payments at checkout, 0–36% APR, subject to eligibility. <span style="font-weight: 700; color: #111111; text-decoration: underline">See financing options</span></a>
      <a href="ThankYou.dc.html" style="{BTN}; margin-top: 6px; background: #111111; color: #ffffff">Check out</a>
      <div class="mkeep" style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px">
        <a href="ThankYou.dc.html" style="display: flex; align-items: center; justify-content: center; min-height: 44px; border-radius: 10px; background: #5a31f4; color: #ffffff; text-decoration: none; font-size: 14px; font-weight: 700">Shop Pay</a>
        <a href="ThankYou.dc.html" style="display: flex; align-items: center; justify-content: center; min-height: 44px; border-radius: 10px; background: #ffc439; color: #111111; text-decoration: none; font-size: 14px; font-weight: 700">PayPal</a>
        <a href="ThankYou.dc.html" style="display: flex; align-items: center; justify-content: center; min-height: 44px; border-radius: 10px; background: #111111; color: #ffffff; text-decoration: none; font-size: 14px; font-weight: 700">Apple Pay</a>
      </div>
      <div style="display: flex; flex-direction: column; gap: 12px; padding-top: 10px; border-top: 1px solid #dcdce1">
        <div style="display: flex; gap: 10px; font-size: 13px; line-height: 1.5; color: #3f3f46">{chrome.icon_svg(RET, 18, '#E7310E', 1.8)}<span>30-day returns. A 25% restocking fee applies unless the item is defective, and shipping isn’t refunded. <a href="Returns.dc.html" style="font-weight: 600">How returns work</a></span></div>
        <div style="display: flex; gap: 10px; font-size: 13px; line-height: 1.5; color: #3f3f46">{chrome.icon_svg(HEAD, 18, '#E7310E', 1.8)}<span>Questions before you buy? <a href="Engineer.dc.html" style="font-weight: 600">Talk to an engineer</a> or call (626) 800-4130.</span></div>
        <span style="font-size: 12px; {GREY}">Buying for a business? $0-down loans and lease-to-own are set up before you order. <a href="Financing.dc.html" style="font-weight: 600; color: #3f3f46">See business financing</a></span>
      </div>
    </aside>
  </section>

  <div class="m-only buybar" style="display: none; position: fixed; left: 0; right: 0; bottom: 0; z-index: 60; background: #ffffff; border-top: 1px solid #e6e6ea; padding: 12px 16px; gap: 12px; align-items: center; justify-content: space-between; box-shadow: 0 -8px 24px rgba(0,0,0,.08); font-family: Inter, system-ui, sans-serif"><span style="display: flex; flex-direction: column; min-width: 0"><span style="font-size: 12px; color: #5d5d64">Estimated total</span><span style="font-size: 18px; font-weight: 800">{{{{ total }}}}</span></span><a href="ThankYou.dc.html" style="flex: none; display: inline-flex; align-items: center; justify-content: center; min-height: 48px; padding: 0 22px; border-radius: 999px; background: #111111; color: #ffffff; border: 0; font-family: inherit; font-size: 15px; font-weight: 700; text-decoration: none; cursor: pointer">Check out</a></div>
  </sc-if>'''
    js = r'''
class Component extends DCLogic {
  constructor(props) { super(props); var empty = props.view === 'empty'; this.state = { qty: empty ? { xrf: 0, 'piburn-v': 0, lightburn: 0 } : { xrf: 1, 'piburn-v': 1, lightburn: 1 }, zip: '92630', eta: false, lift: false, added: {} }; }
  renderVals() {
    var self = this, st = this.state;
    var setQ = function (id, n) { var q = Object.assign({}, self.state.qty); q[id] = Math.max(0, n); self.setState({ qty: q }); };
    var sub = 0, was = 0, count = 0, machine = false;
    var lines = D.lines.filter(function (l) { return st.qty[l.id] > 0; }).map(function (l) {
      var q = st.qty[l.id]; sub += l.price * q; was += (l.was || l.price) * q; count += q; if (l.machine) machine = true;
      return { name: l.name, sub: l.sub, href: l.href, hasImg: !!l.img, noImg: !l.img, img: l.img || '', icon: l.icon || '', hasNote: !!l.note, note: l.note,
        qty: String(q), total: money(l.price * q), hasWas: !!l.was, was: l.was ? money(l.was * q) : '',
        minus: function () { setQ(l.id, q - 1); }, plus: function () { setQ(l.id, q + 1); }, remove: function () { setQ(l.id, 0); } };
    });
    var adds = D.adds.map(function (a) {
      var on = !!(st.added || {})[a.id]; if (on && count > 0) { sub += a.price; was += a.price; }
      return { name: a.name, href: a.href, tag: a.tag, price: money(a.price), pressed: on ? 'true' : 'false', label: on ? 'Added' : 'Add',
        style: 'min-width: 72px; min-height: 36px; border-radius: 999px; font-family: inherit; font-size: 13px; font-weight: 700; cursor: pointer; ' + (on ? 'background: #1d6b2a; color: #ffffff; border: 0' : 'background: #ffffff; color: #111111; border: 1.5px solid #111111'),
        toggle: function () { var n = Object.assign({}, self.state.added); n[a.id] = !n[a.id]; self.setState({ added: n }); } };
    });
    var nAdded = Object.keys(st.added || {}).filter(function (k) { return st.added[k]; }).length;
    var items = count + nAdded;
    return {
      isEmpty: count === 0, hasItems: count > 0,
      countText: count === 0 ? 'No items yet' : items + (items === 1 ? ' item' : ' items'),
      lines: lines, adds: adds, hasMachine: machine,
      zip: st.zip, setZip: function (e) { self.setState({ zip: e.target.value.replace(/[^0-9]/g, '').slice(0, 5), eta: false }); },
      checkZip: function () { self.setState({ eta: true }); }, showEta: st.eta && st.zip.length === 5,
      liftAria: st.lift ? 'true' : 'false', liftBox: 'width: 22px; height: 22px; flex: none; margin-top: 1px; border-radius: 6px; display: flex; align-items: center; justify-content: center; box-sizing: border-box; ' + (st.lift ? 'background: #111111; border: 0' : 'background: #ffffff; border: 1.5px solid #8a8a92'),
      liftgate: st.lift, toggleLift: function () { self.setState({ lift: !self.state.lift }); },
      subtotal: money(was), hasSaving: was > sub, saving: '−' + money(was - sub),
      freight: machine ? 'Free' : 'Calculated by ZIP',
      total: money(sub) + (st.lift ? ' + lift gate' : '')
    };
  }
}'''
    data = {'lines': lines, 'adds': adds}
    return chrome.page('Your cart | OneLaser', body, script({'view': {'editor': 'enum', 'options': ['filled', 'empty'], 'default': 'filled'}, '$preview': {'width': 1440, 'height': 2300}}, js, data))

# ------------------------------- COMPARE -------------------------------
def compare():
    keys = ['xrf', 'vertigo', 'cobra8', 'cobra10', 'cobra14', 'hydra7', 'hydra9', 'hydra13', 'hydra16']
    M = {}
    for k in keys:
        p = P[k]; c0 = p['configs'][0]
        lo = min(c['price'] for c in p['configs'])
        lasers = ' or '.join(dict.fromkeys(c['laser'] for c in p['configs']))
        cool = ' or '.join(dict.fromkeys({'air': 'Air-cooled', 'water': 'Water chiller'}[c['cooling']] for c in p['configs']))
        cut = max(c['cut'] for c in p['configs'])
        cutLabel = [c['cutLabel'] for c in p['configs'] if c['cut'] == cut][0]
        M[k] = {'name': p['name'], 'img': p['img'], 'href': FILE[k], 'price': ('From ' if len(p['configs']) > 1 else '') + money(lo),
                'laser': lasers, 'cooling': cool, 'area': p['areaSpec'], 'speed': p['speed'], 'dpi': p['dpi'], 'best': p['best'],
                'eng': p['eng'], 'engLabel': p['engLabel'], 'cut': cut, 'cutLabel': cutLabel, 'warranty': p['warranty'][2],
                'ship': 'Free freight' if p['ship'] == 'free' else 'Freight [rate: team to confirm]'}
    rows = [('Price', 'price'), ('Laser source', 'laser'), ('Cooling', 'cooling'), ('Work area', 'area'), ('Max speed', 'speed'), ('Resolution', 'dpi'), ('Best for', 'best'), ('Warranty', 'warranty'), ('Shipping', 'ship')]
    body = f'''
  <section style="{WRAP}; padding-top: 48px; padding-bottom: 28px; display: flex; flex-direction: column; gap: 14px; align-items: center; text-align: center">
    <h1 style="{H1}; font-size: 56px">Compare machines</h1>
    <p style="margin: 0; font-size: 18px; {GREY}; max-width: 640px">Pick any three OneLaser machines to see them side by side.</p>
  </section>
  <section style="{WRAP}; padding-bottom: 72px">
    <div style="display: flex; flex-direction: column">
    <div class="mcmp" style="display: grid; grid-template-columns: 200px repeat(3, minmax(0, 1fr)); gap: 0 24px">
      <div></div>
      <sc-for list="{{ cols }}" as="c" hint-placeholder-count="3">
        <div style="display: flex; flex-direction: column; gap: 14px; align-items: center; text-align: center; padding-bottom: 24px">
          <select onChange="{{{{ c.pick }}}}" value="{{{{ c.key }}}}" aria-label="Choose a machine" style="width: 100%; border: 1px solid #d4d4da; border-radius: 12px; padding: 0 14px; min-height: 48px; font-family: inherit; font-size: 15px; font-weight: 600; background: #ffffff; color: #111111">
            <sc-for list="{{{{ c.options }}}}" as="o" hint-placeholder-count="9"><option value="{{{{ o.key }}}}">{{{{ o.name }}}}</option></sc-for>
          </select>
          <span style="height: 200px; width: 100%; border-radius: 16px; background: #f5f5f7; display: flex; align-items: center; justify-content: center"><img src="{{{{ c.img }}}}" alt="" style="max-width: 85%; max-height: 85%; object-fit: contain"></span>
          <span style="font-family: Archivo, Inter, sans-serif; font-size: 24px; font-weight: 900; text-transform: uppercase">{{{{ c.name }}}}</span>
          <a href="{{{{ c.href }}}}" style="{BTN}; min-height: 44px; font-size: 15px; background: #111111; color: #ffffff">Shop {{{{ c.name }}}}</a>
        </div>
      </sc-for>
    </div>
      <sc-for list="{{ rows }}" as="r" hint-placeholder-count="9">
       <div class="mcmp" style="display: grid; grid-template-columns: 200px repeat(3, minmax(0, 1fr)); gap: 0 24px">
        <div style="padding: 18px 0; border-top: 1px solid #e6e6ea; font-size: 14px; font-weight: 700">{{{{ r.label }}}}</div>
        <sc-for list="{{{{ r.cells }}}}" as="v" hint-placeholder-count="3">
          <div style="padding: 18px 0; border-top: 1px solid #e6e6ea; font-size: 15px; line-height: 1.45; text-align: center">{{{{ v.text }}}}</div>
        </sc-for>
       </div>
      </sc-for>
      <sc-for list="{{ bars }}" as="b" hint-placeholder-count="2">
       <div class="mcmp" style="display: grid; grid-template-columns: 200px repeat(3, minmax(0, 1fr)); gap: 0 24px">
        <div style="padding: 18px 0; border-top: 1px solid #e6e6ea; font-size: 14px; font-weight: 700">{{{{ b.label }}}}</div>
        <sc-for list="{{{{ b.cells }}}}" as="v" hint-placeholder-count="3">
          <div style="padding: 18px 0; border-top: 1px solid #e6e6ea; display: flex; flex-direction: column; align-items: center; gap: 8px">
            <span style="display: grid; grid-template-columns: repeat(3, 36px); gap: 4px" aria-label="{{{{ v.aria }}}}"><sc-for list="{{{{ v.bars }}}}" as="x" hint-placeholder-count="3"><span style="{{{{ x.style }}}}"></span></sc-for></span>
            <span style="font-size: 13px; {GREY}">{{{{ v.text }}}}</span>
          </div>
        </sc-for>
       </div>
      </sc-for>
    </div>
    <p style="margin: 28px 0 0; font-size: 13px; {GREY}; text-align: center">Capability bars are a guide from the product pages. [Sales to confirm]</p>
  </section>
  <section style="background: #f5f5f7">
    <div style="{WRAP}; padding-top: 48px; padding-bottom: 48px; display: flex; justify-content: space-between; align-items: center; gap: 24px; flex-wrap: wrap">
      <div><h2 style="{H2}; font-size: 26px">Still deciding?</h2><p style="margin: 6px 0 0; font-size: 16px; {GREY}">Answer five questions and we’ll suggest a machine, or talk it through with an engineer.</p></div>
      <div style="display: flex; gap: 12px"><a href="Finder.dc.html" style="{BTN}; background: #111111; color: #ffffff">Help me choose</a><a href="Engineer.dc.html" style="{BTN}; background: #D92D0C; color: #ffffff">Talk to an engineer</a></div>
    </div>
  </section>'''
    js = r'''
class Component extends DCLogic {
  constructor(props) { super(props); this.state = { pick: ['xrf', 'cobra10', 'hydra9'] }; }
  renderVals() {
    var self = this, st = this.state;
    var opts = D.keys.map(function (k) { return { key: k, name: D.m[k].name }; });
    var cols = st.pick.map(function (k, i) { var m = D.m[k]; return { key: k, options: opts, name: m.name, img: m.img, href: m.href,
      pick: function (e) { var p = self.state.pick.slice(); p[i] = e.target.value; self.setState({ pick: p }); } }; });
    var bar = function (n) { return [1, 2, 3].map(function (i) { return { style: 'height: 8px; border-radius: 999px; background: ' + (i <= n ? '#E7310E' : '#dcdce1') }; }); };
    return {
      cols: cols,
      rows: D.rows.map(function (r) { return { label: r[0], cells: st.pick.map(function (k) { return { text: D.m[k][r[1]] }; }) }; }),
      bars: [
        { label: 'Engraving', cells: st.pick.map(function (k) { var m = D.m[k]; return { bars: bar(m.eng), text: m.engLabel, aria: 'Engraving ' + m.eng + ' of 3' }; }) },
        { label: 'Cutting', cells: st.pick.map(function (k) { var m = D.m[k]; return { bars: bar(m.cut), text: m.cutLabel, aria: 'Cutting ' + m.cut + ' of 3' }; }) }
      ]
    };
  }
}'''
    return chrome.page('Compare machines | OneLaser', body, script({'$preview': {'width': 1440, 'height': 2300}}, js, {'keys': keys, 'm': M, 'rows': rows}))

# ------------------------------- FINANCING -------------------------------
def financing():
    opts = [
        ('Shop Pay Installments', 'Anyone, at checkout', 'Split your purchase into monthly payments right at checkout. Provided by Affirm’s lending partners and subject to an eligibility check.', [('3 / 6 / 12', 'monthly payments'), ('0–36%', 'APR'), ('Checkout', 'no separate application')], None, 'Choose it at checkout'),
        ('OneLaser Subsidy Loan', 'Small businesses', '$0 down, deferred payments and an interest rate subsidy, so you can grow while keeping your cash reserves.', [('$0', 'down payment'), ('3 mo', 'payment-free start'), ('60 mo', 'longest term'), ('Up to 7%', 'interest subsidy')], 'https://www.1laser.com/pages/onelaser-loan-form', 'Apply for the OneLaser loan'),
        ('ClickLease', 'Businesses, any credit', 'Lease to own with $0 down and a small signing fee. Approval in minutes, even with imperfect credit.', [('$0', 'down + signing fee'), ('Minutes', 'to approval'), ('12–28%+', 'typical APR')], 'https://www.clicklease.com/partner/onelaser', 'Apply with ClickLease'),
        ('First Citizens Bank', 'Established businesses', 'Equipment finance with competitive rates, custom terms and one point of contact from application to funding.', [('600+', 'FICO score'), ('2 yrs+', 'in business'), ('$5,000', 'minimum amount')], 'https://kraftengineeringcorp.firstcitizensef.com/', 'Apply with First Citizens Bank'),
    ]
    cards = ''
    for n, who, pitch, facts, url, lab in opts:
        fx = ''.join(f'<div style="display: flex; flex-direction: column; gap: 2px"><span style="font-size: 20px; font-weight: 800">{a}</span><span style="font-size: 12px; {GREY}">{b}</span></div>' for a, b in facts)
        cta = (f'<a href="{url}" target="_blank" rel="noopener" style="{BTN}; min-height: 46px; font-size: 15px; background: #111111; color: #ffffff; align-self: flex-start">{lab} ↗</a>' if url
               else f'<span style="display: inline-flex; align-items: center; gap: 8px; font-size: 15px; font-weight: 700; color: #1d6b2a">{chrome.icon_svg(CHK, 18, "#1d6b2a", 2.4)}{lab}</span>')
        cards += f'''
      <div style="border: 1px solid #e6e6ea; border-radius: 20px; padding: 28px; display: flex; flex-direction: column; gap: 16px">
        <div><span style="font-size: 12px; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; color: #c9290b">{who}</span><h2 style="{H2}; font-size: 24px; margin-top: 6px">{n}</h2></div>
        <p style="margin: 0; font-size: 15px; line-height: 1.55; color: #3f3f46">{pitch}</p>
        <div style="display: grid; grid-template-columns: repeat({len(facts)}, minmax(0, 1fr)); gap: 12px; padding: 16px 0; border-top: 1px solid #ededf0; border-bottom: 1px solid #ededf0">{fx}</div>
        {cta}
      </div>'''
    faqs = [('Does applying affect my credit?', 'Each lender sets its own check. Ask the lender before you apply. [Team to confirm wording per lender]'),
            ('Can I pay off a loan early?', 'Yes. A small prepayment fee (typically 3%) may apply, depending on the lender’s terms.'),
            ('Is there a minimum for the interest subsidy?', 'Yes. The minimum equipment purchase is $5,000. Purchases above $10,000 get the maximum 7% interest subsidy.'),
            ('Can I use Section 179?', 'With an equipment finance agreement or a $1-residual lease you may be able to depreciate the machine in one year. Ask your tax advisor.')]
    fq = ''.join(f'<details style="border-top: 1px solid #e6e6ea; padding: 18px 0"><summary style="font-size: 16px; font-weight: 700; cursor: pointer">{q}</summary><p style="margin: 10px 0 0; font-size: 15px; line-height: 1.6; color: #3f3f46">{a}</p></details>' for q, a in faqs)
    body = f'''
  <section style="background: #f5f5f7">
    <div style="{WRAP}; padding-top: 64px; padding-bottom: 56px; display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 1fr); gap: 56px; align-items: center">
      <div style="display: flex; flex-direction: column; gap: 16px">
        <span style="font-size: 13px; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #c9290b">Financing</span>
        <h1 style="{H1}; font-size: 60px">Pay over time</h1>
        <p style="margin: 0; font-size: 18px; line-height: 1.55; {GREY}">Four ways to spread the cost, from installments at checkout to $0-down business loans. Pick the one that fits how you’re buying.</p>
      </div>
      <div style="background: #ffffff; border-radius: 20px; padding: 28px; display: flex; flex-direction: column; gap: 16px">
        <h2 style="{H2}; font-size: 20px">Estimate a monthly payment</h2>
        <label style="display: flex; flex-direction: column; gap: 6px; font-size: 14px; font-weight: 600">Machine
          <select onChange="{{{{ setMachine }}}}" value="{{{{ machine }}}}" style="border: 1px solid #d4d4da; border-radius: 12px; padding: 0 14px; min-height: 46px; font-family: inherit; font-size: 15px; background: #ffffff; color: #111111">
            <sc-for list="{{{{ machines }}}}" as="m" hint-placeholder-count="9"><option value="{{{{ m.key }}}}">{{{{ m.label }}}}</option></sc-for>
          </select></label>
        <div style="display: flex; flex-direction: column; gap: 6px"><span style="font-size: 14px; font-weight: 600">Term</span>
          <div style="display: flex; gap: 8px; flex-wrap: wrap"><sc-for list="{{{{ terms }}}}" as="t" hint-placeholder-count="5"><button onClick="{{{{ t.pick }}}}" aria-pressed="{{{{ t.pressed }}}}" style="{{{{ t.style }}}}">{{{{ t.label }}}}</button></sc-for></div></div>
        <div style="display: flex; align-items: baseline; gap: 8px; padding-top: 8px; border-top: 1px solid #ededf0"><span style="font-size: 40px; font-weight: 800">{{{{ monthly }}}}</span><span style="font-size: 15px; {GREY}">/mo for {{{{ months }}}} months</span></div>
        <span style="font-size: 13px; line-height: 1.5; {GREY}">Estimate at 15% APR on {{{{ priceText }}}}, total {{{{ totalText }}}}. Your rate and terms are set by the lender.</span>
      </div>
    </div>
  </section>
  <section style="{WRAP}; padding-top: 64px; padding-bottom: 56px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px">{cards}
  </section>
  <section style="{WRAP}; padding-bottom: 64px; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 56px">
    <div style="display: flex; flex-direction: column; gap: 14px">
      <h2 style="{H2}; font-size: 26px">How ClickLease works</h2>
      <ol style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 10px; font-size: 15px; line-height: 1.55; color: #3f3f46">
        <li>Apply with ClickLease and get a decision.</li><li>A OneLaser sales rep emails your approval and next steps.</li><li>Choose your products with the rep, who prepares a quote for ClickLease.</li><li>ClickLease sends the documents to sign.</li><li>Once ClickLease pays OneLaser, we process and ship your order.</li>
      </ol>
    </div>
    <div><h2 style="{H2}; font-size: 26px; margin-bottom: 8px">Questions</h2>{fq}</div>
  </section>
  <section style="{WRAP}; padding-bottom: 56px"><p style="margin: 0; font-size: 12px; line-height: 1.6; {GREY}">Shop Pay Installments are subject to an eligibility check and provided by Affirm’s lending partners. Example: an $800 purchase could be split into 12 monthly payments of $72.21 at 15% APR, or 4 interest-free payments of $200 every 2 weeks. Rates from 0% to 36% APR; a down payment may be required. <a href="https://www.affirm.com/disclosures" target="_blank" rel="noopener" style="color: #5d5d64">Affirm lending disclosures</a> · <a href="https://www.affirm.com/licenses" target="_blank" rel="noopener" style="color: #5d5d64">State notices to consumers</a></p></section>''' + HELP
    keys = ['xrf', 'vertigo', 'cobra8', 'cobra10', 'cobra14', 'hydra7', 'hydra9', 'hydra13', 'hydra16']
    ms = [{'key': k, 'label': P[k]['name'] + ' · from ' + money(min(c['price'] for c in P[k]['configs'])), 'price': min(c['price'] for c in P[k]['configs'])} for k in keys]
    js = r'''
class Component extends DCLogic {
  constructor(props) { super(props); this.state = { m: 'xrf', n: 24 }; }
  renderVals() {
    var self = this, st = this.state;
    var m = D.ms.filter(function (x) { return x.key === st.m; })[0];
    var r = 0.15 / 12, n = st.n, pay = m.price * r / (1 - Math.pow(1 + r, -n));
    return {
      machines: D.ms, machine: st.m, setMachine: function (e) { self.setState({ m: e.target.value }); },
      terms: [12, 24, 36, 48, 60].map(function (t) { var on = t === st.n; return { label: t + ' mo', pressed: on ? 'true' : 'false', pick: function () { self.setState({ n: t }); },
        style: 'min-height: 40px; padding: 0 14px; border-radius: 999px; font-family: inherit; font-size: 14px; font-weight: 600; cursor: pointer; ' + (on ? 'background: #111111; color: #ffffff; border: 0' : 'background: #ffffff; color: #111111; border: 1px solid #d4d4da') }; }),
      monthly: money(Math.round(pay * 100) / 100), months: String(n), priceText: money(m.price), totalText: money(Math.round(pay * n * 100) / 100)
    };
  }
}'''
    return chrome.page('Financing | OneLaser', body, script({'$preview': {'width': 1440, 'height': 2600}}, js, {'ms': ms}))

# ------------------------------- SEARCH -------------------------------
def search():
    mach = [{'name': P['hydra9']['name'], 'href': 'Product-Hydra9.dc.html', 'img': P['hydra9']['img'], 'sub': P['hydra9']['best'] + ' · ' + P['hydra9']['areaSpec'], 'price': 'From ' + money(min(c['price'] for c in P['hydra9']['configs']))}]
    acc = [ITEMS[k] for k in ('glass-tube', 'hydra-lens-tube', 'ol-chiller', 'expander')]
    help_ = [('Hydra Gen2 setup guide', 'Unboxing to first cut, step by step.', 'Support.dc.html'), ('Hydra 9 Gen2 warranty', '3 yr mechanical · 2 yr electrical · 1 yr optical and power-source parts.', 'Support.dc.html'), ('Talk to an engineer about the Hydra 9', 'Book a call or call (626) 800-4130.', 'Engineer.dc.html')]
    hl = ''.join(f'<a href="{h}" style="display: flex; flex-direction: column; gap: 4px; padding: 18px 0; border-top: 1px solid #e6e6ea; text-decoration: none"><span style="font-size: 16px; font-weight: 700">{t}</span><span style="font-size: 14px; {GREY}">{d}</span></a>' for t, d, h in help_)
    mc = ''.join(f'''<a href="{m['href']}" style="text-decoration: none; color: #111111; border: 1px solid #ededf0; border-radius: 20px; overflow: hidden; display: grid; grid-template-columns: 320px 1fr">
          <span style="background: #f5f5f7; display: flex; align-items: center; justify-content: center; padding: 20px"><img src="{m['img']}" alt="" style="max-width: 100%; max-height: 200px; object-fit: contain"></span>
          <span style="padding: 28px; display: flex; flex-direction: column; gap: 8px; justify-content: center"><span style="font-family: Archivo, Inter, sans-serif; font-size: 28px; font-weight: 900; text-transform: uppercase">{m['name']}</span><span style="font-size: 15px; {GREY}">{m['sub']}</span><span style="font-size: 18px; font-weight: 800">{m['price']}</span><span style="margin-top: 6px; font-size: 15px; font-weight: 700; color: #c9290b">View machine →</span></span>
        </a>''' for m in mach)
    body = f'''
  <section style="{WRAP}; padding-top: 48px; padding-bottom: 24px; display: flex; flex-direction: column; gap: 20px">
    <form role="search" style="display: flex; gap: 8px; border: 1.5px solid #111111; border-radius: 999px; padding: 6px 6px 6px 22px; align-items: center; max-width: 760px">
      {chrome.icon_svg('M11 3.5a7.5 7.5 0 1 1 0 15 7.5 7.5 0 0 1 0-15zM20.5 20.5l-4.2-4.2', 22, '#111111', 1.8)}
      <input value="hydra 9" aria-label="Search the store" style="flex: 1; border: 0; outline: none; font-family: inherit; font-size: 18px; min-height: 44px">
      <button type="button" style="min-height: 44px; padding: 0 22px; border-radius: 999px; border: 0; background: #111111; color: #ffffff; font-family: inherit; font-size: 15px; font-weight: 700">Search</button>
    </form>
    <p style="margin: 0; font-size: 15px; {GREY}">8 results for “hydra 9”</p>
    <nav aria-label="Result types" style="display: flex; gap: 8px">
      <sc-for list="{{{{ tabs }}}}" as="t" hint-placeholder-count="4"><button onClick="{{{{ t.pick }}}}" aria-pressed="{{{{ t.pressed }}}}" style="{{{{ t.style }}}}">{{{{ t.label }}}}</button></sc-for>
    </nav>
  </section>
  <sc-if value="{{{{ showM }}}}" hint-placeholder-val="{{{{ true }}}}"><section style="{WRAP}; padding-bottom: 40px; display: flex; flex-direction: column; gap: 16px"><h2 style="{H2}; font-size: 22px">Machines</h2>{mc}</section></sc-if>
  <sc-if value="{{{{ showA }}}}" hint-placeholder-val="{{{{ true }}}}"><section style="{WRAP}; padding-bottom: 40px; display: flex; flex-direction: column; gap: 16px"><div style="display: flex; justify-content: space-between; align-items: baseline"><h2 style="{H2}; font-size: 22px">Parts and accessories for Hydra 9</h2><a href="Fits-hydra.dc.html" style="font-size: 15px; font-weight: 700; text-decoration: none">All Hydra accessories →</a></div><div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 20px">{''.join(icard(j) for j in acc)}</div></section></sc-if>
  <sc-if value="{{{{ showH }}}}" hint-placeholder-val="{{{{ true }}}}"><section style="{WRAP}; padding-bottom: 72px; display: flex; flex-direction: column; gap: 8px; max-width: 900px"><h2 style="{H2}; font-size: 22px; margin-bottom: 8px">Help and guides</h2>{hl}</section></sc-if>'''
    js = r'''
class Component extends DCLogic {
  constructor(props) { super(props); this.state = { t: 'all' }; }
  renderVals() {
    var self = this, t = this.state.t;
    var tabs = [['all', 'All · 8'], ['m', 'Machines · 1'], ['a', 'Accessories · 4'], ['h', 'Help · 3']];
    return {
      tabs: tabs.map(function (x) { var on = x[0] === t; return { label: x[1], pressed: on ? 'true' : 'false', pick: function () { self.setState({ t: x[0] }); },
        style: 'min-height: 40px; padding: 0 16px; border-radius: 999px; font-family: inherit; font-size: 14px; font-weight: 600; cursor: pointer; ' + (on ? 'background: #111111; color: #ffffff; border: 0' : 'background: #ffffff; color: #111111; border: 1px solid #d4d4da') }; }),
      showM: t === 'all' || t === 'm', showA: t === 'all' || t === 'a', showH: t === 'all' || t === 'h'
    };
  }
}'''
    return chrome.page('Search: hydra 9 | OneLaser', body, script({'$preview': {'width': 1440, 'height': 2100}}, js))

if __name__ == '__main__':
    for n, f in [('Cart', cart), ('Compare', compare), ('Financing', financing), ('Search', search)]:
        open(OUT + n + '.dc.html', 'w').write(f())
    print('ok')
