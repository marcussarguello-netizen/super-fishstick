import json, sys
sys.path.insert(0, '/home/claude/design/gen')
import chrome, menu
from chrome import H1, H2, WRAP, GREY
from coll import HELP
from itempage import CHK, TRUCK, RET, HEAD
from pages import script, BTN
OUT = '/home/claude/design/project/'
L = 'https://www.1laser.com/pages/'
I = dict(menu.ICON)
I.update({'truck': TRUCK, 'ret': RET, 'head': HEAD, 'check': CHK,
  'shield': 'M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6zM8.5 12l2.5 2.5 4.5-4.5',
  'clock': menu.C(12, 12, 9) + 'M12 7v5l3 2', 'box': 'M3.5 7.5 12 3l8.5 4.5v9L12 21l-8.5-4.5zM3.5 7.5 12 12l8.5-4.5M12 12v9',
  'pin': 'M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z' + menu.C(12, 9.5, 2.5),
  'camera': 'M3 8h4l2-3h6l2 3h4v11H3z' + menu.C(12, 13, 3.5), 'ticket': 'M3 7.5h18v3a2 2 0 0 0 0 4v3H3v-3a2 2 0 0 0 0-4zM14 7.5v10',
  'card': 'M3 5.5h18v13H3zM3 9.5h18M6.5 15h4', 'star': 'M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8-4.3-4.1 5.9-.9z',
  'users': menu.C(9, 8, 3.5) + 'M2.5 20a6.5 6.5 0 0 1 13 0M16 4.6a3.5 3.5 0 0 1 0 6.8M17.5 14a6.5 6.5 0 0 1 4 6'})
def ic(k, s=22, c='#E7310E', w=1.8): return chrome.icon_svg(I[k], s, c, w)
def disc(k, box=48, s=22): return f'<span style="width: {box}px; height: {box}px; flex: none; border-radius: 999px; background: #f5f5f7; display: flex; align-items: center; justify-content: center">{ic(k, s)}</span>'
def para(t): return f'<p style="margin: 0; font-size: 16px; line-height: 1.65; color: #3f3f46">{t}</p>'
def bullets(items): return '<ul style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 8px; font-size: 16px; line-height: 1.6; color: #3f3f46">' + ''.join(f'<li>{x}</li>' for x in items) + '</ul>'
def todo(t): return f'<span style="background: #fff4e0; color: #7a4b00; border-radius: 6px; padding: 1px 6px; font-size: 14px; font-weight: 600">[{t}]</span>'

def policy(file, title, eyebrow, lead, glance, sections, legal_url, legal_label, related):
    nav = ''.join(f'<a href="#{sid}" style="font-size: 14px; font-weight: 600; color: #3f3f46; text-decoration: none; padding: 6px 0">{h}</a>' for sid, h, _ in sections)
    gl = ''.join(f'''<div style="display: flex; flex-direction: column; gap: 10px; padding: 22px; border-radius: 18px; background: #ffffff; border: 1px solid #ededf0">{disc(k)}<span style="font-size: 24px; font-weight: 800; line-height: 1.15">{v}</span><span style="font-size: 14px; line-height: 1.45; {GREY}">{t}</span></div>''' for k, v, t in glance)
    secs = ''.join(f'''
      <section id="{sid}" style="display: flex; flex-direction: column; gap: 14px; padding-top: 32px; border-top: 1px solid #e6e6ea">
        <h2 style="{H2}; font-size: 24px">{h}</h2>{body}
      </section>''' for sid, h, body in sections)
    rel = ''.join(f'<a href="{h}" style="display: flex; justify-content: space-between; padding: 12px 0; border-top: 1px solid #ededf0; font-size: 15px; font-weight: 600; text-decoration: none">{n}<span aria-hidden="true">→</span></a>' for n, h in related)
    body = f'''
  <div style="{WRAP}; padding-top: 22px">{chrome.crumbs([('Home', 'Main.dc.html'), ('Support', 'Support.dc.html'), (title, None)])}</div>
  <section style="{WRAP}; padding-top: 28px; padding-bottom: 40px; display: flex; flex-direction: column; gap: 16px">
    <span style="font-size: 13px; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #c9290b">{eyebrow}</span>
    <h1 style="{H1}; font-size: 60px">{title}</h1>
    <p style="margin: 0; font-size: 19px; line-height: 1.5; {GREY}; max-width: 760px">{lead}</p>
  </section>
  <section style="background: #f5f5f7">
    <div style="{WRAP}; padding-top: 40px; padding-bottom: 40px; display: flex; flex-direction: column; gap: 18px">
      <h2 style="{H2}; font-size: 18px; letter-spacing: .06em">At a glance</h2>
      <div style="display: grid; grid-template-columns: repeat({len(glance)}, minmax(0, 1fr)); gap: 16px">{gl}</div>
    </div>
  </section>
  <section style="{WRAP}; padding-top: 24px; padding-bottom: 80px; display: grid; grid-template-columns: 260px minmax(0, 1fr); gap: 64px; align-items: start">
    <aside style="position: sticky; top: 24px; display: flex; flex-direction: column; gap: 4px; padding-top: 32px">
      <span style="font-size: 12px; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; {GREY}; margin-bottom: 6px">On this page</span>{nav}
      <a href="{legal_url}" target="_blank" rel="noopener" style="margin-top: 18px; font-size: 14px; font-weight: 700; color: #c9290b; text-decoration: none">{legal_label} ↗</a>
      <div style="margin-top: 22px; padding: 18px; border-radius: 16px; background: #f5f5f7; display: flex; flex-direction: column; gap: 10px">
        <span style="font-size: 15px; font-weight: 700">Questions about this?</span>
        <a href="Engineer.dc.html" style="{BTN}; min-height: 42px; font-size: 14px; padding: 0 16px; background: #D92D0C; color: #ffffff">Talk to us</a>
        <a href="tel:+16268004130" style="font-size: 14px; font-weight: 600">(626) 800-4130</a>
      </div>
    </aside>
    <div style="display: flex; flex-direction: column; gap: 36px; max-width: 760px">{secs}
      <section style="padding-top: 32px; border-top: 1px solid #e6e6ea; display: flex; flex-direction: column; gap: 4px">
        <h2 style="{H2}; font-size: 18px; letter-spacing: .06em; margin-bottom: 8px">Related</h2>{rel}
      </section>
      <p style="margin: 0; font-size: 13px; line-height: 1.6; {GREY}">This page is a plain-English summary. If it differs from the <a href="{legal_url}" target="_blank" rel="noopener" style="color: #5d5d64">full policy</a>, the full policy applies. Last updated {todo('date')}.</p>
    </div>
  </section>''' + HELP
    js = 'class Component extends DCLogic {\n  renderVals() { return {}; }\n}'
    return chrome.page(f'{title} | OneLaser', body, script({'$preview': {'width': 1440, 'height': 3400}}, js))

