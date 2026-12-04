"""Estático IG 05/12/2026 — trend "My Kind of Christmas Tree": a árvore de Natal com os 7 profissionais como enfeites."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import page, render_pngs, logo, symbol, OR, OR2, GR, CI, GE, BR

W, H = 1080, 1350
OUT = sys.argv[1] if len(sys.argv) > 1 else "out_arvore"

# ícones de ofício (grade 24x24, traço)
IC = {
 "Eletricista": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 "Pintor": '<rect x="3" y="3" width="15" height="6" rx="1.5"/><path d="M18 6h2.5v5H11v3"/><rect x="9.5" y="14" width="3" height="7" rx="1"/>',
 "Encanador": '<path d="M12 3C9 7.5 6 10.6 6 14a6 6 0 0 0 12 0c0-3.4-3-6.5-6-11z"/>',
 "Pedreiro": '<rect x="2.5" y="5" width="8.5" height="5" rx="1"/><rect x="13" y="5" width="8.5" height="5" rx="1"/><rect x="7.75" y="12" width="8.5" height="5" rx="1"/><path d="M2.5 12v5h3M21.5 12v5h-3"/>',
 "Gesseiro": '<path d="M3 5h18"/><path d="M5 5v3a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V5"/><path d="M12 10v4"/><circle cx="12" cy="16.5" r="2.5"/>',
 "Carpinteiro": '<path d="M14 4l6 6"/><path d="M17 7L6 18"/><path d="M4 16l4 4"/><path d="M12 3.5l2 -1.5 6 6-1.5 2"/>',
 "Servente": '<path d="M4 8h12l-1.5 8h-9z"/><path d="M16 9h3l1.5 3"/><circle cx="8" cy="19" r="2"/><path d="M6 16l-2 3"/>',
}

def orn(x, y, name, size=92):
    ic = (f'<svg width="{int(size*.5)}" height="{int(size*.5)}" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" '
          f'stroke-linecap="round" stroke-linejoin="round">{IC[name]}</svg>')
    return f"""<div class="orn" style="left:{x}px;top:{y}px">
  <div class="cap"></div><div class="ball" style="width:{size}px;height:{size}px">{ic}</div>
  <div class="nm">{name}</div></div>"""

CSS = """
.title{position:absolute;left:80px;right:80px;top:128px;text-align:center}
.orn{position:absolute;transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center}
.orn .cap{width:30px;height:16px;background:#C9CED6;border-radius:5px 5px 2px 2px;margin-bottom:-3px;position:relative;z-index:2}
.orn .ball{border-radius:50%;background:radial-gradient(circle at 32% 28%,#FFA65C 0%,#F47B20 45%,#D96113 100%);
 display:flex;align-items:center;justify-content:center;box-shadow:0 10px 24px rgba(0,0,0,.35), inset 0 -6px 12px rgba(0,0,0,.12)}
.orn .nm{margin-top:12px;font-family:'PJS';font-weight:800;font-size:27px;color:#fff;letter-spacing:-.01em;
 background:rgba(255,255,255,.12);border-radius:999px;padding:.18em .7em}
.gift{position:absolute;display:flex;align-items:center;justify-content:center;text-align:center;font-family:'PJS';font-weight:800;
 border-radius:14px;line-height:1.05;letter-spacing:-.02em}
.foot{position:absolute;left:80px;right:80px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font-size:29px;font-weight:600;color:#737B86}
"""

def tree_svg():
    cx = 540
    tiers = [(380, 640, 230), (500, 860, 350), (660, 1090, 450)]
    cols = ["#2E7A55", "#256B4A", "#1D5C3F"]
    paths = f'<rect x="{cx-46}" y="1070" width="92" height="64" rx="10" fill="#8A5A34"/>'
    for (ty, by, hw), c in zip(tiers, cols):
        paths += (f'<path d="M{cx} {ty} L{cx+hw} {by} Q{cx} {by+40} {cx-hw} {by} Z" fill="{c}" '
                  f'stroke="#163f2d" stroke-width="2" stroke-linejoin="round"/>')
    pts = [(470,560),(610,575),(330,800),(715,612),(540,760),(250,1030),(830,1030),(540,960),(440,1040),(640,1040),(600,470),(480,690)]
    lights = "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="#FFD08A" fill-opacity=".22"/><circle cx="{x}" cy="{y}" r="6.5" fill="{"#FFD08A" if i%2 else "#fff"}"/>' for i,(x,y) in enumerate(pts))
    return (f'<svg style="position:absolute;left:0;top:0" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{paths}{lights}</svg>')

def build():
    star = (f'<div style="position:absolute;left:540px;top:372px;transform:translate(-50%,-50%);width:108px;height:108px;border-radius:50%;'
            f'background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 14px rgba(244,123,32,.25),0 0 60px rgba(244,123,32,.65)">'
            f'{symbol(70, OR)}</div>')
    orns = (orn(540, 545, "Eletricista")
            + orn(410, 730, "Pintor") + orn(670, 730, "Encanador")
            + orn(330, 905, "Pedreiro") + orn(750, 905, "Gesseiro")
            + orn(215, 1050, "Carpinteiro") + orn(865, 1050, "Servente"))
    gifts = (f'<div class="gift" style="left:290px;top:1140px;width:210px;height:92px;background:#fff;color:{GR};font-size:36px;'
             f'box-shadow:inset 0 0 0 0 #000;border-top:16px solid {OR}">Grátis</div>'
             f'<div class="gift" style="left:580px;top:1140px;width:210px;height:92px;background:{OR};color:#fff;font-size:25px;'
             f'border-top:16px solid #fff">11 cidades<br>de MT</div>')
    title = ('<div class="title"><div class="h" style="font-size:72px;color:#fff">Esse ano, minha árvore<br>'
             'de Natal é <span class="o">outra.</span></div></div>')
    top = f'<div style="position:absolute;left:80px;top:60px">{logo(36, dark=True)}</div>'
    foot = ('<div class="foot"><span style="color:rgba(255,255,255,.8)">Quem faz bem, aparece.</span>'
            '<span style="color:#fff;font-family:PJS;font-weight:800">trampin.com.br</span></div>')
    bg = ('<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 42%,#3A2A1E 0%,#252A31 55%,#1B1F25 100%)"></div>'
          '<div style="position:absolute;left:0;right:0;bottom:0;height:150px;background:linear-gradient(transparent,rgba(0,0,0,.25))"></div>')
    snow = "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;background:#fff;opacity:{o}"></div>'
                   for x, y, s, o in [(90,330,6,.35),(980,300,5,.3),(150,560,4,.25),(960,620,6,.3),(70,880,5,.25),(1010,860,4,.3),(120,1120,5,.25),(990,1150,6,.3),(260,300,4,.2),(840,380,4,.25)])
    body = f'<div class="c grain" style="background:{GR}">{bg}{snow}{top}{title}{tree_svg()}{star}{orns}{gifts}{foot}</div>'
    return page(body, W, H, CSS)

if __name__ == "__main__":
    render_pngs([("arvore_ig.png", build(), W, H)], OUT)
    print("ok", OUT)
