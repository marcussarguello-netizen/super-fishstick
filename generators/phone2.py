# Phone-first layer: class hooks (idempotent) + extra CSS. Applied to every desktop page, then M- copies are rebuilt.
import re
CSS2 = (
 'sc-if,sc-for{display:contents}'
 '@media (max-width: 760px){'
 # promo bar: one line
 '.k-promo{padding:8px 12px!important;gap:0!important;flex-wrap:nowrap!important;justify-content:center!important;font-size:12.5px!important;white-space:nowrap;overflow:hidden}'
 '.k-promo a{display:none!important}'
 '.k-promo span{overflow:hidden;text-overflow:ellipsis}'
 # header: logo left, icons right, one row
 '.k-hdr{min-height:56px!important;flex-wrap:nowrap!important;gap:0!important;padding:0 6px 0 16px!important;justify-content:space-between!important}'
 '.k-hdr>a:first-child img{height:20px!important}'
 '.k-hdr>div:last-child{gap:0!important;flex-wrap:nowrap!important;margin-left:auto;align-items:center}'
 '.k-hdr>div:last-child>a{padding:11px!important}'
 # breadcrumb: one scrolling line
 '.k-crumb{flex-wrap:nowrap!important;white-space:nowrap;overflow-x:auto;padding:10px 16px 0!important;font-size:12px!important}'
 # home hero
 '.hero{min-height:0!important}'
 '.hero>div{padding:26px 20px 28px!important}'
 '.hero h1{font-size:30px!important;line-height:1.02!important}'
 '.hero p:nth-of-type(2){display:none}'
 '.hero>div>div{gap:12px!important}'
 '.hero a{flex:1 1 0;min-width:0;justify-content:center;padding:0 14px!important;min-height:48px!important;font-size:15px!important}'
 '.hero>div>div>div{margin-top:4px!important;flex-wrap:nowrap!important}'
 # promise strip: one row, icon over label
 '.k-prom>div{display:grid!important;grid-template-columns:repeat(4,minmax(0,1fr))!important;gap:6px!important;padding:12px 8px!important}'
 '.k-prom>div>div{flex-direction:column!important;align-items:center!important;gap:6px!important;text-align:center}'
 '.k-prom>div>div>div:first-child{width:36px!important;height:36px!important}'
 '.k-prom svg{width:18px!important;height:18px!important}'
 '.k-prom>div>div>div:last-child{padding-top:0!important}'
 '.k-prom>div>div>div:last-child span:first-child{font-size:11px!important;line-height:1.2;font-weight:700!important}'
 '.k-prom>div>div>div:last-child span:nth-child(2){display:none}'
 # home machines: compact horizontal cards
 '.k-mach{padding:22px 16px 12px!important}'
 '.k-mach>div:first-child{margin-bottom:12px!important;gap:6px!important;align-items:baseline!important}'
 '.k-mach>div:first-child p{display:none}'
 '.k-mach>div:first-child h2{font-size:22px!important}'
 '.k-mach>div:first-child>a{font-size:14px!important}'
 '.k-mach [style*="grid-template-columns"]{gap:10px!important}'
 '.k-mach article{flex-direction:row!important;flex-wrap:nowrap!important;align-items:stretch}'
 '.k-cimg{width:128px!important;height:auto!important;min-height:120px;flex:none;padding:8px!important}'
 '.k-cimg img{max-height:96px!important}'
 '.k-cimg span{top:6px!important;left:6px!important;font-size:10px!important;padding:3px 7px!important}'
 '.k-cbody{padding:12px 14px!important;gap:8px!important;min-width:0;justify-content:center}'
 '.k-cbody h3{font-size:18px!important}'
 '.k-who{font-size:13px!important;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}'
 '.k-specs{display:none!important}'
 '.k-cprice{border-top:0!important;padding-top:0!important;margin-top:0!important}'
 '.k-cprice span:first-child{font-size:18px!important}'
 '.k-cta2{min-height:38px!important;padding:0 16px!important;font-size:14px!important;align-self:flex-start}'
 '[style*="flex: 1 1 520px"]{flex-basis:100%!important;min-height:200px!important}'
 # machine page: title, image, price, options, add to cart first
 '.k-buysec{display:flex!important;flex-direction:column!important;flex-wrap:nowrap!important;gap:12px!important;padding:10px 16px 24px!important}'
 '.k-buysec{align-items:stretch!important}.k-isec{align-items:stretch!important}'
 '.k-gal,.k-buy{display:contents!important}'
 '.k-size{gap:6px!important}.k-size>span{font-size:14px!important}.k-size>div{flex-wrap:nowrap!important;overflow-x:auto;gap:6px!important}.k-size a{flex:none;white-space:nowrap;padding:0 14px!important;min-height:40px!important;font-size:14px!important}'
 '.k-gal>*{order:9}.k-buy>*{order:5}'
 '.k-buysec .k-title{order:1}.k-buysec .k-img{order:2}.k-buysec .k-size{order:3}.k-buysec .k-price{order:4}.k-buysec .k-cfg{order:5}.k-buysec .k-cta{order:6}.k-buysec .k-fin{order:7}.k-buysec .k-thumbs{order:8}.k-buysec .k-terms{order:9}.k-buysec .k-best{order:10}'
 '.k-title{gap:6px!important}'
 '.k-title h1{font-size:28px!important}'
 '.k-img{aspect-ratio:auto!important;height:200px!important;min-height:0!important;border-radius:16px!important}'
 '.k-img img{max-height:100%!important}'
 '.k-price{gap:2px!important}.k-price>div>span:first-child{font-size:30px!important}'
 '.k-price>span{font-size:13px!important}'
 '.k-cfg{gap:8px!important}.k-cfg legend{margin-bottom:6px!important}'
 '.k-cfg button{padding:10px 12px!important;gap:2px!important}'
 '.k-cfg button>span:nth-child(2){font-size:12.5px!important;line-height:1.35!important}'
 '.k-cta{gap:8px!important}.k-cta button{min-height:52px!important}.k-cta a{min-height:46px!important;font-size:15px!important}'
 '.k-fin{font-size:13px!important;flex-wrap:nowrap!important}'
 '.k-best span[style*="grid-template-columns"]{grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:4px!important}'
 '.k-best div[style*="repeat(2"]{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:12px!important}'
 '*{scrollbar-width:none}*::-webkit-scrollbar{display:none}'
 '.k-thumbs[style]{grid-template-columns:repeat(4,minmax(0,1fr))!important;gap:8px!important}'
 '.k-thumbs>div{font-size:10px!important;padding:2px!important}'
 # terms: one scrolling line, titles only
 '.k-terms{flex-direction:row!important;flex-wrap:nowrap!important;overflow-x:auto;gap:18px!important;padding:12px 0 0!important}'
 '.k-terms li{flex:none;align-items:center!important;gap:8px!important;white-space:nowrap}'
 '.k-terms li>span:first-child{width:28px!important;height:28px!important}'
 '.k-terms li svg{width:15px!important;height:15px!important}'
 '.k-terms li>span:last-child{padding-top:0!important}'
 '.k-terms li>span:last-child>span{display:none}'
 '.k-terms li a{font-size:13px!important}'
 '.k-best{margin-top:0!important;padding:16px!important;gap:12px!important}'
 # section nav: one scrolling line
 'nav[aria-label="On this page"]>div{flex-wrap:nowrap!important;overflow-x:auto;gap:22px!important;white-space:nowrap;padding:0 16px!important}'
 'nav[aria-label="On this page"] a{padding:14px 0!important;font-size:13px!important}'
 'section[aria-label="At a glance"]{padding-bottom:36px!important}'
 'section[aria-label="At a glance"] [style*="auto-fit"]{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:16px 12px!important}'
 'section[aria-label="At a glance"] [style*="auto-fit"]>div{flex-direction:column;align-items:flex-start!important;gap:8px!important}'
 'section[aria-label="At a glance"] [style*="auto-fit"]>div>div:first-child{width:44px!important;height:44px!important}'
 'section[aria-label="At a glance"] [style*="auto-fit"]>div span:first-child{font-size:16px!important}'
 # accessory / material page
 '.k-isec{display:flex!important;flex-direction:column!important;gap:12px!important;padding:10px 16px 24px!important}'
 '.k-ibuy{display:contents!important}'
 '.k-ibuy>*{order:5}'
 '.k-isec .k-ititle{order:1}.k-isec .k-iimg{order:2}.k-isec .k-iprice{order:3}.k-isec .k-icta{order:6}.k-isec .k-iinfo{order:9}'
 '.k-ititle{gap:6px!important}.k-ititle h1{font-size:26px!important}.k-ititle p{font-size:14px!important;line-height:1.4!important}'
 '.k-iimg{aspect-ratio:auto!important;height:200px!important;border-radius:16px!important}'
 '.k-iimg img{max-height:100%!important;max-width:100%!important;object-fit:contain}'
 '.k-iprice span:first-child{font-size:26px!important}'
 '.k-icta{gap:8px!important;flex-wrap:nowrap!important}'
 '[style*="padding-top: 22px"]>.k-crumb{padding:0!important}.k-iinfo>div{flex-wrap:nowrap!important}'
 '.k-iinfo{padding:12px 14px!important;gap:8px!important;font-size:13px!important}'
 # collection cards: 2-up, compact
 'a[href^="Item-"]>span:first-child[style*="height: 220px"]{height:130px!important}'
 'a[href^="Item-"]>span:first-child[style*="height: 200px"]{height:130px!important}'
 'a[href^="Item-"]>span:last-child{padding:10px 12px 12px!important}'
 'a[href^="Item-"]>span:last-child>span:nth-child(2){display:none}'
 '[style*="padding-top: 64px"],[style*="padding-top: 56px"]{padding-top:26px!important}'
 '[style*="padding-bottom: 80px"],[style*="padding-bottom: 64px"],[style*="padding-bottom: 56px"]{padding-bottom:26px!important}'
 '}')