def kv(rows):
    return '<div style="border: 1px solid #e6e6ea; border-radius: 16px; overflow: hidden">' + ''.join(f'<div style="display: flex; justify-content: space-between; gap: 16px; padding: 12px 18px; font-size: 15px; {"border-top: 1px solid #ededf0" if i else ""}"><span>{k}</span><span style="font-weight: 600; text-align: right">{v}</span></div>' for i, (k, v) in enumerate(rows)) + '</div>'

def shipping():
    machine = [
        ('clock', 'We process your order', 'Orders are processed within 3–5 business days after payment, then usually dispatched within 48 hours. Nothing ships or delivers on weekends or holidays.'),
        ('truck', 'It travels by freight', 'Machines ship by LTL (less-than-truckload) freight. Most deliveries use carriers with lift gate service. You get tracking once it ships.'),
        ('users', 'Be there to receive it', 'Someone must be available to receive and inspect the shipment. Storage, redelivery or holding fees caused by a missed delivery are the customer’s cost.'),
        ('box', 'Inspect, then sign', 'Check the crate before the driver leaves, note any damage on the delivery receipt, and keep all packaging.'),
    ]
    steps = '<ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 16px">' + ''.join(f'<li style="display: flex; gap: 16px; align-items: flex-start">{disc(k, 44, 20)}<span style="display: flex; flex-direction: column; gap: 4px"><span style="font-size: 16px; font-weight: 700">{n + 1}. {t}</span><span style="font-size: 15px; line-height: 1.55; color: #3f3f46">{d}</span></span></li>' for n, (k, t, d) in enumerate(machine)) + '</ol>'
    inspect = bullets(['Walk around the crate before the driver leaves. Look for dents, holes, broken boards or wet spots.',
                       'Write any damage on the delivery receipt before you sign, for example “crate damaged.”',
                       'Keep all packaging. You’ll need it for a claim.',
                       'Report damage right away, ideally while you unbox, with clear photos or video, to <a href="mailto:cs@1laser.com" style="font-weight: 600">cs@1laser.com</a>. OneLaser isn’t liable for transit damage but helps you recover lost or damaged items.'])
    big = bullets(['Hydra 13 and Hydra 16 can’t be delivered curbside.', 'Offloading needs a commercial loading dock or a forklift with extended forks.',
                   'Tight access may need a forklift rental, flatbed tow truck or other unloading help, paid by the customer. Flatbed tow service typically costs $250–$600.',
                   'Rural or remote deliveries may carry a carrier surcharge. We email offloading instructions before dispatch.'])
    acc = bullets(['Accessories and replacement parts ship by USPS, UPS or FedEx, depending on size and location.', 'They have the same 3–5 business day processing time.',
                   'Out-of-stock items go on backorder and ship when available. Some items ship from the manufacturer: FiltraBox fume extractors typically take 3–5 weeks, FiltraBox filters 1–3 weeks.'])
    where = kv([('Lower 48 states', 'Fixed rate · avg. 3–14 business days'), ('Alaska and Hawaii', 'Quoted rate · typically 14 business days'), ('Puerto Rico and U.S. territories', 'No direct shipping'), ('P.O. Boxes, APO and FPO', 'Not available')])
    ocean = kv([('West Coast port', '15–45 days'), ('Central U.S.', '30–60 days'), ('East Coast port', '45–75 days'), ('Canada', '45–50 days'), ('United Kingdom', '50–55 days'), ('Australia', '25–30 days'), ('Europe', '55–60 days')])
    return policy('Shipping.dc.html', 'Shipping', 'Policy · shipping and delivery', 'Machines ship by freight from the U.S. Orders are processed in 3–5 business days, and most freight deliveries come with lift gate service.',
        [('clock', '3–5 days', 'business days to process, then usually dispatched within 48 hours'), ('truck', '3–14 days', 'average delivery in the lower 48, in business days'), ('box', 'Lift gate', 'service on most freight deliveries'), ('pin', 'Fixed rate', 'by size and weight, shown at checkout')],
        [('machines', 'How machine delivery works', steps),
         ('cost', 'What it costs', para(f'Shipping to the lower 48 states is a fixed rate based on the shipment’s size and weight, shown at checkout. Forklift or towing costs aren’t included. Our shipping team confirms any equipment rental fees with you first. {todo("Product pages say freight is free on XRF and VertiGo. The policy doesn’t mention free shipping. Team to confirm and add it here.")}')),
         ('inspect', 'Before you sign for the crate', inspect),
         ('large', 'Hydra 13 and Hydra 16', big),
         ('accessories', 'Accessories and parts', acc),
         ('where', 'Where we ship', where + para('For Alaska and Hawaii, orders come to our warehouse first and ship once the extra freight is paid. Ask <a href="mailto:cs@1laser.com" style="font-weight: 600">cs@1laser.com</a> for an estimate. For U.S. territories, we can help arrange third-party shipping.')),
         ('overseas', 'Overseas orders', para('Overseas orders ship by ocean freight to the nearest major port. We email to confirm the address before shipping, then send tracking when it departs. Allow 1–2 weeks for full tracking updates.') + ocean),
         ('cancel', 'Changes and cancellations', bullets(['Free cancellation within 48 hours of order confirmation. After that, a 25% cancellation fee applies, plus shipping charges if a tracking number was issued.', 'Once an order has shipped with a tracking number, it can’t be canceled.']))],
        L + 'shipping-policy', 'Full shipping policy', [('Returns', 'Returns.dc.html'), ('Warranty', 'Warranty.dc.html'), ('Questions and answers', 'FAQ.dc.html')])

