import os, sys, html, asyncio, importlib.util
from pathlib import Path
# Paths come from env vars so the same script runs anywhere.
# CS_WEEK: folder holding posts.py (output goes to CS_WEEK/out)
# CS_DS: design system project folder (assets/, fonts/IvarSoft-Medium.otf)
# CS_FONTS: folder with fontsource-instrument-sans-5.1.0 and fontsource-cormorant-garamond-5.1.0
# CS_PHOTOS: folder with per-property photo subfolders (relative photo keys resolve here)
WEEK = Path(os.environ['CS_WEEK'])
DS = Path(os.environ['CS_DS'])
PH = Path(os.environ.get('CS_PHOTOS', WEEK/'photos'))
FONTS = Path(os.environ['CS_FONTS'])
OUT = WEEK/'out'; OUT.mkdir(parents=True, exist_ok=True)
spec = importlib.util.spec_from_file_location('posts', WEEK/'posts.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

IS = FONTS/'fontsource-instrument-sans-5.1.0'/'files'
CG = FONTS/'fontsource-cormorant-garamond-5.1.0'/'files'
CSS = f"""
@font-face{{font-family:'Ivar Soft';src:url('file://{DS}/fonts/IvarSoft-Medium.otf');font-weight:400 700}}
@font-face{{font-family:'Instrument Sans';src:url('file://{IS}/instrument-sans-latin-400-normal.woff2');font-weight:400}}
@font-face{{font-family:'Instrument Sans';src:url('file://{IS}/instrument-sans-latin-600-normal.woff2');font-weight:600}}
@font-face{{font-family:'Instrument Sans';src:url('file://{IS}/instrument-sans-latin-700-normal.woff2');font-weight:700}}
@font-face{{font-family:'Cormorant Garamond';src:url('file://{CG}/cormorant-garamond-latin-600-italic.woff2');font-weight:600;font-style:italic}}
*{{margin:0;padding:0;box-sizing:border-box}} body{{font-family:'Instrument Sans',Arial,sans-serif}}
section{{position:relative;width:1080px;height:1350px;overflow:hidden;background:#252A3A}}
.serif{{font-family:'Ivar Soft','Cormorant Garamond',Georgia,serif;font-weight:600}}
"""
LOGO_W = f"file://{DS}/assets/logo-white.png"; LOGO_N = f"file://{DS}/assets/logo-navy.png"
RAYS_L = f"file://{DS}/assets/bg-rays-light.png"; RAYS = f"file://{DS}/assets/bg-rays-navy.png"; SYM = f"file://{DS}/assets/symbol-gold.png"
e = html.escape

def photo(p, h=810):
    if p and p.startswith('/'):
        return f'<img src="file://{p}" style="position:absolute;top:0;left:0;width:1080px;height:{h}px;object-fit:cover">'
    if p and 'PLACEHOLDER' not in p and (PH/p).exists():
        return f'<img src="file://{PH/p}" style="position:absolute;top:0;left:0;width:1080px;height:{h}px;object-fit:cover">'
    return f'<div style="position:absolute;top:0;left:0;width:1080px;height:{h}px;background:#4A5168;display:flex;align-items:center;justify-content:center;color:#E0B940;font-weight:700;font-size:40px;letter-spacing:.12em">PHOTO NEEDED</div>'

FADE = '<div style="position:absolute;top:690px;left:0;right:0;height:120px;background:linear-gradient(180deg,rgba(37,42,58,0),#252A3A)"></div>'
def badge(t): return f'<div style="position:absolute;top:64px;left:64px;background:rgba(37,42,58,.9);border-left:4px solid #E0B940;border-radius:3px;color:#fff;font-weight:600;font-size:24px;letter-spacing:.12em;padding:14px 20px">{e(t)}</div>' if t else ''
def eyebrow(t, col='#E0B940'): return f'<div style="display:flex;align-items:center;gap:16px"><div style="width:48px;height:2px;background:#E0B940"></div><div style="color:{col};font-weight:600;font-size:22px;letter-spacing:.12em">{e(t)}</div></div>'
SELLER_FOOT = f'<div style="position:absolute;left:64px;right:64px;bottom:64px;display:flex;justify-content:space-between;align-items:flex-end"><div style="font-size:22px;line-height:1.4;color:rgba(255,255,255,.8)">Selling? See what yours is worth at<br><span style="color:#E0B940">duncanure.co.uk/valuation</span></div><img src="{LOGO_W}" style="height:70px"></div>'

def t1(p):
    hl = p['headline']; fs = 78 if len(hl) <= 26 else 64
    spec = ''.join(f'<div style="flex:1;{"padding-right:24px" if i==0 else "padding:0 24px;border-left:1px solid rgba(224,185,64,.6)"}"><div class="serif" style="font-size:48px;line-height:1;color:#fff">{e(a)}</div><div style="font-weight:600;font-size:16px;letter-spacing:.12em;color:rgba(255,255,255,.7);margin-top:10px">{e(b)}</div></div>' for i,(a,b) in enumerate(p['spec']))
    cgi = '<div style="position:absolute;top:64px;right:64px;background:rgba(37,42,58,.85);color:#fff;font-size:20px;padding:10px 16px;border-radius:3px">CGI of the planned kitchen</div>' if p.get('cgi') else ''
    return f'''{photo(p['photo'])}{FADE}{badge(p.get('badge'))}{cgi}
<div style="position:absolute;top:795px;left:64px;right:64px">{eyebrow(p["town"])}<div class="serif" style="font-size:{fs}px;line-height:1.05;color:#fff;margin-top:16px">{e(hl)}</div></div>
<div style="position:absolute;top:990px;left:64px;right:64px;display:flex">{spec}</div>
<div style="position:absolute;top:1105px;left:64px"><div style="font-weight:600;font-size:18px;letter-spacing:.12em;color:rgba(255,255,255,.7)">OFFERS OVER</div><div class="serif" style="font-size:72px;line-height:1.05;color:#E0B940">{e(p['price'])}</div></div>
<div style="position:absolute;right:64px;top:1125px;background:#E0B940;color:#363C52;border-radius:3px;font-weight:700;font-size:20px;letter-spacing:.06em;padding:20px 26px">DM ME TO BOOK A VIEWING</div>
{SELLER_FOOT}'''

def t5(p):
    return f'''{photo(p['photo'])}{FADE}{badge(p.get('badge'))}
<div style="position:absolute;top:830px;left:64px;right:64px">{eyebrow(p['town'])}<div class="serif" style="font-size:78px;line-height:1.05;color:#fff;margin-top:18px">{e(p['headline'])}</div><div style="font-weight:600;font-size:44px;line-height:1.25;color:#fff;margin-top:26px">{p['result_html']}</div></div>
<div style="position:absolute;left:64px;right:64px;top:1180px;height:1px;background:rgba(255,255,255,.14)"></div>
<div style="position:absolute;left:64px;bottom:64px;font-size:22px;line-height:1.4;color:rgba(255,255,255,.8)">Thinking of selling?<br><span style="color:#E0B940">duncanure.co.uk/valuation</span></div><img src="{LOGO_W}" style="position:absolute;right:64px;bottom:64px;height:70px">'''

def cta(p):
    return f'''<div style="position:absolute;inset:0;background:url({RAYS}) center/150% no-repeat;opacity:.4"></div><img src="{SYM}" style="position:absolute;top:72px;left:64px;width:72px;height:72px;object-fit:contain">
<div style="position:absolute;top:300px;left:64px;right:64px">{eyebrow(p['eyebrow'])}<div class="serif" style="font-size:80px;line-height:1.06;color:#fff;margin-top:22px">{e(p['headline'])}</div><p style="font-size:26px;line-height:1.55;color:rgba(255,255,255,.78);margin-top:28px">{e(p['sub'])}</p></div>
<div style="position:absolute;left:64px;right:64px;bottom:64px;border-top:1px solid rgba(255,255,255,.14);padding-top:30px"><div style="font-weight:600;font-size:20px;letter-spacing:.12em;color:#E0B940">BOOK YOUR FREE VALUATION</div><div class="serif" style="font-size:52px;color:#E0B940;margin-top:8px">duncanure.co.uk/valuation</div></div><img src="{LOGO_W}" style="position:absolute;right:64px;bottom:64px;height:70px">'''

def review(p):
    return f'''<div style="position:absolute;inset:0;background:url({RAYS}) center/150% no-repeat;opacity:.4"></div><img src="{SYM}" style="position:absolute;top:72px;left:64px;width:72px;height:72px;object-fit:contain">
<div style="position:absolute;top:250px;left:64px;right:64px">{eyebrow(p['stars'])}<div class="serif" style="font-size:240px;line-height:.8;color:rgba(224,185,64,.35);margin-top:30px">&ldquo;</div><div style="font-family:'Cormorant Garamond',Georgia,serif;font-style:italic;font-weight:600;font-size:66px;line-height:1.15;color:#fff;margin-top:-40px">{e(p['quote'])}</div><div style="font-weight:600;font-size:28px;color:#fff;margin-top:40px">{e(p['who'])}</div></div>
<div style="position:absolute;left:64px;bottom:64px;font-size:22px;line-height:1.4;color:rgba(255,255,255,.8)">Thinking of selling?<br><span style="color:#E0B940">duncanure.co.uk/valuation</span></div><img src="{LOGO_W}" style="position:absolute;right:64px;bottom:64px;height:70px">'''

def stat(p):
    cards = ''.join(f'<div style="flex:1;background:#363C52;border-radius:6px;padding:30px"><div class="serif" style="font-size:84px;line-height:1;color:#E0B940">{e(a)}</div><div style="font-weight:600;font-size:26px;color:#fff;margin-top:16px">{e(b)}</div></div>' for a,b in p['stats'])
    return f'''<div style="position:absolute;inset:0;background:#F2F3F0"></div><div style="position:absolute;top:80px;left:64px;right:64px">{eyebrow(p['eyebrow'],'#363C52')}<div style="display:flex;gap:24px;margin-top:30px">{cards}</div></div>
<img src="file://{PH/p['photo']}" style="position:absolute;top:470px;left:0;width:1080px;height:880px;object-fit:cover"><div style="position:absolute;top:880px;left:0;right:0;bottom:0;background:linear-gradient(180deg,rgba(37,42,58,0),rgba(37,42,58,.9))"></div>
<div class="serif" style="position:absolute;left:64px;bottom:170px;font-size:62px;line-height:1.08;color:#fff">{e(p['closing'])}</div>
<div style="position:absolute;left:64px;bottom:64px;font-size:22px;color:rgba(255,255,255,.85)">Book a free valuation at <span style="color:#E0B940">duncanure.co.uk/valuation</span></div><img src="{LOGO_W}" style="position:absolute;right:64px;bottom:64px;height:70px">'''


SP2 = Path(os.environ.get('CS_STOCK', PH/'_stock'))  # generic seller photos
def sphoto(name, pos='center'):
    return f'<img src="file://{SP2/name}" style="position:absolute;top:0;left:0;width:1080px;height:760px;object-fit:cover;object-position:{pos}"><div style="position:absolute;top:620px;left:0;right:0;height:140px;background:linear-gradient(180deg,rgba(37,42,58,0),#252A3A)"></div>'
def seller(p):
    cols = ''.join(f'<div style="flex:1;min-width:0;{"padding-right:22px" if i==0 else "padding:0 22px;border-left:1px solid rgba(224,185,64,.6)"}"><div class="serif" style="font-size:{p.get("strip_fs",46)}px;line-height:1.05;color:#E0B940">{e(a)}</div><div style="font-size:19px;line-height:1.35;color:rgba(255,255,255,.82);margin-top:10px">{e(b)}</div></div>' for i,(a,b) in enumerate(p['strip']))
    return f'''{sphoto(p['sphoto'], p.get('pos','center'))}
<div style="position:absolute;top:735px;left:64px;right:64px">{eyebrow(p['eyebrow'])}<div class="serif" style="font-size:66px;line-height:1.06;color:#fff;margin-top:16px">{e(p['headline'])}</div></div>
<div style="position:absolute;top:1000px;left:64px;right:64px;display:flex">{cols}</div>
<div style="position:absolute;left:64px;right:64px;bottom:64px;border-top:1px solid rgba(255,255,255,.14);padding-top:22px;display:flex;justify-content:space-between;align-items:flex-end"><div><div style="font-weight:600;font-size:18px;letter-spacing:.12em;color:#E0B940">{p.get('foot_label','BOOK YOUR FREE VALUATION')}</div><div class="serif" style="font-size:40px;color:#E0B940;margin-top:4px">{p.get('foot_url','duncanure.co.uk/valuation')}</div></div><img src="{LOGO_W}" style="height:70px"></div>'''
def review2(p):
    return f'''{sphoto(p['sphoto'], p.get('pos','center'))}
<div style="position:absolute;top:735px;left:64px;right:64px">{eyebrow(p['stars'])}<div style="font-family:'Cormorant Garamond',Georgia,serif;font-style:italic;font-weight:600;font-size:52px;line-height:1.16;color:#fff;margin-top:20px">&ldquo;{e(p['quote'])}&rdquo;</div><div style="font-weight:600;font-size:26px;color:#fff;margin-top:24px">{e(p['who'])}</div></div>
<div style="position:absolute;top:1035px;left:64px;right:64px;display:flex">{''.join(f'<div style="flex:1;{"padding-right:22px" if i==0 else "padding:0 22px;border-left:1px solid rgba(224,185,64,.6)"}"><div class="serif" style="font-size:46px;line-height:1.05;color:#E0B940">{e(a)}</div><div style="font-size:19px;color:rgba(255,255,255,.82);margin-top:8px">{e(b)}</div></div>' for i,(a,b) in enumerate(p['strip']))}</div>
<div style="position:absolute;left:64px;right:64px;bottom:64px;border-top:1px solid rgba(255,255,255,.14);padding-top:22px;display:flex;justify-content:space-between;align-items:flex-end"><div><div style="font-weight:600;font-size:18px;letter-spacing:.12em;color:#E0B940">BOOK YOUR FREE VALUATION</div><div class="serif" style="font-size:40px;color:#E0B940;margin-top:4px">duncanure.co.uk/valuation</div></div><img src="{LOGO_W}" style="height:70px"></div>'''

# ---- Extra layouts so the feed doesn't repeat one format every post ----
NAVY='#252A3A'; INK='#363C52'; GOLD='#E0B940'; GOLDTXT='#97781F'; OFF='#F2F3F0'
def img(src, x, y, w, h, pos='center'):
    return f'<img src="file://{src}" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{h}px;object-fit:cover;object-position:{pos}">'
def ph(p): return PH/p['photo']
def cta_btn(style=''): return f'<div style="background:{GOLD};color:{INK};border-radius:3px;font-weight:700;font-size:20px;letter-spacing:.06em;padding:20px 26px;{style}">DM ME TO BOOK A VIEWING</div>'
def price_block(price, col='#fff', pcol=GOLD, lab='rgba(255,255,255,.7)', fs=64):
    return f'<div><div style="font-weight:600;font-size:18px;letter-spacing:.12em;color:{lab}">OFFERS OVER</div><div class="serif" style="font-size:{fs}px;line-height:1.05;color:{pcol}">{e(price)}</div></div>'
def foot_seller(dark=True):
    t = 'rgba(255,255,255,.8)' if dark else 'rgba(54,60,82,.8)'; u = GOLD if dark else GOLDTXT; lg = LOGO_W if dark else LOGO_N
    return f'<div style="position:absolute;left:64px;right:64px;bottom:56px;display:flex;justify-content:space-between;align-items:flex-end"><div style="font-size:22px;line-height:1.4;color:{t}">Selling? See what yours is worth at<br><span style="color:{u}">duncanure.co.uk/valuation</span></div><img src="{lg}" style="height:{70 if dark else 52}px"></div>'

def hero(p):
    """Photo-led: full-bleed photo, headline and price over a navy gradient."""
    return f'''{img(ph(p),0,0,1080,1350,p.get('pos','center'))}<div style="position:absolute;left:0;right:0;top:560px;bottom:0;background:linear-gradient(180deg,rgba(37,42,58,0) 0%,rgba(37,42,58,.82) 38%,rgba(37,42,58,.97) 70%)"></div>{badge(p.get('badge'))}
<div style="position:absolute;left:64px;right:64px;bottom:330px">{eyebrow(p['town'])}<div class="serif" style="font-size:{p.get('hfs',76)}px;line-height:1.05;color:#fff;margin-top:16px">{e(p['headline'])}</div>{f'<div style="font-size:26px;line-height:1.4;color:rgba(255,255,255,.85);margin-top:18px">{e(p["sub"])}</div>' if p.get('sub') else ''}</div>
<div style="position:absolute;left:64px;right:64px;bottom:170px;display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid rgba(224,185,64,.6);padding-top:24px">{price_block(p['price'])}{cta_btn()}</div>
{foot_seller()}'''

def light(p):
    """Off-white ground, framed photo, navy type."""
    spec = ''.join(f'<div style="flex:1;{"padding-right:24px" if i==0 else "padding:0 24px;border-left:1px solid rgba(151,120,31,.5)"}"><div class="serif" style="font-size:46px;line-height:1;color:{INK}">{e(a)}</div><div style="font-weight:600;font-size:15px;letter-spacing:.12em;color:rgba(54,60,82,.7);margin-top:10px">{e(b)}</div></div>' for i,(a,b) in enumerate(p['spec']))
    return f'''<div style="position:absolute;inset:0;background:{OFF}"></div>{img(ph(p),64,64,952,640,p.get('pos','center'))}<div style="position:absolute;left:52px;top:52px;width:976px;height:664px;border:1px solid {GOLD}"></div>{f'<div style="position:absolute;top:96px;left:96px;background:rgba(37,42,58,.9);border-left:4px solid {GOLD};border-radius:3px;color:#fff;font-weight:600;font-size:24px;letter-spacing:.12em;padding:14px 20px">{e(p["badge"])}</div>' if p.get('badge') else ''}
<div style="position:absolute;top:760px;left:64px;right:64px">{eyebrow(p['town'], INK)}<div class="serif" style="font-size:66px;line-height:1.05;color:{INK};margin-top:14px">{e(p['headline'])}</div></div>
<div style="position:absolute;top:935px;left:64px;right:64px;display:flex">{spec}</div>
<div style="position:absolute;top:1060px;left:64px;right:64px;display:flex;justify-content:space-between;align-items:flex-end">{price_block(p['price'], pcol=INK, lab='rgba(54,60,82,.7)', fs=60)}{cta_btn()}</div>
{foot_seller(False)}'''

def figure(p):
    """One big gold figure carries the post."""
    return f'''{img(ph(p),0,0,1080,640,p.get('pos','center'))}<div style="position:absolute;top:520px;left:0;right:0;height:120px;background:linear-gradient(180deg,rgba(37,42,58,0),{NAVY})"></div>{badge(p.get('badge'))}
<div style="position:absolute;top:640px;left:64px;right:64px">{eyebrow(p['town'])}<div class="serif" style="font-size:50px;line-height:1.1;color:#fff;margin-top:14px">{e(p['headline'])}</div>
<div class="serif" style="font-size:{p.get('ffs',92)}px;line-height:1;color:{GOLD};margin-top:34px">{e(p['figure'])}</div><div style="font-weight:600;font-size:24px;color:#fff;margin-top:14px">{e(p['figure_label'])}</div>{f'<div style="font-size:19px;color:rgba(255,255,255,.6);margin-top:6px">{e(p["figure_note"])}</div>' if p.get('figure_note') else ''}</div>
<div style="position:absolute;left:64px;right:64px;top:1080px;display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid rgba(224,185,64,.6);padding-top:22px">{price_block(p['price'], fs=56)}{cta_btn()}</div>
{foot_seller()}'''

def features(p):
    """Photo, headline and three feature lines marked with the gold compass symbol."""
    rows = ''.join(f'<div style="display:flex;align-items:center;gap:20px;margin-top:{0 if i==0 else 20}px"><img src="{SYM}" style="width:34px;height:34px;object-fit:contain"><div style="font-size:29px;line-height:1.25;color:#fff">{e(t)}</div></div>' for i,t in enumerate(p['features']))
    return f'''{img(ph(p),0,0,1080,700,p.get('pos','center'))}<div style="position:absolute;top:580px;left:0;right:0;height:120px;background:linear-gradient(180deg,rgba(37,42,58,0),{NAVY})"></div>{badge(p.get('badge'))}
<div style="position:absolute;top:690px;left:64px;right:64px">{eyebrow(p['town'])}<div class="serif" style="font-size:64px;line-height:1.05;color:#fff;margin-top:14px">{e(p['headline'])}</div><div style="margin-top:34px">{rows}</div></div>
<div style="position:absolute;left:64px;right:64px;top:1085px;display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid rgba(224,185,64,.6);padding-top:22px">{price_block(p['price'], fs=56)}{cta_btn()}</div>
{foot_seller()}'''

def split(p):
    """Portrait photo on the left half, navy panel with the 3-part gold strip stacked on the right."""
    rows = ''.join(f'<div style="padding:18px 0;{"border-top:1px solid rgba(224,185,64,.5)" if i else ""}"><div class="serif" style="font-size:40px;line-height:1.05;color:{GOLD}">{e(a)}</div><div style="font-size:20px;line-height:1.35;color:rgba(255,255,255,.82);margin-top:6px">{e(b)}</div></div>' for i,(a,b) in enumerate(p['strip']))
    return f'''{img(SP2/p['sphoto'],0,0,540,1350,p.get('pos','center'))}<div style="position:absolute;left:540px;top:0;right:0;bottom:0;background:url({RAYS}) center/220% no-repeat;opacity:.35"></div>
<img src="{SYM}" style="position:absolute;top:64px;left:588px;width:56px;height:56px;object-fit:contain">
<div style="position:absolute;top:170px;left:588px;right:56px">{eyebrow(p['eyebrow'])}<div class="serif" style="font-size:58px;line-height:1.08;color:#fff;margin-top:18px">{e(p['headline'])}</div><div style="margin-top:36px">{rows}</div>{f'<div style="font-size:24px;line-height:1.45;color:rgba(255,255,255,.85);margin-top:28px;padding-top:24px;border-top:1px solid rgba(224,185,64,.5)">{e(p["sub"])}</div>' if p.get('sub') else ''}</div>
<div style="position:absolute;left:588px;right:56px;bottom:150px;border-top:1px solid rgba(255,255,255,.14);padding-top:20px"><div style="font-weight:600;font-size:17px;letter-spacing:.12em;color:{GOLD}">BOOK YOUR FREE VALUATION</div><div class="serif" style="font-size:34px;color:{GOLD};margin-top:4px">duncanure.co.uk/valuation</div></div><img src="{LOGO_W}" style="position:absolute;right:56px;bottom:56px;height:64px">'''

def seller_light(p):
    """Seller post on an off-white ground with navy type and a dark-gold strip."""
    cols = ''.join(f'<div style="flex:1;min-width:0;{"padding-right:22px" if i==0 else "padding:0 22px;border-left:1px solid rgba(151,120,31,.5)"}"><div class="serif" style="font-size:{p.get("strip_fs",44)}px;line-height:1.05;color:{GOLDTXT}">{e(a)}</div><div style="font-size:19px;line-height:1.35;color:rgba(54,60,82,.85);margin-top:10px">{e(b)}</div></div>' for i,(a,b) in enumerate(p['strip']))
    return f'''<div style="position:absolute;inset:0;background:{OFF}"></div>{img(SP2/p['sphoto'],0,0,1080,700,p.get('pos','center'))}<div style="position:absolute;left:0;right:0;top:700px;height:6px;background:{GOLD}"></div>
<div style="position:absolute;top:750px;left:64px;right:64px">{eyebrow(p['eyebrow'], INK)}<div class="serif" style="font-size:64px;line-height:1.06;color:{INK};margin-top:16px">{e(p['headline'])}</div></div>
<div style="position:absolute;top:1010px;left:64px;right:64px;display:flex">{cols}</div>
<div style="position:absolute;left:64px;right:64px;bottom:56px;border-top:1px solid rgba(54,60,82,.14);padding-top:20px;display:flex;justify-content:space-between;align-items:flex-end"><div><div style="font-weight:600;font-size:18px;letter-spacing:.12em;color:{GOLDTXT}">{p.get('foot_label','BOOK YOUR FREE VALUATION')}</div><div class="serif" style="font-size:40px;color:{INK};margin-top:4px">{p.get('foot_url','duncanure.co.uk/valuation')}</div></div><img src="{LOGO_N}" style="height:52px"></div>'''

def stat3(p):
    """Off-white top with three navy stat cards, photo below."""
    cards = ''.join(f'<div style="flex:1;background:{INK};border-radius:6px;padding:26px 24px"><div class="serif" style="font-size:58px;line-height:1;color:{GOLD}">{e(a)}</div><div style="font-weight:600;font-size:22px;color:#fff;margin-top:14px">{e(b)}</div></div>' for a,b in p['stats'])
    return f'''<div style="position:absolute;inset:0;background:{OFF}"></div><div style="position:absolute;top:72px;left:64px;right:64px">{eyebrow(p['eyebrow'],INK)}<div class="serif" style="font-size:54px;line-height:1.08;color:{INK};margin-top:18px">{e(p['headline'])}</div><div style="display:flex;gap:20px;margin-top:30px">{cards}</div></div>
{img(ph(p),0,520,1080,830,p.get('pos','center'))}<div style="position:absolute;top:900px;left:0;right:0;bottom:0;background:linear-gradient(180deg,rgba(37,42,58,0),rgba(37,42,58,.92))"></div>
<div class="serif" style="position:absolute;left:64px;bottom:170px;font-size:60px;line-height:1.08;color:#fff">{e(p['closing'])}</div>
<div style="position:absolute;left:64px;bottom:64px;font-size:22px;color:rgba(255,255,255,.85)">Book a free valuation at <span style="color:{GOLD}">duncanure.co.uk/valuation</span></div><img src="{LOGO_W}" style="position:absolute;right:64px;bottom:64px;height:70px">'''

def coming(p):
    """Coming soon teaser with no property photos: light starburst ground, one navy card per home."""
    cards = ''.join(f'<div style="background:{INK};border-radius:6px;border-left:6px solid {GOLD};padding:38px 44px 42px;margin-top:{0 if i==0 else 28}px;box-shadow:0 12px 36px rgba(54,60,82,.15)"><div style="font-weight:600;font-size:26px;letter-spacing:.12em;color:{GOLD}">{e(a)}</div><div class="serif" style="font-size:68px;line-height:1.08;color:#fff;margin-top:14px">{e(b)}</div></div>' for i,(a,b) in enumerate(p['homes']))
    return f'''<div style="position:absolute;inset:0;background:{OFF} url({RAYS_L}) center/cover no-repeat"></div>
<div style="position:absolute;top:72px;left:64px;background:{NAVY};border-left:4px solid {GOLD};border-radius:3px;color:#fff;font-weight:600;font-size:28px;letter-spacing:.12em;padding:16px 24px">COMING SOON</div>
<img src="{SYM}" style="position:absolute;top:60px;right:64px;width:88px;height:88px;object-fit:contain">
<div class="serif" style="position:absolute;top:200px;left:64px;right:64px;font-size:100px;line-height:1.04;color:{INK}">{e(p['headline'])}</div>
<div style="position:absolute;top:470px;left:64px;right:64px">{cards}</div>
<div style="position:absolute;left:64px;top:1070px;background:{GOLD};color:{INK};border-radius:3px;font-weight:700;font-size:24px;letter-spacing:.06em;padding:24px 34px">DM ME FOR AN EARLY VIEWING</div>
{foot_seller(False)}'''

def greeting(p):
    """Plain seasonal greeting: navy, starburst, symbol, logo. No sales message."""
    return f'''<div style="position:absolute;inset:0;background:url({RAYS}) center/150% no-repeat;opacity:.45"></div><div style="position:absolute;inset:48px;border:1px solid rgba(224,185,64,.6)"></div>
<div style="position:absolute;top:300px;left:100px;right:100px;text-align:center"><img src="{SYM}" style="width:150px;height:150px;object-fit:contain"><div class="serif" style="font-size:136px;line-height:1.04;color:#fff;margin-top:56px">{e(p['headline'])}</div><div style="width:64px;height:2px;background:{GOLD};margin:48px auto 0"></div><div style="font-size:32px;line-height:1.5;color:rgba(255,255,255,.85);margin-top:40px">{e(p['sub'])}</div></div>
<img src="{LOGO_W}" style="position:absolute;left:50%;transform:translateX(-50%);bottom:110px;height:84px">'''

R = dict(SELLER=seller, REVIEW2=review2, T1=t1, T5=t5, CTA=cta, REVIEW=review, STAT=stat,
         HERO=hero, LIGHT=light, FIGURE=figure, FEATURES=features, SPLIT=split, SELLER_LIGHT=seller_light, STAT3=stat3,
         COMING=coming, GREETING=greeting)

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        b = await pw.chromium.launch(); pg = await b.new_page(viewport={'width':1080,'height':1350})
        for p in m.POSTS:
            doc = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><section>{R[p["tpl"]](p)}</section></body></html>'
            f = OUT/f'post-{p["id"]}.html'; f.write_text(doc)
            await pg.goto(f'file://{f}'); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
            await pg.screenshot(path=str(OUT/f'post-{p["id"]}.png'), clip=dict(x=0,y=0,width=1080,height=1350))
            print('rendered', p['id'])
        await b.close()
asyncio.run(main())
