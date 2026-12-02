# Slide-out cart shared by product pages. Needs renderVals keys: cartOpen, closeCart, dr (object).
X = 'M6 6l12 12M18 6 6 18'
CHECK = 'M5 12.5l4.5 4.5L19 7.5'
def markup():
    return '''
  <sc-if value="{{ cartOpen }}" hint-placeholder-val="{{ false }}">
    <div style="position: fixed; top: 0; right: 0; bottom: 0; left: 0; z-index: 100">
      <div onClick="{{ closeCart }}" style="position: absolute; top: 0; right: 0; bottom: 0; left: 0; background: rgba(17,17,17,.45)"></div>
      <aside role="dialog" aria-label="Your cart" style="position: absolute; top: 0; right: 0; bottom: 0; width: 440px; max-width: 100%; background: #ffffff; display: flex; flex-direction: column; box-shadow: -16px 0 40px rgba(0,0,0,.18); font-family: Inter, system-ui, sans-serif; color: #111111">
        <div style="display: flex; justify-content: space-between; align-items: center; padding: 20px 24px; border-bottom: 1px solid #ededf0">
          <span style="display: flex; gap: 10px; align-items: center; font-size: 16px; font-weight: 700"><span style="width: 26px; height: 26px; border-radius: 999px; background: #1d6b2a; display: flex; align-items: center; justify-content: center"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="''' + CHECK + '''"></path></svg></span>Added to your cart</span>
          <button onClick="{{ closeCart }}" aria-label="Close cart" style="background: none; border: 0; padding: 8px; cursor: pointer; display: flex"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#111111" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="''' + X + '''"></path></svg></button>
        </div>
        <div style="flex: 1; overflow: auto; padding: 20px 24px; display: flex; flex-direction: column; gap: 22px">
          <div style="display: flex; gap: 14px; align-items: center">
            <span style="width: 76px; height: 76px; flex: none; border-radius: 12px; background: #f5f5f7; display: flex; align-items: center; justify-content: center; overflow: hidden">
              <sc-if value="{{ dr.hasImg }}" hint-placeholder-val="{{ true }}"><img src="{{ dr.img }}" alt="" style="max-width: 100%; max-height: 100%; object-fit: contain"></sc-if>
              <sc-if value="{{ dr.noImg }}" hint-placeholder-val="{{ false }}"><svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#E7310E" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{{ dr.icon }}"></path></svg></sc-if>
            </span>
            <span style="flex: 1; display: flex; flex-direction: column; gap: 3px"><span style="font-size: 15px; font-weight: 700">{{ dr.name }}</span><span style="font-size: 13px; color: #5d5d64">{{ dr.sub }}</span></span>
            <span style="font-size: 15px; font-weight: 700">{{ dr.price }}</span>
          </div>
          <sc-if value="{{ dr.hasAddons }}" hint-placeholder-val="{{ true }}">
            <div style="display: flex; flex-direction: column; gap: 10px">
              <span style="font-size: 13px; font-weight: 700; letter-spacing: .06em; text-transform: uppercase; color: #5d5d64">Pairs well with it</span>
              <sc-for list="{{ dr.addons }}" as="a" hint-placeholder-count="3">
                <div style="display: flex; gap: 12px; align-items: center; border: 1px solid #ededf0; border-radius: 12px; padding: 10px 12px">
                  <a href="{{ a.href }}" style="flex: 1; display: flex; flex-direction: column; gap: 2px; text-decoration: none"><span style="font-size: 14px; font-weight: 600">{{ a.name }}</span><span style="font-size: 13px; color: #5d5d64">{{ a.price }}</span></a>
                  <button onClick="{{ a.toggle }}" aria-pressed="{{ a.pressed }}" style="{{ a.style }}">{{ a.label }}</button>
                </div>
              </sc-for>
            </div>
          </sc-if>
        </div>
        <div style="border-top: 1px solid #ededf0; padding: 18px 24px 22px; display: flex; flex-direction: column; gap: 10px">
          <div style="display: flex; justify-content: space-between; font-size: 16px; font-weight: 800"><span>Subtotal</span><span>{{ dr.subtotal }}</span></div>
          <span style="font-size: 13px; color: #5d5d64; line-height: 1.45">{{ dr.ship }}</span>
          <span style="font-size: 13px; color: #5d5d64; line-height: 1.45">30-day returns. A 25% restocking fee applies unless the item is defective, and shipping isn’t refunded. <a href="Returns.dc.html" style="color: #5d5d64; font-weight: 600">How returns work</a></span>
          <a href="ThankYou.dc.html" style="margin-top: 6px; display: flex; align-items: center; justify-content: center; min-height: 52px; border-radius: 999px; background: #111111; color: #ffffff; text-decoration: none; font-size: 16px; font-weight: 700">Check out</a>
          <div class="mkeep" style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px">
            <a href="ThankYou.dc.html" style="display: flex; align-items: center; justify-content: center; min-height: 44px; border-radius: 10px; background: #5a31f4; color: #ffffff; text-decoration: none; font-size: 14px; font-weight: 700">Shop Pay</a>
            <a href="ThankYou.dc.html" style="display: flex; align-items: center; justify-content: center; min-height: 44px; border-radius: 10px; background: #ffc439; color: #111111; text-decoration: none; font-size: 14px; font-weight: 700">PayPal</a>
            <a href="ThankYou.dc.html" style="display: flex; align-items: center; justify-content: center; min-height: 44px; border-radius: 10px; background: #111111; color: #ffffff; text-decoration: none; font-size: 14px; font-weight: 700">Apple Pay</a>
          </div>
          <a href="Cart.dc.html" style="text-align: center; font-size: 14px; font-weight: 700; padding-top: 4px">View cart</a>
        </div>
      </aside>
    </div>
  </sc-if>'''
# JS helper: call drawerVals(self, base) where base = {name, sub, price(number), img, icon, addons:[{id,name,price,href}], ship}
JS = r'''
function money(x) { var s = x.toFixed(2).replace(/\B(?=(\d{3})+(?!\d))/g, ','); return '$' + (s.slice(-3) === '.00' ? s.slice(0, -3) : s); }
function drawerVals(self, b) {
  var added = self.state.added || {};
  var total = b.price;
  var adds = (b.addons || []).map(function (a) {
    var on = !!added[a.id]; if (on) total += a.price;
    return { name: a.name, price: money(a.price), href: a.href, pressed: on ? 'true' : 'false', label: on ? 'Added' : 'Add',
      style: 'flex: none; min-width: 72px; min-height: 36px; border-radius: 999px; font-family: inherit; font-size: 13px; font-weight: 700; cursor: pointer; ' + (on ? 'background: #1d6b2a; color: #ffffff; border: 0' : 'background: #ffffff; color: #111111; border: 1.5px solid #111111'),
      toggle: function () { var n = Object.assign({}, self.state.added || {}); n[a.id] = !n[a.id]; self.setState({ added: n }); } };
  });
  return { hasImg: !!b.img, noImg: !b.img, img: b.img || '', icon: b.icon || '', name: b.name, sub: b.sub, price: money(b.price),
    hasAddons: adds.length > 0, addons: adds, subtotal: money(total), ship: b.ship };
}
'''