def returns():
    ex = ('<div style="border: 1px solid #e6e6ea; border-radius: 16px; overflow: hidden">'
          '<div style="padding: 14px 20px; background: #f5f5f7; font-size: 14px; font-weight: 700">Example: returning an XRF bought for $4,499 that isn’t defective</div>'
          '<div style="padding: 6px 20px 16px; font-size: 15px">'
          '<div style="display: flex; justify-content: space-between; padding: 10px 0; border-bottom: 1px solid #ededf0"><span>You paid for the machine</span><span style="font-weight: 600">$4,499.00</span></div>'
          '<div style="display: flex; justify-content: space-between; padding: 10px 0; border-bottom: 1px solid #ededf0"><span>25% restocking fee</span><span style="font-weight: 600">−$1,124.75</span></div>'
          f'<div style="display: flex; justify-content: space-between; padding: 10px 0; border-bottom: 1px solid #ededf0"><span>Return freight, at the carrier’s quoted rate</span><span style="font-weight: 600">−{todo("$X")}</span></div>'
          '<div style="display: flex; justify-content: space-between; padding: 12px 0 0; font-size: 17px; font-weight: 800"><span>Your refund</span><span>$3,374.25 − return freight</span></div>'
          f'<p style="margin: 10px 0 0; font-size: 13px; {GREY}">The original shipping charge isn’t refunded. The restocking fee may be adjusted after inspection.</p>'
          '</div></div>')
    how = '<ol style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 10px; font-size: 16px; line-height: 1.6; color: #3f3f46">' + ''.join(f'<li>{x}</li>' for x in [
        'Email <a href="mailto:cs@1laser.com" style="font-weight: 600">cs@1laser.com</a> within 30 days of delivery with your name, order number, the reason, and photos or video of the unit inside and out.',
        'We send you a shipping label or Bill of Lading (BOL). You pay the return shipping, which is deducted from your refund.',
        'Pack it securely. Keep the original crate and packaging for this.',
        'Once it arrives and is inspected, the refund goes to your original payment method, usually within 7 working days. No refund two weeks after we receive it? Contact support.']) + '</ol>'
    return policy('Returns.dc.html', 'Returns', 'Policy · returns and refunds', 'You have 30 days from delivery to return a machine. Here is exactly what comes off the refund, so nothing surprises you later.',
        [('ret', '30 days', 'from the delivery date to start a return'), ('card', '25% fee', 'restocking fee on returns that aren’t for a defect'), ('truck', 'Shipping', 'both ways isn’t refunded'), ('clock', '7 working days', 'to credit your refund after inspection')],
        [('what', 'What you get back', para(f'Returns that aren’t for a defect have a 25% restocking fee, and shipping both ways isn’t refunded.') + ex),
         ('how', 'How to start a return', how),
         ('damaged', 'Arrived damaged or defective?', bullets(['That isn’t a restocking-fee return. Report it right away, ideally while you unbox, with clear photos or video.', 'Damage claims also need our online claim form.', 'Severely damaged or unrepairable units are exchanged for the same model at no cost.', 'Problems found later fall under the <a href="Warranty.dc.html" style="font-weight: 600">warranty</a>.'])),
         ('cancel', 'Cancelling an order', bullets(['Within 48 hours of order confirmation: free.', 'After 48 hours: 25% cancellation fee, plus shipping charges if a tracking number was issued.', 'Pre-orders: we email before dispatch to confirm. After that, changes or cancellations cost only the shipping charges, with no restocking fee.'])),
         ('price', 'Price drop within 48 hours', para('If a product’s price drops within 48 hours of your purchase, send proof of purchase and we refund the difference. This excludes Black Friday, Christmas and other holiday promotions, clearance and open-box items.')),
         ('exceptions', 'What can’t be returned', bullets(['Software and related services: final sale.', 'Third-party brand products (for example PiBurn or FiltraBox): their maker’s return policy applies.', 'Leased or financed equipment: no returns or refunds. An exchange may be possible through the leasing or finance company if you cover the restocking and shipping fees.', 'Anything with customer-caused damage, modifications or aftermarket changes that affect performance.']))],
        L + 'refund-policy', 'Full refund policy', [('Shipping', 'Shipping.dc.html'), ('Warranty', 'Warranty.dc.html'), ('Questions and answers', 'FAQ.dc.html')])

