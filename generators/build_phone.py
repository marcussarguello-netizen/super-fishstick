import re, glob, os, sys, json
sys.path.insert(0,'/home/claude/design/gen')
import mobile, phone2
P='/home/claude/design/project/'
HF = json.load(open('/home/claude/design/gen/phone_heights.json')) if os.path.exists('/home/claude/design/gen/phone_heights.json') else {}
n=0
for f in sorted(glob.glob(P+'*.dc.html')):
    b=os.path.basename(f)
    if b.startswith('M-'): continue
    s=open(f).read()
    s=phone2.hook(s); s=mobile.add_css(s); s=phone2.add_css2(s)
    open(f,'w').write(s)
    m=P+'M-'+b
    h=HF.get(b)
    if h is None:
        old=open(m).read() if os.path.exists(m) else ''
        mm=re.search(r'"\$preview":\{"width":390,"height":(\d+)',old)
        h=int(mm.group(1)) if mm else 3000
    open(m,'w').write(mobile.to_mobile(s,h)); n+=1
open(P+'M-Menu.dc.html','w').write(mobile.menu_page())
print(n)
