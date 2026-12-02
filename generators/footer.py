from thanks import svg, I
S = 'https://www.1laser.com'
I['mail'] = 'M3.5 5.5h17v13h-17zM3.5 6l8.5 7 8.5-7'
I['wrench'] = 'M14.7 6.3a4 4 0 0 0 5 5L21 13l-8 8-3.5-3.5 8-8-1.3-1.3a4 4 0 0 1-1.5-1.9zM14.7 6.3 9 12M3 21l6-6'
I['user'] = 'M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4.5 20.5a7.5 7.5 0 0 1 15 0'
I['chat'] = 'M4 4.5h16v11H9l-5 4z'
def groups(home):
    return [
     ('Community', [('Purchase Rewards', S+'/pages/onelaser-rewards'), ('Become Affiliate', 'https://af.uppromote.com/OneLaser/register'), ('Join Community', S+'/pages/laser-engraving-community'), ('Testimonials', 'Reviews.dc.html')]),
     ('Machines', [('OneLaser Machines', home), ('X Series', 'Product-XRF.dc.html'), ('Cobra Series', 'Product-Cobra10.dc.html'), ('Hydra Gen2 Series', 'Product-Hydra9.dc.html'), ('Hydra Series', S+'/collections/previous-generation'), ('VertiGo', 'Product-VertiGo.dc.html'), ('Laser Accessories', 'Accessories.dc.html')]),
     ('Support', [('About Us', 'About.dc.html'), ('Contact Us', 'Support.dc.html'), ('Financing', 'Financing.dc.html'), ('Blog Center', S+'/blogs/topic'), ('Payment Methods', 'FAQ.dc.html#payment'), ('Common FAQ', 'FAQ.dc.html'), ('Laser Engraving & Cutting Chart', S+'/pages/laser-cutter-engraving-settings-for-different-materials')]),
     ('Policy', [('Shipping Policy', 'Shipping.dc.html'), ('Privacy Policy', S+'/pages/privacy-policy'), ('Refund Policy', 'Returns.dc.html'), ('Terms of Service', S+'/pages/terms-of-service'), ('Warranty Policy', 'Warranty.dc.html'), ('Pre & Backorder Policy', S+'/pages/pre-order-backorder-policy'), ('Giveaway General Terms & Conditions', S+'/pages/onelaser-giveaway-general-terms-conditions')]),
    ]
CONTACT = [('phone', 'Phone', '626-800-4130', 'tel:+16268004130'), ('wrench', 'Tech Support', 'ts@1laser.com', 'mailto:ts@1laser.com'),
           ('user', 'Customer Support', 'cs@1laser.com', 'mailto:cs@1laser.com'), ('chat', 'Sales Consultation', 'sales@1laser.com', 'mailto:sales@1laser.com')]
SOCIAL = [('Facebook', 'https://www.facebook.com/onelaser.official'), ('Instagram', 'https://www.instagram.com/onelaser.official/'), ('YouTube', 'https://www.youtube.com/@OneLaser.Official'), ('TikTok', 'https://www.tiktok.com/@onelaser.official'), ('X (Twitter)', 'https://x.com/OneLaserHQ')]
CSS = 'body:has(.buybar) .ft{padding-bottom:84px}.ft a:hover{color:#ffffff!important;text-decoration:underline!important}.ft a.ft-soc:hover{border-color:#ffffff!important;text-decoration:none!important}'
H = 'font-family: Archivo, Inter, sans-serif; font-weight: 800; text-transform: uppercase; letter-spacing: 0.08em; font-size: 12px; color: #ffffff'
def footer(home='Main.dc.html#machines'):
    cols = ''
    for t, links in groups(home):
        ext = lambda h: ' target="_blank" rel="noopener"' if h.startswith('http') else ''
        cols += (f'\n        <nav aria-label="{t}" style="display: flex; flex-direction: column; gap: 11px; font-size: 14px; line-height: 1.35">'
                 f'\n          <span style="{H}; margin-bottom: 4px">{t}</span>'
                 + ''.join(f'\n          <a href="{h}"{ext(h)} style="color: #b9b9c0; text-decoration: none">{n}</a>' for n, h in links)
                 + '\n        </nav>')
    contact = ''.join(f'\n            <a href="{h}" style="display: flex; gap: 10px; align-items: center; color: #b9b9c0; text-decoration: none; font-size: 14px">{svg(k, 16, "#ff8a70", 1.8)}<span><span style="color: #ffffff; font-weight: 600">{n}:</span> {v}</span></a>' for k, n, v, h in CONTACT)
    soc = ''.join(f'\n            <a class="ft-soc" href="{h}" target="_blank" rel="noopener" style="display: inline-flex; align-items: center; min-height: 36px; padding: 0 14px; border-radius: 999px; border: 1px solid #3a3a40; color: #ffffff; text-decoration: none; font-size: 13px; font-weight: 600">{n}</a>' for n, h in SOCIAL)
    return f'''<footer class="ft" style="background: #111111; color: #b9b9c0">
    <div style="max-width: 1280px; margin: 0 auto; padding: 64px clamp(20px, 4vw, 40px) 32px; display: flex; flex-direction: column; gap: 44px">
      <div style="display: grid; grid-template-columns: minmax(280px, 1.35fr) repeat(4, minmax(0, 1fr)); gap: 40px 32px">
        <div class="m-span" style="display: flex; flex-direction: column; gap: 18px">
          <img src="/_blob/3cabce80b1cf0ef3c1c976fc204c0a1e" alt="OneLaser" style="height: 22px; width: auto; align-self: flex-start">
          <span style="display: flex; gap: 10px; align-items: flex-start; font-size: 14px; line-height: 1.5">{svg("pin", 16, "#ff8a70", 1.8)}<span>20472 Crescent Bay Dr, STE 104<br>Lake Forest, CA 92630</span></span>
          <div style="display: flex; flex-direction: column; gap: 10px">{contact}
          </div>
          <div style="display: flex; flex-wrap: wrap; gap: 8px; margin-top: 4px">{soc}
          </div>
        </div>{cols}
      </div>
      <div style="border-top: 1px solid #2c2c31; padding-top: 22px; display: flex; justify-content: space-between; gap: 16px; flex-wrap: wrap; font-size: 13px">
        <span>© 2026 OneLaser. All rights reserved.</span>
        <span style="display: flex; gap: 20px"><a href="{S}/policies/privacy-policy" target="_blank" rel="noopener" style="color: #b9b9c0; text-decoration: none">Privacy Policy</a><a href="{S}/policies/terms-of-service" target="_blank" rel="noopener" style="color: #b9b9c0; text-decoration: none">Terms of Service</a></span>
      </div>
    </div>
  </footer>'''