def warranty():
    rows = [('X Series (XRF, XT)', '3 years', '2 years', '1 year', '1 year'), ('Hydra Series', '3 years', '2 years', '1 year', '1 year'),
            ('Cobra', '1 year', '1 year', 'Lenses not covered', '[not stated: team to confirm]'), ('VertiGo', '1 year', '1 year', '1 month', '6 months')]
    th = ''.join(f'<th scope="col" style="text-align: left; padding: 14px 16px; font-size: 13px; letter-spacing: .04em; text-transform: uppercase; {GREY}">{h}</th>' for h in ['Machine', 'Mechanical', 'Electrical', 'Lens and mirror', 'Laser source'])
    tr = ''.join('<tr>' + f'<th scope="row" style="text-align: left; padding: 16px; font-size: 15px; border-top: 1px solid #ededf0">{r[0]}</th>' + ''.join(f'<td style="padding: 16px; font-size: 15px; border-top: 1px solid #ededf0">{todo(c[1:-1]) if c.startswith("[") else c}</td>' for c in r[1:]) + '</tr>' for r in rows)
    table = f'<div style="border: 1px solid #e6e6ea; border-radius: 16px; overflow: hidden"><table style="width: 100%; border-collapse: collapse"><thead style="background: #f5f5f7"><tr>{th}</tr></thead><tbody>{tr}</tbody></table></div>'
    covered = kv([('Mechanical', 'Gantry and rails, Z-axis, axis motors, belt, door hinges and shocks, fans, mirror mounts'), ('Electrical', 'Sensors, motherboard, control panel, camera, ports and cables, WiFi, power switch, E-stop, power supply, LED lights'), ('Optical', 'Laser head, reflective mirrors, focal lens'), ('Laser source', 'Glass CO₂ tube, RF block, laser power source')])
    claim = '<ol style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 10px; font-size: 16px; line-height: 1.6; color: #3f3f46">' + ''.join(f'<li>{x}</li>' for x in [
        'Log into your account and <a href="https://zohodesk.1laser.com/portal/en/newticket" target="_blank" rel="noopener" style="font-weight: 600">open a support ticket</a> with your name, order number, a description and clear photos or video.',
        'Tech support reviews it and may troubleshoot with you first.',
        'If the defect is covered, we repair or replace the part at no charge. Replacement parts ship free by ground within the lower 48 states.',
        'Don’t try repairs or modifications yourself. It can void your coverage.']) + '</ol>'
    return policy('Warranty.dc.html', 'Warranty', 'Policy · warranty', 'Every new OneLaser machine bought on 1laser.com comes with a limited warranty against defects in materials and workmanship. Terms depend on the machine.',
        [('shield', '3-2-1', 'on X Series and Hydra: 3 yr mechanical, 2 yr electrical, 1 yr optics and laser source'), ('clock', 'From fulfillment', 'coverage starts on the date your order is fulfilled'), ('truck', 'Free parts shipping', 'by ground in the lower 48 states')],
        [('coverage', 'Coverage by machine', table + para(f'Only machines bought on 1laser.com are covered, not purchases on Amazon, eBay or other sites. {todo("The About page on 1laser.com says “12-month warranty.” Team to update it to match this table.")}')),
         ('covered', 'What’s covered', covered),
         ('claim', 'How to make a claim', claim),
         ('excluded', 'What isn’t covered', bullets(['Protective cover, access doors, honeycomb bed, debris tray and machine stand. You can buy these through <a href="mailto:sales@1laser.com" style="font-weight: 600">sales@1laser.com</a>.', 'Damage from misuse, neglect, accidents, improper setup or not following the manual.', 'Changes or parts not approved by tech support. Third-party changes that damage the mainboard or electrics void the 2-year electrical coverage.', 'Fire, flood, lightning or an unsuitable environment.', 'Third-party accessories, which follow their maker’s warranty, and software or data problems.'])),
         ('terms', 'Good to know', bullets(['Repairs and replacements don’t extend the warranty period.', 'Keep it maintained: use distilled water or laser coolant, clean the optics and rails with recommended materials, and keep the machine free of debris.', 'Expedited shipping and shipping to Alaska, Hawaii or abroad is the customer’s cost.', f'Bought second-hand? {todo("The policy doesn’t say whether the warranty transfers. Team to confirm.")}']))],
        L + 'warranty-policy', 'Full warranty policy', [('Support', 'Support.dc.html'), ('Returns', 'Returns.dc.html'), ('Questions and answers', 'FAQ.dc.html')])