def _sub(s, old, new, count=1):
    return s.replace(old, new, count) if old in s and new not in s else s
def hook(s):
    # promo bar
    s = re.sub(r'<div style="background: #111111; color: #ffffff; padding: 10px 20px;', '<div class="k-promo" style="background: #111111; color: #ffffff; padding: 10px 20px;', s, count=1) if 'k-promo' not in s else s
    if 'k-promo' in s and 'class="m-only" style="display: none; font-weight: 600">Black' not in s:
        s = re.sub(r'(<div class="k-promo"[^>]*>\s*)<span style="font-weight: 600">([^<]*)</span>',
                   lambda m: m.group(1) + '<span class="d-only" style="font-weight: 600">' + m.group(2) + '</span><span class="m-only" style="display: none; font-weight: 600">Black Friday: up to $3,000 off · Ends Nov 30</span>', s, count=1)
    # header
    s = _sub(s, '<div style="max-width: 1280px; margin: 0 auto; padding: 0 clamp(20px, 4vw, 40px); min-height: 72px; display: flex; align-items: center; gap: 32px; flex-wrap: wrap">',
                '<div class="k-hdr" style="max-width: 1280px; margin: 0 auto; padding: 0 clamp(20px, 4vw, 40px); min-height: 72px; display: flex; align-items: center; gap: 32px; flex-wrap: wrap">')
    # breadcrumbs
    s = _sub(s, '<nav aria-label="Breadcrumb" style="max-width: 1280px', '<nav class="k-crumb" aria-label="Breadcrumb" style="max-width: 1280px')
    s = _sub(s, '<nav aria-label="Breadcrumb" style="display: flex', '<nav class="k-crumb" aria-label="Breadcrumb" style="display: flex')
    # home
    s = _sub(s, '<section aria-label="Buying with OneLaser" style="background: #f5f5f7">', '<section class="k-prom" aria-label="Buying with OneLaser" style="background: #f5f5f7">')
    s = _sub(s, '<section id="machines" style="max-width: 1280px', '<section class="k-mach" id="machines" style="max-width: 1280px')
    s = _sub(s, '<div style="background: #f5f5f7; height: 220px; display: flex; align-items: center; justify-content: center; padding: 20px; box-sizing: border-box; position: relative">', '<div class="k-cimg" style="background: #f5f5f7; height: 220px; display: flex; align-items: center; justify-content: center; padding: 20px; box-sizing: border-box; position: relative">')
    s = _sub(s, '<div style="padding: 24px; display: flex; flex-direction: column; gap: 16px; flex: 1">', '<div class="k-cbody" style="padding: 24px; display: flex; flex-direction: column; gap: 16px; flex: 1">')
    s = _sub(s, '<p style="margin: 0; font-size: 15px; line-height: 1.45; color: #5d5d64">{{ f.who }}</p>', '<p class="k-who" style="margin: 0; font-size: 15px; line-height: 1.45; color: #5d5d64">{{ f.who }}</p>')
    s = _sub(s, '<ul style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 10px">\n              <sc-for list="{{ f.specs }}"', '<ul class="k-specs" style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 10px">\n              <sc-for list="{{ f.specs }}"')
    s = _sub(s, '<div style="margin-top: auto; display: flex; align-items: baseline; gap: 10px; flex-wrap: wrap; padding-top: 8px; border-top: 1px solid #ededf0">', '<div class="k-cprice" style="margin-top: auto; display: flex; align-items: baseline; gap: 10px; flex-wrap: wrap; padding-top: 8px; border-top: 1px solid #ededf0">')
    s = _sub(s, '<a href="{{ f.href }}" style="background: #111111', '<a class="k-cta2" href="{{ f.href }}" style="background: #111111')
    # machine page
    s = _sub(s, '<section style="max-width: 1280px; margin: 0 auto; padding: 24px clamp(20px, 4vw, 40px) 56px; display: flex; flex-wrap: wrap; gap: 48px; align-items: flex-start">', '<section class="k-buysec" style="max-width: 1280px; margin: 0 auto; padding: 24px clamp(20px, 4vw, 40px) 56px; display: flex; flex-wrap: wrap; gap: 48px; align-items: flex-start">')
    s = _sub(s, '<div style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 12px">', '<div class="k-gal" style="flex: 999 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 12px">')
    s = _sub(s, '<div style="{{ gal.boxStyle }}">', '<div class="k-img" style="{{ gal.boxStyle }}">')
    s = _sub(s, '<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px">\n        <button onClick="{{ gal.front }}"', '<div class="k-thumbs" style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 12px">\n        <button onClick="{{ gal.front }}"')
    s = _sub(s, '<section aria-label="What it does best" style', '<section class="k-best" aria-label="What it does best" style')
    s = _sub(s, '<div style="flex: 1 1 400px; max-width: 520px; display: flex; flex-direction: column; gap: 20px">', '<div class="k-buy" style="flex: 1 1 400px; max-width: 520px; display: flex; flex-direction: column; gap: 20px">')
    s = _sub(s, '<div style="display: flex; flex-direction: column; gap: 8px">\n        <p style="margin: 0; font-size: 13px; font-weight: 700; letter-spacing: 0.12em', '<div class="k-title" style="display: flex; flex-direction: column; gap: 8px">\n        <p style="margin: 0; font-size: 13px; font-weight: 700; letter-spacing: 0.12em')
    s = _sub(s, '<sc-if value="{{ hasModels }}" hint-placeholder-val="{{ true }}">\n        <div style="display: flex; flex-direction: column; gap: 8px">', '<sc-if value="{{ hasModels }}" hint-placeholder-val="{{ true }}">\n        <div class="k-size" style="display: flex; flex-direction: column; gap: 8px">')
    s = _sub(s, '<div style="display: flex; flex-direction: column; gap: 6px">\n        <div style="display: flex; align-items: baseline; gap: 12px; flex-wrap: wrap">\n          <span style="font-size: 40px', '<div class="k-price" style="display: flex; flex-direction: column; gap: 6px">\n        <div style="display: flex; align-items: baseline; gap: 12px; flex-wrap: wrap">\n          <span style="font-size: 40px')
    s = _sub(s, '<fieldset style="border: 0; margin: 0; padding: 0;', '<fieldset class="k-cfg" style="border: 0; margin: 0; padding: 0;')
    s = _sub(s, '<div style="display: flex; gap: 12px; align-items: flex-start; font-size: 14px; line-height: 1.5">\n        <svg width="22"', '<div class="k-fin" style="display: flex; gap: 12px; align-items: flex-start; font-size: 14px; line-height: 1.5">\n        <svg width="22"')
    s = _sub(s, '<div style="display: flex; flex-direction: column; gap: 10px">\n        <button onClick="{{ openCart }}"', '<div class="k-cta" style="display: flex; flex-direction: column; gap: 10px">\n        <button onClick="{{ openCart }}"')
    s = _sub(s, '<ul style="list-style: none; margin: 0; padding: 20px 0 0; border-top: 1px solid #e6e6ea;', '<ul class="k-terms" style="list-style: none; margin: 0; padding: 20px 0 0; border-top: 1px solid #e6e6ea;')
    # item page
    s = re.sub(r'<section style="([^"]*grid-template-columns: minmax\(0, 1\.1fr\) minmax\(0, 1fr\); gap: 56px; align-items: start)">', r'<section class="k-isec" style="\1">', s, count=1) if 'k-isec' not in s else s
    s = _sub(s, '<div style="aspect-ratio: 1 / 1; border-radius: 24px; background: #f5f5f7; overflow: hidden;', '<div class="k-iimg" style="aspect-ratio: 1 / 1; border-radius: 24px; background: #f5f5f7; overflow: hidden;')
    if 'k-isec' in s:
        s = _sub(s, '<div style="display: flex; flex-direction: column; gap: 20px">\n      <div style="display: flex; flex-direction: column; gap: 10px">\n        <span style="font-size: 13px', '<div class="k-ibuy" style="display: flex; flex-direction: column; gap: 20px">\n      <div class="k-ititle" style="display: flex; flex-direction: column; gap: 10px">\n        <span style="font-size: 13px')
        s = re.sub(r'<div style="display: flex; align-items: baseline; gap: 12px"><span style="font-size: 30px', '<div class="k-iprice" style="display: flex; align-items: baseline; gap: 12px"><span style="font-size: 30px', s, count=1)
        s = _sub(s, '<div style="display: flex; gap: 12px; align-items: stretch">\n        <div style="display: flex; align-items: center; border: 1.5px solid', '<div class="k-icta" style="display: flex; gap: 12px; align-items: stretch">\n        <div style="display: flex; align-items: center; border: 1.5px solid')
        s = _sub(s, '<div style="display: flex; flex-direction: column; gap: 12px; padding: 18px 20px; border-radius: 16px; background: #f5f5f7">', '<div class="k-iinfo" style="display: flex; flex-direction: column; gap: 12px; padding: 18px 20px; border-radius: 16px; background: #f5f5f7">')
    return s
def add_css2(s):
    if 'sc-if,sc-for{display:contents}' in s:
        return re.sub(r'sc-if,sc-for\{display:contents\}@media \(max-width: 760px\)\{.*?\}\}(?=\s*\n?</style>)', lambda m: CSS2, s, count=1, flags=re.S)
    return s.replace('</style>\n</helmet>', CSS2 + '\n</style>\n</helmet>', 1)
