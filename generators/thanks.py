import sys; sys.path.insert(0, '/home/claude/design/gen')
from menu import C, ICON
B = '/_blob/'
I = {
 'check': 'M5 12.5l4.5 4.5L19 7.5',
 'crate': 'M3.5 7.5 12 3l8.5 4.5v9L12 21l-8.5-4.5zM3.5 7.5 12 12l8.5-4.5M12 12v9',
 'truck': 'M2.5 6.5h11v9h-11zM13.5 9.5h4l3 3v3h-7z' + C(6.5, 18, 1.8) + C(17, 18, 1.8),
 'phone': 'M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z',
 'home': 'M3 10.5 12 3l9 7.5V21H3zM9.5 21v-6h5v6',
 'camera': 'M3 8h4l2-3h6l2 3h4v11H3z' + C(12, 13, 3.5),
 'clip': 'M9 3.5h6v3H9zM7 5H5.5v15.5h13V5H17M8.5 13l2.5 2.5 4.5-4.5',
 'eye': 'M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z' + C(12, 12, 3),
 'pin': 'M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z' + C(12, 9.5, 2.5),
 'wind': 'M3 8h11a3 3 0 1 0-3-3M3 12h16a3 3 0 1 1-3 3M3 16h7',
 'soft': ICON['software'],
 'play': 'M4 4.5h16a1 1 0 0 1 1 1v13a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1v-13a1 1 0 0 1 1-1zM10 9l5 3-5 3z',
 'shield': 'M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6zM8.5 12l2.5 2.5 4.5-4.5',
 'alert': ICON['alert'],
 'bag': 'M5 8h14l-1 13H6zM9 8V6a3 3 0 0 1 6 0v2',
}
def svg(k, s=20, c='#E7310E', w=1.8):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{I[k]}"></path></svg>'
def disc(k, box=40, bg='#f5f5f7', s=20, c='#E7310E'):
    return f'<span style="width: {box}px; height: {box}px; flex: none; border-radius: 999px; background: {bg}; display: flex; align-items: center; justify-content: center">{svg(k, s, c)}</span>'
def tag(ours):
    if ours:
        st, tx = 'background: #fdeeea; color: #b3260a; border: 1px solid #f6c9bd', 'OneLaser app block'
    else:
        st, tx = 'background: #ffffff; color: #5d5d64; border: 1px solid #d9d9de', 'Shopify standard'
    return (f'\n      <sc-if value="{{{{ labels }}}}" hint-placeholder-val="{{{{ true }}}}"><span style="position: absolute; top: -11px; right: 16px; font-size: 11px; font-weight: 700; letter-spacing: .02em; padding: 3px 9px; border-radius: 999px; {st}">{tx}</span></sc-if>')
def card(inner, ours, extra=''):
    return f'\n    <section style="position: relative; border: 1px solid #e6e6ea; border-radius: 16px; padding: 24px; {extra}">{tag(ours)}{inner}\n    </section>'
H2 = 'margin: 0; font-family: Archivo, Inter, sans-serif; font-size: 20px; font-weight: 800; letter-spacing: -0.01em'
GREY = 'color: #5d5d64'

# ---------- left column ----------
hero = (f'\n    <div style="position: relative; display: flex; gap: 16px; align-items: center; padding-top: 4px">{tag(False)}'
        f'<span style="width: 52px; height: 52px; flex: none; border-radius: 999px; border: 2px solid #111111; display: flex; align-items: center; justify-content: center">{svg("check", 26, "#111111", 2.4)}</span>'
        f'<div><div style="font-size: 14px; {GREY}">Confirmation #OL-10427</div><h1 style="margin: 2px 0 0; font-family: Archivo, Inter, sans-serif; font-size: 30px; font-weight: 900; text-transform: uppercase; letter-spacing: -0.01em">Thank you, Jamie!</h1></div></div>')

confirmed = card(
    '\n      <h2 style="margin: 0 0 6px; font-size: 17px; font-weight: 700">Your order is confirmed</h2>'
    f'\n      <p style="margin: 0; font-size: 14px; line-height: 1.55; {GREY}">We’ve emailed your receipt to jamie@example.com. You’ll get shipping and delivery updates by email and text.</p>', False)