FAQ = [
  ('buying', 'Choosing a machine', [
    ('Which machine is right for me?', 'Answer a few questions in <a href="Finder.dc.html" style="font-weight: 600">Help me choose</a>, <a href="Compare.dc.html" style="font-weight: 600">compare machines</a> side by side, or <a href="Engineer.dc.html" style="font-weight: 600">talk to an engineer</a>. The call is free.'),
    ('What’s the difference between RF and glass CO₂?', 'RF tubes (XRF, Hydra Pro) are air-cooled and give a very small laser spot for fine detail and photos. Glass tubes (Cobra, Hydra Hybrid) cut thicker material and need a water chiller. Hydra Hybrid has both.'),
    ('Which software does it work with?', 'OneLaser machines work with LightBurn, MakerBoost AI and RDWorks on Windows and macOS.'),
    ('What can’t I laser?', 'Never laser PVC or vinyl. They release chlorine gas that harms you and the machine. If a material isn’t labeled, don’t cut it.')]),
  ('payment', 'Payment and financing', [
    ('Which payment methods do you accept?', 'Visa, Mastercard, American Express, Discover and Diners Club; Apple Pay, Google Pay, Amazon Pay, Meta Pay and Venmo; and Shop Pay, which also offers 4 interest-free payments or monthly installments. Businesses can lease with ClickLease. Taxes and shipping are calculated at checkout.'),
    ('Can I pay over time?', 'Yes. Shop Pay Installments lets you pay in 3, 6 or 12 monthly payments at checkout, 0–36% APR, subject to eligibility. Businesses can also use the OneLaser Subsidy Loan, ClickLease or First Citizens Bank. <a href="Financing.dc.html" style="font-weight: 600">See financing</a>.'),
    ('Do you charge sales tax?', 'Sales tax is calculated from your delivery address at checkout. ' + todo('tax-exempt orders: team to confirm'))]),
  ('shipping', 'Shipping and delivery', [
    ('How much is shipping?', 'Shipping to the lower 48 states is a fixed rate by size and weight, shown at checkout. Orders are processed in 3–5 business days and arrive in 3–14 business days on average. <a href="Shipping.dc.html" style="font-weight: 600">Shipping details</a>.'),
    ('How does freight delivery work?', 'Machines ship by LTL freight, and most deliveries include lift gate service. Someone must be there to receive and inspect the crate. Hydra 13 and 16 need a loading dock or forklift.'),
    ('Do you ship outside the U.S.?', 'Yes, by ocean freight to the nearest major port, for example Canada in 45–50 days or Australia in 25–30 days. Alaska and Hawaii get a quoted rate. We don’t ship directly to U.S. territories, P.O. Boxes or APO/FPO addresses. <a href="Shipping.dc.html#overseas" style="font-weight: 600">Overseas shipping</a>.'),
    ('Can I cancel my order?', 'Yes, free within 48 hours of order confirmation. After that, a 25% fee applies, plus shipping if a tracking number was issued. Shipped orders can’t be canceled.')]),
  ('returns', 'Returns and warranty', [
    ('Can I return a machine?', 'Yes, within 30 days of delivery. Returns that aren’t for a defect have a 25% restocking fee, and shipping both ways isn’t refunded. Damaged or defective on arrival is handled separately. <a href="Returns.dc.html" style="font-weight: 600">How returns work</a>.'),
    ('What warranty is included?', 'X Series (XRF, XT) and Hydra: 3 years mechanical, 2 years electrical, 1 year optics and laser source. Cobra: 1 year mechanical and electrical, optical lenses not covered. VertiGo: 1 year mechanical and electrical, 6 months laser source, 1 month lens and mirror. <a href="Warranty.dc.html" style="font-weight: 600">Warranty details</a>.')]),
  ('support', 'Support after you buy', [
    ('How do I get help?', 'Open a support ticket with photos or a video, call (626) 800-4130, or email ts@1laser.com. Our U.S.-based engineers handle tech support.'),
    ('Can someone help me set up?', 'Yes. A 1-hour 1-on-1 session with an engineer over live video covers assembly, software setup and your first job. <a href="Item-training.dc.html" style="font-weight: 600">Book a session · $79.99</a>.')]),
]
def faq():
    secs = ''
    for sid, h, qs in FAQ:
        items = ''.join(f'<details style="border-top: 1px solid #e6e6ea; padding: 18px 0"><summary style="font-size: 17px; font-weight: 700; cursor: pointer">{q}</summary><p style="margin: 12px 0 0; font-size: 16px; line-height: 1.65; color: #3f3f46; max-width: 760px">{a}</p></details>' for q, a in qs)
        secs += f'''
    <sc-if value="{{{{ show.{sid} }}}}" hint-placeholder-val="{{{{ true }}}}">
      <section id="{sid}" style="display: flex; flex-direction: column; gap: 4px; padding-bottom: 36px">
        <h2 style="{H2}; font-size: 24px; margin-bottom: 10px">{h}</h2>{items}
      </section>
    </sc-if>'''
    body = f'''
  <section style="background: #f5f5f7">
    <div style="{WRAP}; padding-top: 64px; padding-bottom: 48px; display: flex; flex-direction: column; gap: 16px; align-items: center; text-align: center">
      <h1 style="{H1}; font-size: 60px">Questions and answers</h1>
      <p style="margin: 0; font-size: 19px; {GREY}; max-width: 640px">Buying, paying, delivery, returns and support, in one place.</p>
      <nav aria-label="Topics" style="display: flex; flex-wrap: wrap; gap: 8px; justify-content: center; margin-top: 8px">
        <sc-for list="{{{{ tabs }}}}" as="t" hint-placeholder-count="6"><button onClick="{{{{ t.pick }}}}" aria-pressed="{{{{ t.pressed }}}}" style="{{{{ t.style }}}}">{{{{ t.label }}}}</button></sc-for>
      </nav>
    </div>
  </section>
  <div style="{WRAP}; padding-top: 48px; padding-bottom: 40px; max-width: 900px">{secs}
  </div>''' + HELP
    js = '''class Component extends DCLogic {
  constructor(props) { super(props); this.state = { t: 'all' }; }
  renderVals() {
    var self = this, t = this.state.t;
    var show = {}; D.forEach(function (x) { show[x[0]] = t === 'all' || t === x[0]; });
    return {
      show: show,
      tabs: [['all', 'All']].concat(D).map(function (x) { var on = x[0] === t; return { label: x[1], pressed: on ? 'true' : 'false', pick: function () { self.setState({ t: x[0] }); },
        style: 'min-height: 40px; padding: 0 16px; border-radius: 999px; font-family: inherit; font-size: 14px; font-weight: 600; cursor: pointer; ' + (on ? 'background: #111111; color: #ffffff; border: 0' : 'background: #ffffff; color: #111111; border: 1px solid #d4d4da') }; })
    };
  }
}'''
    return chrome.page('Questions and answers | OneLaser', body, script({'$preview': {'width': 1440, 'height': 3300}}, js, [[s, h] for s, h, _ in FAQ]))

