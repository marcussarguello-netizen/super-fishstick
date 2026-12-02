import sys, re
sys.path.insert(0, '/home/claude/design/gen')
import chrome, footer as F
P = '/home/claude/design/project/'
TICKET = 'https://zohodesk.1laser.com/portal/en/newticket'
KB = 'https://zohodesk.1laser.com/portal/en/home'
TP = 'https://www.trustpilot.com/review/1laser.com'
YT = 'https://www.youtube.com/@OneLaser.Official'
L = 'https://www.1laser.com/pages/'
def ext(url): return f'href="{url}" target="_blank" rel="noopener"'
def common(s, mhref, holes=('', '', '')):
    s = chrome.swap_nav(s, mhref, holes)
    s = chrome.fix_icons(s)
    if '<footer class="ft"' in s:
        a = s.index('<footer class="ft"'); b = s.index('</footer>', a) + 9
        s = s[:a] + F.footer(mhref) + s[b:]
    return s
def rep(s, a, b, n=1):
    assert s.count(a) == n, (a[:80], s.count(a)); return s.replace(a, b)
def run():
    # Main
    s = open(P + 'Main.dc.html').read()
    s = common(s, '#machines', ('{{ menuM }}', '{{ menuA }}', '{{ menuT }}'))
    s = rep(s, '<a href="#top" style="font-weight: 700; font-size: 16px; display: inline-flex; align-items: center; gap: 8px">Compare all machines', '<a href="Compare.dc.html" style="font-weight: 700; font-size: 16px; display: inline-flex; align-items: center; gap: 8px">Compare all machines')
    s = rep(s, '<a href="#top" style="font-weight: 700; font-size: 16px; align-self: flex-start">Read all 86 reviews on Trustpilot</a>', f'<a {ext(TP)} style="font-weight: 700; font-size: 16px; align-self: flex-start">Read all 86 reviews on Trustpilot ↗</a>')
    open(P + 'Main.dc.html', 'w').write(s)
    # Finder
    s = common(open(P + 'Finder.dc.html').read(), 'Main.dc.html#machines')
    open(P + 'Finder.dc.html', 'w').write(s)
    # Support
    s = common(open(P + 'Support.dc.html').read(), 'Main.dc.html#machines')
    s = s.replace('<a href="Support.dc.html" style="text-decoration: none">Support</a>', '<a href="Support.dc.html" aria-current="page" style="text-decoration: none; box-shadow: inset 0 -3px 0 #E7310E; padding-bottom: 4px">Support</a>')
    s = rep(s, '<a href="#top" style="border: 1.5px solid #111111; text-decoration: none; border-radius: 999px; font-size: 15px; font-weight: 700; min-height: 50px; padding: 0 24px; display: inline-flex; align-items: center">Open a ticket ↗</a>', f'<a {ext(TICKET)} style="border: 1.5px solid #111111; text-decoration: none; border-radius: 999px; font-size: 15px; font-weight: 700; min-height: 50px; padding: 0 24px; display: inline-flex; align-items: center">Open a ticket ↗</a>')
    for cta, url in [("cta: 'Open the knowledge base ↗', href: '#top'", KB), ("cta: 'Book a session', href: '#top'", 'Item-training.dc.html'), ("cta: 'Software guides ↗', href: '#top'", KB),
                     ("cta: 'View the chart ↗', href: '#top'", L + 'laser-cutter-engraving-settings-for-different-materials'), ("cta: 'Open a ticket ↗', href: '#top'", TICKET),
                     ("cta: 'Shipping policy', href: '#top'", L + 'shipping-policy'), ("cta: 'What to check', href: '#top'", 'ThankYou.dc.html'),
                     ("cta: 'Pre-order policy', href: '#top'", L + 'pre-order-backorder-policy'), ("cta: 'Read the policies', href: '#top'", L + 'warranty-policy')]:
        assert cta in s, cta
        s = s.replace(cta, cta.replace("'#top'", f"'{url}'"))
    s = rep(s, "{ icon: I.book, title: 'Knowledge base', text: 'Guides for every model' }", f"{{ icon: I.book, title: 'Knowledge base', text: 'Guides for every model', href: '{KB}' }}")
    s = rep(s, "{ icon: I.video, title: 'YouTube channel', text: 'Tutorials and project videos' }", f"{{ icon: I.video, title: 'YouTube channel', text: 'Tutorials and project videos', href: '{YT}' }}")
    s = rep(s, "{ icon: I.users, title: 'Owner community', text: 'Ask other OneLaser owners' }", f"{{ icon: I.users, title: 'Owner community', text: 'Ask other OneLaser owners', href: '{L}laser-engraving-community' }}")
    s = rep(s, "{ icon: I.gift, title: 'Rewards program', text: 'Rewards on your purchases' }", f"{{ icon: I.gift, title: 'Rewards program', text: 'Rewards on your purchases', href: '{L}onelaser-rewards' }}")
    s = rep(s, '<a href="#top" style="border: 1px solid #e6e6ea; border-radius: 16px; padding: 22px; text-decoration: none; color: #111111; display: flex; gap: 14px; align-items: center">', '<a href="{{ l.href }}" target="_blank" rel="noopener" style="border: 1px solid #e6e6ea; border-radius: 16px; padding: 22px; text-decoration: none; color: #111111; display: flex; gap: 14px; align-items: center">')
    open(P + 'Support.dc.html', 'w').write(s)
    # Engineer
    s = open(P + 'Engineer.dc.html').read()
    s = rep(s, "act('primary', 'Book a 1-hour setup session', '$79.99 · live video with an engineer', '#top')", "act('primary', 'Book a 1-hour setup session', '$79.99 · live video with an engineer', 'Item-training.dc.html')")
    s = rep(s, "act('outline', 'Setup guides', 'Knowledge base, by model ↗', '#top')", f"act('outline', 'Setup guides', 'Knowledge base, by model ↗', '{KB}')")
    s = rep(s, "act('primary', 'Open a support ticket', 'Attach photos or a video ↗', '#top')", f"act('primary', 'Open a support ticket', 'Attach photos or a video ↗', '{TICKET}')")
    s = rep(s, '<a href="#top" style="display: flex; align-items: center; justify-content: center; border: 1.5px solid #111111; text-decoration: none; border-radius: 999px; min-height: 50px; font-size: 15px; font-weight: 700">Add to calendar</a>',
            '<a href="{{ calHref }}" target="_blank" rel="noopener" style="display: flex; align-items: center; justify-content: center; border: 1.5px solid #111111; text-decoration: none; border-radius: 999px; min-height: 50px; font-size: 15px; font-weight: 700">Add to Google Calendar ↗</a>')
    open(P + 'Engineer.dc.html', 'w').write(s)
    print('ok')

if __name__ == '__main__':
    run()