steps = [
    ('check', 'Order confirmed', 'Your receipt is in your inbox.', 'Today', True),
    ('crate', 'Packed and crated', 'Your XRF is processed and crated for freight at our U.S. warehouse.', '3–5 business days', False),
    ('truck', 'Shipped', 'We email the freight carrier’s name and your tracking number.', 'Usually within 48 hours', False),
    ('phone', 'The carrier calls you', 'They phone (512) 555-0142 to book a delivery window. Pick up unknown numbers that week.', '[1–2 days before]', False),
    ('home', 'Delivery day', 'Someone must be there to receive it. Inspect the crate before you sign; see the checklist below.', 'About 3–14 business days', False),
]
rows = ''
for n, (ic, t, d, when, done) in enumerate(steps):
    last = n == len(steps) - 1
    dot = (f'<span style="width: 40px; height: 40px; flex: none; border-radius: 999px; background: #D92D0C; display: flex; align-items: center; justify-content: center">{svg(ic, 20, "#ffffff", 2.2)}</span>' if done
           else f'<span style="width: 40px; height: 40px; flex: none; border-radius: 999px; background: #ffffff; border: 1.5px solid #d9d9de; box-sizing: border-box; display: flex; align-items: center; justify-content: center">{svg(ic, 19, "#5d5d64", 1.8)}</span>')
    line = '' if last else '<span style="flex: 1; width: 2px; background: #e6e6ea; margin: 4px 0"></span>'
    rows += (f'\n        <li style="display: flex; gap: 16px">'
             f'<span style="display: flex; flex-direction: column; align-items: center">{dot}{line}</span>'
             f'<span style="flex: 1; display: flex; justify-content: space-between; gap: 16px; padding: 8px 0 {0 if last else 22}px">'
             f'<span style="display: flex; flex-direction: column; gap: 3px"><span style="font-size: 15px; font-weight: 700{"; color: #c9290b" if done else ""}">{t}</span><span style="font-size: 14px; line-height: 1.5; {GREY}">{d}</span></span>'
             f'<span style="font-size: 13px; font-weight: 600; white-space: nowrap; {"color: #c9290b" if done else GREY}">{when}</span></span></li>')
timeline = card(f'\n      <h2 style="{H2}">What happens next</h2>'
                f'\n      <p style="margin: 6px 0 20px; font-size: 14px; {GREY}">Your XRF ships by freight, not by parcel. Here’s the whole trip.</p>'
                f'\n      <ol style="list-style: none; margin: 0; padding: 0">{rows}\n      </ol>', True)

checks = [
    ('eye', 'Walk around the crate', 'Look for dents, holes, broken boards or wet spots before the driver leaves.'),
    ('clip', 'Count the pieces', 'Match the boxes to the number on the delivery receipt.'),
    ('alert', 'Write damage on the receipt', 'Note it before you sign, e.g. “crate damaged.” A receipt signed clean makes a claim much harder.'),
    ('camera', 'Take photos and send them to us', 'Photos or video of the crate and the signed receipt, right away. Keep all packaging.'),
]
cl = ''.join(f'\n        <li style="display: flex; gap: 14px; align-items: flex-start">{disc(k, 36, "#ffffff", 18)}<span style="display: flex; flex-direction: column; gap: 2px; padding-top: 2px"><span style="font-size: 15px; font-weight: 700">{t}</span><span style="font-size: 14px; line-height: 1.5; color: #3f3f46">{d}</span></span></li>' for k, t, d in checks)
inspect = card(f'\n      <div style="display: flex; align-items: center; gap: 10px">{svg("alert", 22, "#D92D0C", 2)}<h2 style="{H2}">Before you sign for the crate</h2></div>'
               f'\n      <ul style="list-style: none; margin: 18px 0 0; padding: 0; display: grid; grid-template-columns: 1fr 1fr; gap: 18px 24px">{cl}\n      </ul>', True, 'background: #f5f5f7; border-color: #f5f5f7')

prep = [
    ('pin', 'Pick the spot', 'A sturdy table near a power outlet and a window, with room to open the lid. The XRF is air-cooled, so no chiller to plan for.', None),
    ('wind', 'Plan for smoke', 'Run the exhaust hose out a window, or filter it indoors with a fume extractor.', ('See fume extractors', 'Acc-fume.dc.html')),
    ('soft', 'Install your software', 'Works with LightBurn, MakerBoost AI or RDWorks on Windows and macOS. Download LightBurn now; your Pro license is on this order.', ('Download LightBurn ↗', 'https://lightburnsoftware.com/')),
    ('play', 'Watch the setup guide', 'Unboxing to first engrave, step by step for the XRF.', ('XRF setup guides', 'Support.dc.html')),
]
pc = ''
for k, t, d, l in prep:
    link = f'<a href="{l[1]}"' + (' target="_blank" rel="noopener"' if l[1].startswith('http') else '') + f' style="margin-top: auto; font-size: 14px; font-weight: 700; color: #c9290b; text-decoration: none">{l[0]} →</a>' if l else ''
    pc += (f'\n        <div style="border: 1px solid #ededf0; border-radius: 14px; padding: 18px; display: flex; flex-direction: column; gap: 10px">{disc(k)}'
           f'<span style="font-size: 15px; font-weight: 700">{t}</span><span style="font-size: 14px; line-height: 1.5; {GREY}">{d}</span>{link}</div>')