def about():
    pts = [('users', 'U.S. company and local team', 'An accountable OneLaser team for sales, service and product guidance in the U.S.'),
           ('head', 'Training that gets work moving', 'One-on-one training and knowledge resources help teams move from setup to real jobs.'),
           ('shield', 'Warranty and easy returns', 'Official warranty coverage and a 30-day return policy give you a clearer path to owning a laser.'),
           ('ticket', 'Technical support after delivery', 'Support continues through real technicians, service resources and available parts.')]
    pc = ''.join(f'<div style="display: flex; flex-direction: column; gap: 12px; padding: 24px; border-radius: 18px; background: #ffffff">{disc(k)}<span style="font-size: 18px; font-weight: 700">{t}</span><span style="font-size: 15px; line-height: 1.55; {GREY}">{d}</span></div>' for k, t, d in pts)
    team = [('Sean Sullivan', 'OneLaser Team', 'ef8477cc1d1e1b4268089333797b5098', 'Bring your questions about machines, setup and purchasing.'),
            ('Murphy Limon', 'Sales Manager', 'a041c58f74067063c042c7b9334a95d8', 'Helps you compare options and choose the machine that fits your needs.'),
            ('Sakura Huang', 'Customer Support', 'f55bdb4e3335882d97a0434e5f6b96c0', 'An experienced customer service specialist for laser engraving machines.')]
    tc = ''.join(f'<div style="display: flex; flex-direction: column; gap: 10px"><img src="/_blob/{b}" alt="{n}" style="width: 100%; aspect-ratio: 1 / 1; object-fit: cover; border-radius: 20px"><span style="font-size: 18px; font-weight: 700">{n}</span><span style="font-size: 14px; font-weight: 600; color: #c9290b">{r}</span><span style="font-size: 15px; line-height: 1.5; {GREY}">{d}</span></div>' for n, r, b, d in team)
    seen = [('As seen on FOX and Discovery', 'TV feature'), ('Picked as a best holiday DIY gift', 'FOX News'), ('APA Show 2025, International Personalization Expo', 'Trade show'), ('Hands-on at the Next Level Maker Conference', 'Conference')]
    sc = ''.join(f'<div style="padding: 20px; border-top: 2px solid #111111; display: flex; flex-direction: column; gap: 6px"><span style="font-size: 12px; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; {GREY}">{k}</span><span style="font-size: 16px; font-weight: 700; line-height: 1.35">{t}</span></div>' for t, k in seen)
    body = f'''
  <section style="background: #111111; color: #ffffff">
    <div style="{WRAP}; padding-top: 88px; padding-bottom: 80px; display: flex; flex-direction: column; gap: 20px; max-width: 980px">
      <span style="font-size: 13px; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #ff8a70">About OneLaser</span>
      <h1 style="{H1}; font-size: 72px; color: #ffffff">Make better with one.</h1>
      <p style="margin: 0; font-size: 20px; line-height: 1.55; color: #c9c9cf; max-width: 720px">Ownership is backed by a U.S. company, local guidance, training, official policy coverage and technical support after delivery.</p>
    </div>
  </section>
  <section style="{WRAP}; padding-top: 72px; padding-bottom: 64px; display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 64px; align-items: center">
    <div style="display: flex; flex-direction: column; gap: 16px">
      <h2 style="{H2}; font-size: 32px">Our story</h2>
      {para('OneLaser started about three years ago with one question: what if laser technology truly put creators first?')}
      {para('Today we make RF and CO₂ laser machines for makers, entrepreneurs and production businesses, from the desktop XRF to the Hydra Gen2, and sell them directly, with no middlemen. Our systems are engineered in the U.S., and our engineers and service team are based here too.')}
      {para(todo('Founding year and founder names: team to add'))}
    </div>
    <div style="aspect-ratio: 4 / 3; border-radius: 24px; background: #f5f5f7; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 10px">{ic('pin', 48, '#E7310E', 1.3)}<span style="font-size: 14px; {GREY}">[Headquarters photo · Lake Forest, CA]</span></div>
  </section>
  <section style="background: #f5f5f7">
    <div style="{WRAP}; padding-top: 64px; padding-bottom: 64px; display: flex; flex-direction: column; gap: 24px">
      <h2 style="{H2}; font-size: 32px">The OneLaser standard</h2>
      <div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px">{pc}</div>
    </div>
  </section>
  <section style="{WRAP}; padding-top: 72px; padding-bottom: 64px; display: flex; flex-direction: column; gap: 28px">
    <div style="display: flex; justify-content: space-between; align-items: flex-end; gap: 24px"><h2 style="{H2}; font-size: 32px">People you’ll talk to</h2><a href="Engineer.dc.html" style="{BTN}; background: #D92D0C; color: #ffffff">Talk to an engineer</a></div>
    <div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 24px">{tc}</div>
  </section>
  <section style="{WRAP}; padding-bottom: 64px; display: flex; flex-direction: column; gap: 20px">
    <h2 style="{H2}; font-size: 24px">Seen at</h2>
    <div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 16px">{sc}</div>
  </section>
  <section style="{WRAP}; padding-bottom: 80px">
    <div style="border-radius: 24px; border: 1px solid #e6e6ea; padding: 36px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 32px">
      <div style="display: flex; flex-direction: column; gap: 8px">{ic('pin')}<span style="font-size: 16px; font-weight: 700">Headquarters</span><span style="font-size: 15px; line-height: 1.55; {GREY}">20472 Crescent Bay Dr, STE 104<br>Lake Forest, CA 92630</span><span style="font-size: 14px; {GREY}">{todo('Showroom visits by appointment? Team to confirm')}</span></div>
      <div style="display: flex; flex-direction: column; gap: 8px">{ic('head')}<span style="font-size: 16px; font-weight: 700">Talk to us</span><span style="font-size: 15px; line-height: 1.55; {GREY}">Phone (626) 800-4130<br>Sales: sales@1laser.com<br>Orders: cs@1laser.com<br>Tech support: ts@1laser.com</span></div>
      <div style="display: flex; flex-direction: column; gap: 8px">{ic('star')}<span style="font-size: 16px; font-weight: 700">What owners say</span><span style="font-size: 15px; line-height: 1.55; {GREY}">4.2 on Trustpilot from 86 reviews, as of Nov 18, 2026.</span><a href="Reviews.dc.html" style="font-size: 15px; font-weight: 700; color: #c9290b; text-decoration: none">Read reviews →</a></div>
    </div>
  </section>'''
    js = 'class Component extends DCLogic {\n  renderVals() { return {}; }\n}'
    return chrome.page('About OneLaser', body, script({'$preview': {'width': 1440, 'height': 3500}}, js))