ready = card(f'\n      <h2 style="{H2}">Get ready while you wait</h2>'
             f'\n      <div style="margin-top: 18px; display: grid; grid-template-columns: 1fr 1fr; gap: 12px">{pc}\n      </div>', True)

help_ = (f'\n    <section style="position: relative; background: #111111; color: #ffffff; border-radius: 16px; padding: 28px">{tag(True)}'
         f'\n      <h2 style="{H2}; color: #ffffff">Help from an engineer on day one</h2>'
         f'\n      <p style="margin: 8px 0 20px; font-size: 14px; line-height: 1.55; color: #c9c9cf">Stuck on setup, focus or your first settings? Talk to OneLaser’s support engineers. [Support hours, PT]</p>'
         f'\n      <div style="display: flex; gap: 12px; flex-wrap: wrap">'
         f'<a href="Engineer.dc.html" style="display: inline-flex; align-items: center; gap: 8px; min-height: 48px; padding: 0 22px; border-radius: 999px; background: #D92D0C; color: #ffffff; font-size: 15px; font-weight: 700; text-decoration: none">Talk to an engineer</a>'
         f'<a href="tel:+16268004130" style="display: inline-flex; align-items: center; gap: 8px; min-height: 48px; padding: 0 22px; border-radius: 999px; border: 1.5px solid #ffffff; color: #ffffff; font-size: 15px; font-weight: 700; text-decoration: none">{svg("phone", 16, "#ffffff", 2)}(626) 800-4130</a></div>'
         f'\n      <div style="margin-top: 22px; padding-top: 18px; border-top: 1px solid #2c2c31; display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap; font-size: 14px">'
         f'<span style="display: flex; gap: 10px; align-items: center">{svg("shield", 20, "#ff8a70", 1.9)}<span><b>3-2-1 warranty</b> <span style="color: #c9c9cf">· 3 yr mechanical · 2 yr electrical · 1 yr optical and power-source parts</span></span></span>'
         f'</div>'
         f'\n      <a href="Item-training.dc.html" style="display: inline-block; margin-top: 14px; font-size: 14px; font-weight: 700; color: #ffffff">Want a guided first session? Add 1-on-1 engineer training · $79.99 →</a>'
         f'\n    </section>')

def dl(t, lines):
    return f'<div style="display: flex; flex-direction: column; gap: 4px"><span style="font-size: 14px; font-weight: 700">{t}</span>' + ''.join(f'<span style="font-size: 14px; line-height: 1.45; {GREY}">{x}</span>' for x in lines) + '</div>'
details = card('\n      <h2 style="margin: 0 0 16px; font-size: 17px; font-weight: 700">Order details</h2>'
               '\n      <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px 24px">'
               + dl('Contact information', ['jamie@example.com', '(512) 555-0142'])
               + dl('Payment method', ['Shop Pay · Visa ending in 4242', '$5,085.59'])
               + dl('Shipping address', ['Jamie Rivera', '100 Example St', 'Austin TX 78701', 'United States'])
               + dl('Billing address', ['Same as shipping address'])
               + dl('Shipping method', ['Freight delivery · Free', 'Lift gate requested'])
               + '\n      </div>', False)

actions = (f'\n    <div style="position: relative; display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap; padding-top: 4px">{tag(False)}'
           f'<span style="font-size: 14px; {GREY}">Need help? <a href="Support.dc.html" style="color: #111111; font-weight: 600">Contact us</a></span>'
           f'<a href="Main.dc.html" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 28px; border-radius: 999px; background: #111111; color: #ffffff; font-size: 15px; font-weight: 700; text-decoration: none">Continue shopping</a></div>'
           f'\n    <div style="border-top: 1px solid #e6e6ea; padding-top: 16px; display: flex; gap: 20px; flex-wrap: wrap; font-size: 13px">'
           + ''.join(f'<a href="https://www.1laser.com/{u}" target="_blank" rel="noopener" style="color: #5d5d64">{x}</a>' for x, u in [('Refund policy', 'pages/refund-policy'), ('Shipping policy', 'pages/shipping-policy'), ('Privacy policy', 'policies/privacy-policy'), ('Terms of service', 'policies/terms-of-service')]) + '</div>')

left = hero + confirmed + timeline + inspect + ready + help_ + details + actions