def reviews():
    import re as _re
    src = open('/home/claude/onelaser-shopify/src/data/site.js').read()
    tp = src[src.index('export const trustpilot'):src.index('};', src.index('export const trustpilot'))]
    items = []
    for m in _re.finditer(r'\{ name: "([^"]*)", rating: (\d), date: "([^"]*)", verified: (true|false), title: "([^"]*)", text: "((?:[^"\\]|\\.)*)"', tp):
        name, r, date, ver, title, text = m.groups()
        text = text.replace('\\"', '"')
        mm = _re.findall(r'\b(XRF|Hydra \d+|Hydra|Cobra|VertiGo|XT)\b', text)
        items.append({'name': name, 'stars': int(r), 'date': date, 'verified': ver == 'true', 'title': '' if title.endswith('…') else title, 'text': text if len(text) < 420 else text[:text.rfind('.', 0, 400) + 1] + ' …', 'machine': ('XRF' if 'XRF' in mm else (mm[0] if mm else ''))})
    dist = [[5, 65], [4, 6], [3, 4], [2, 6], [1, 5]]
    bars = ''.join(f'<div style="display: grid; grid-template-columns: 54px 1fr 32px; gap: 10px; align-items: center; font-size: 14px"><span>{s} star</span><span style="height: 8px; border-radius: 999px; background: #e6e6ea; overflow: hidden"><span style="display: block; height: 100%; width: {round(n / 86 * 100)}%; background: #E7310E"></span></span><span style="{GREY}">{n}</span></div>' for s, n in dist)
    body = f'''
  <section style="{WRAP}; padding-top: 56px; padding-bottom: 40px; display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr); gap: 64px; align-items: center">
    <div style="display: flex; flex-direction: column; gap: 16px">
      <span style="font-size: 13px; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; color: #c9290b">Reviews</span>
      <h1 style="{H1}; font-size: 60px">What owners say</h1>
      <p style="margin: 0; font-size: 18px; line-height: 1.55; {GREY}">Reviews from Trustpilot, an independent review site, copied as written. Read the full set, including the critical ones, on Trustpilot.</p>
      <a href="https://www.trustpilot.com/review/1laser.com" target="_blank" rel="noopener" style="{BTN}; align-self: flex-start; border: 1.5px solid #111111">All 86 reviews on Trustpilot ↗</a>
    </div>
    <div style="border-radius: 20px; background: #f5f5f7; padding: 28px; display: flex; flex-direction: column; gap: 14px">
      <div style="display: flex; align-items: baseline; gap: 12px"><span style="font-size: 52px; font-weight: 800; line-height: 1">4.2</span><span style="font-size: 15px; {GREY}">out of 5 · 86 reviews on Trustpilot · as of Nov 18, 2026</span></div>
      {bars}
    </div>
  </section>
  <section style="{WRAP}; padding-bottom: 20px">
    <p style="margin: 0; font-size: 14px; {GREY}">Showing 12 recent 4- and 5-star reviews. Trustpilot shows all 86, including the critical ones.</p>
  </section>
  <section style="{WRAP}; padding-bottom: 80px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 20px; align-items: start">
    <sc-for list="{{{{ list }}}}" as="r" hint-placeholder-count="9">
      <article style="border: 1px solid #ededf0; border-radius: 18px; padding: 24px; display: flex; flex-direction: column; gap: 12px">
        <div style="display: flex; gap: 2px" aria-label="{{{{ r.aria }}}}"><sc-for list="{{{{ r.stars }}}}" as="s" hint-placeholder-count="5"><svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="{I['star']}" fill="{{{{ s.fill }}}}"></path></svg></sc-for></div>
        <sc-if value="{{{{ r.hasTitle }}}}" hint-placeholder-val="{{{{ true }}}}"><h2 style="margin: 0; font-size: 17px; font-weight: 700; line-height: 1.35">{{{{ r.title }}}}</h2></sc-if>
        <p style="margin: 0; font-size: 15px; line-height: 1.6; color: #3f3f46">{{{{ r.text }}}}</p>
        <div style="display: flex; justify-content: space-between; gap: 12px; font-size: 13px; {GREY}; padding-top: 10px; border-top: 1px solid #ededf0"><span><b style="color: #111111">{{{{ r.name }}}}</b> · {{{{ r.date }}}}</span><span>{{{{ r.badge }}}}</span></div>
      </article>
    </sc-for>
  </section>''' + HELP
    js = '''class Component extends DCLogic {
  renderVals() {
    return {
      list: D.map(function (r) { return { hasTitle: !!r.title, title: r.title, text: r.text, name: r.name, date: r.date, badge: r.verified ? 'Verified on Trustpilot' : 'Trustpilot', aria: r.stars + ' out of 5 stars',
        stars: [1, 2, 3, 4, 5].map(function (i) { return { fill: i <= r.stars ? '#E7310E' : '#d4d4da' }; }) }; })
    };
  }
}'''
    return chrome.page('Reviews | OneLaser', body, script({'$preview': {'width': 1440, 'height': 2700}}, js, items))

if __name__ == '__main__':
    for f, fn in [('Shipping', shipping), ('Returns', returns), ('Warranty', warranty), ('FAQ', faq), ('About', about), ('Reviews', reviews)]:
        open(OUT + f + '.dc.html', 'w').write(fn())
    print('ok')