# ---------- order summary ----------
def item(img, name, sub, price, was, qty, pad):
    wasx = f'<span style="font-size: 13px; color: #6a6a71; text-decoration: line-through">{was}</span>' if was else ''
    return (f'\n        <div style="display: flex; gap: 14px; align-items: center">'
            f'<span style="position: relative; width: 64px; height: 64px; flex: none; border-radius: 10px; background: #ffffff; border: 1px solid #e6e6ea; display: flex; align-items: center; justify-content: center">{img}'
            f'<span style="position: absolute; top: -8px; right: -8px; min-width: 22px; height: 22px; border-radius: 999px; background: #111111; color: #ffffff; font-size: 12px; font-weight: 700; display: flex; align-items: center; justify-content: center">{qty}</span></span>'
            f'<span style="flex: 1; display: flex; flex-direction: column; gap: 2px"><span style="font-size: 14px; font-weight: 600">{name}</span><span style="font-size: 13px; {GREY}">{sub}</span></span>'
            f'<span style="display: flex; flex-direction: column; align-items: flex-end">{wasx}<span style="font-size: 14px; font-weight: 600">{price}</span></span></div>')
xrf = f'<img src="{B}5be666997ed26b6bbe5fc6cf30966de3" alt="" style="max-width: 54px; max-height: 54px; object-fit: contain">'
lb = svg('soft', 26, '#E7310E', 1.6)
def row(a, b, strong=False):
    return f'\n        <div style="display: flex; justify-content: space-between; font-size: {16 if strong else 14}px; {"font-weight: 800" if strong else ""}"><span>{a}</span><span>{b}</span></div>'
summary = (f'\n      <div style="position: relative">{tag(False)}<h2 style="margin: 0 0 20px; font-size: 17px; font-weight: 700">Order summary</h2>'
           f'\n      <div style="display: flex; flex-direction: column; gap: 18px">'
           + item(xrf, 'XRF 38W', 'Desktop machine · 38W RF, air-cooled', '$4,499.00', '$5,499.00', 1, 0)
           + item(lb, 'LightBurn Pro license', 'Software license', '$199.00', None, 1, 0)
           + '\n      </div>'
           f'\n      <div style="margin-top: 22px; padding-top: 18px; border-top: 1px solid #dcdce1; display: flex; flex-direction: column; gap: 10px">'
           + row('Subtotal', '$4,698.00') + row('Freight shipping', 'Free') + row('Taxes', '$387.59')
           + '\n      </div>'
           f'\n      <div style="margin-top: 16px; padding-top: 16px; border-top: 1px solid #dcdce1; display: flex; justify-content: space-between; align-items: baseline">'
           f'<span style="font-size: 17px; font-weight: 800">Total</span><span><span style="font-size: 12px; {GREY}; margin-right: 6px">USD</span><span style="font-size: 22px; font-weight: 800">$5,085.59</span></span></div>'
           f'\n      <div style="margin-top: 10px; font-size: 13px; font-weight: 600; color: #c9290b">You saved $1,000.00</div></div>')

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>OneLaser order confirmed</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800;900&amp;family=Inter:wght@400;500;600;700&amp;display=swap">
<style>
body{{margin:0;background:#ffffff}}
a{{color:#111111}}a:hover{{color:#c9290b}}
</style>
</helmet>
<div id="top" style="font-family: Inter, system-ui, sans-serif; color: #111111; background: #ffffff; width: 100%; min-height: 100%">
  <header style="border-bottom: 1px solid #e6e6ea; display: flex">
    <div style="flex: 1 1 58%; display: flex; justify-content: flex-end; padding: 22px 56px">
      <div style="width: 100%; max-width: 640px; display: flex; justify-content: space-between; align-items: center">
        <a href="Main.dc.html" aria-label="OneLaser home" style="display: flex"><img src="{B}d23fee44bd17d5c7ce5f2bea09344bbd" alt="OneLaser" style="height: 22px; width: auto"></a>
        <a href="Main.dc.html" aria-label="Back to store" style="display: flex">{svg("bag", 22, "#111111", 1.8)}</a>
      </div>
    </div>
    <div style="flex: 1 1 42%"></div>
  </header>
  <div style="display: flex; align-items: stretch">
    <main style="flex: 1 1 58%; display: flex; justify-content: flex-end; padding: 40px 56px 64px">
      <div style="width: 100%; max-width: 640px; display: flex; flex-direction: column; gap: 24px">{left}
      </div>
    </main>
    <aside style="flex: 1 1 42%; background: #f5f5f7; border-left: 1px solid #e6e6ea; padding: 40px 56px">
      <div style="max-width: 420px">{summary}
      </div>
    </aside>
  </div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"labels":{{"editor":"enum","options":["on","off"],"default":"on"}},"$preview":{{"width":1440,"height":2500}}}}'>
class Component extends DCLogic {{
  renderVals() {{
    return {{ labels: this.props.labels !== 'off' }};
  }}
}}
</script>
</body>
</html>
'''
open('/home/claude/design/project/ThankYou.dc.html', 'w').write(page)
print(len(page))
