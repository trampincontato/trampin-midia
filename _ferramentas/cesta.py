"""TikTok 23/12/2026 — "A cesta de Natal do profissional que salvou minha casa".
Estrutura da trend "brr basket" (cesta de presente montada item por item, termina na entrega), puxada para o calor e
os temporais de Mato Grosso e para a avaliação no TRAMPIN. Sem pessoa na câmera, ilustração 100% por código."""
from video import *
import subprocess, shutil, sys

D = 23.5
BY = 990
BX = 470  # centro da cesta (puxado pra esquerda por causa dos botões do TikTok)

def sv(w, hgt, inner, vb=None):
    vb = vb or f"0 0 {w} {hgt}"
    return f'<svg width="{w}" height="{hgt}" viewBox="{vb}" xmlns="http://www.w3.org/2000/svg">{inner}</svg>'

# ---------- itens ----------
def protetor():
    return sv(190, 330,
        '<rect x="45" y="0" width="100" height="60" rx="14" fill="#FFFFFF" stroke="#252A31" stroke-width="6"/>'
        '<path d="M30 60 H160 L175 330 H15 Z" fill="#F47B20" stroke="#252A31" stroke-width="6" stroke-linejoin="round"/>'
        '<circle cx="95" cy="130" r="34" fill="#FFD36B"/>'
        + "".join(f'<path d="M95 {130-52} v-14" stroke="#FFD36B" stroke-width="8" stroke-linecap="round" transform="rotate({a} 95 130)"/>' for a in range(0, 360, 45))
        + '<text x="95" y="225" text-anchor="middle" font-family="PJS" font-weight="800" font-size="40" fill="#fff">FPS</text>'
          '<text x="95" y="275" text-anchor="middle" font-family="PJS" font-weight="800" font-size="52" fill="#fff">50</text>')

def capa():
    return sv(250, 320,
        '<path d="M125 10 C 80 10, 60 50, 62 90 L 20 300 H 230 L 188 90 C 190 50, 170 10, 125 10 Z" fill="#3D8BD9" stroke="#252A31" stroke-width="6" stroke-linejoin="round"/>'
        '<path d="M90 70 C 95 40, 155 40, 160 70 C 150 95, 100 95, 90 70 Z" fill="#2A6FB5"/>'
        '<path d="M125 100 V 300" stroke="#252A31" stroke-width="5"/>'
        + "".join(f'<circle cx="138" cy="{y}" r="7" fill="#FFFFFF"/>' for y in (140, 190, 240))
        + "".join(f'<path d="M{x} {y} c-7 11 -10 17 -10 22 a10 10 0 0 0 20 0 c0 -5 -3 -11 -10 -22z" fill="#BFE3FF"/>' for x, y in ((55, 150), (200, 200), (75, 240))))

def luvas():
    def luva(dx, rot, col):
        return (f'<g transform="translate({dx} 0) rotate({rot} 80 200)">'
                f'<path d="M30 300 V 140 C 30 125, 50 125, 50 140 V 60 C 50 45, 72 45, 72 60 V 130 V 40 C 72 25, 96 25, 96 40 V 130 V 50 C 96 35, 120 35, 120 50 V 140 V 80 C 120 66, 142 66, 142 80 V 220 C 142 260, 120 300, 100 300 Z" '
                f'fill="{col}" stroke="#252A31" stroke-width="6" stroke-linejoin="round"/>'
                f'<rect x="26" y="262" width="120" height="44" rx="8" fill="#252A31"/></g>')
    return sv(300, 320, luva(0, -8, "#737B86") + luva(120, 8, "#F47B20"))

def panetone():
    return sv(260, 280,
        '<path d="M30 120 C 30 30, 230 30, 230 120 Z" fill="#8B5A2B" stroke="#252A31" stroke-width="6"/>'
        '<path d="M70 70 l8 6 M130 55 l-6 8 M180 75 l8 4 M105 95 l6 -6 M160 100 l-6 -6" stroke="#5A3410" stroke-width="7" stroke-linecap="round"/>'
        '<path d="M22 115 H238 L226 270 H34 Z" fill="#FFFFFF" stroke="#252A31" stroke-width="6" stroke-linejoin="round"/>'
        + "".join(f'<rect x="{40 + i*40}" y="120" width="18" height="146" fill="#F47B20"/>' for i in range(5))
        + '<rect x="22" y="170" width="216" height="36" fill="#252A31"/>'
          '<text x="130" y="197" text-anchor="middle" font-family="PJS" font-weight="800" font-size="26" fill="#fff">BOAS FESTAS</text>')

def estrelas():
    star = ICONS["star"].split('"')[1]
    st = "".join(f'<g transform="translate({28 + i*80} 40) scale(3)"><path d="{star}" fill="#F47B20" stroke="#D96113" stroke-width="1.2" stroke-linejoin="round"/></g>' for i in range(5))
    return sv(460, 250,
        '<rect x="6" y="6" width="448" height="238" rx="34" fill="#FFFFFF" stroke="#252A31" stroke-width="8"/>'
        + st +
        '<rect x="40" y="150" width="380" height="18" rx="9" fill="#E3E7EB"/>'
        '<rect x="40" y="186" width="270" height="18" rx="9" fill="#E3E7EB"/>')

def cesta_fundo():
    return sv(760, 820,
        '<ellipse cx="380" cy="150" rx="350" ry="70" fill="#7A4A22"/>'
        '<path d="M70 150 C 70 -120, 690 -120, 690 150" stroke="#B9783E" stroke-width="34" fill="none" stroke-linecap="round"/>'
        '<path d="M70 150 C 70 -120, 690 -120, 690 150" stroke="#8B5A2B" stroke-width="10" fill="none" stroke-linecap="round" stroke-dasharray="18 22"/>', vb="0 -300 760 820")

def cesta_frente():
    weave = ""
    for r in range(5):
        y = 175 + r * 62
        for c in range(13):
            x = 52 + c * 52 + (26 if r % 2 else 0)
            weave += f'<rect x="{x}" y="{y}" width="44" height="50" rx="12" fill="#C8863F"/>'
    return sv(760, 520,
        '<defs><clipPath id="cb"><path d="M30 150 H730 L660 500 H100 Z"/></clipPath></defs>'
        '<path d="M30 150 H730 L660 500 H100 Z" fill="#A86A30" stroke="#252A31" stroke-width="8" stroke-linejoin="round"/>'
        f'<g clip-path="url(#cb)">{weave}</g>'
        '<path d="M30 150 H730 L660 500 H100 Z" fill="none" stroke="#252A31" stroke-width="8" stroke-linejoin="round"/>'
        '<rect x="14" y="128" width="732" height="50" rx="25" fill="#D99A55" stroke="#252A31" stroke-width="8"/>'
        # laço laranja
        '<path d="M380 190 C 320 140, 270 170, 300 210 C 320 235, 360 215, 380 200 Z" fill="#F47B20" stroke="#252A31" stroke-width="6"/>'
        '<path d="M380 190 C 440 140, 490 170, 460 210 C 440 235, 400 215, 380 200 Z" fill="#F47B20" stroke="#252A31" stroke-width="6"/>'
        '<path d="M370 205 L 340 290 L 368 278 L 380 300 L 392 278 L 420 290 L 390 205 Z" fill="#D96113" stroke="#252A31" stroke-width="6" stroke-linejoin="round"/>'
        '<circle cx="380" cy="200" r="20" fill="#D96113" stroke="#252A31" stroke-width="6"/>')

# x (centro), y do topo em repouso, rotação, momento da queda
ITENS = [
    (protetor, 190, 330, 300, BY + 160 - 260, -10, 3.6),
    (capa,     250, 320, 620, BY + 160 - 250, 9, 6.0),
    (luvas,    300, 320, 470, BY + 160 - 300, -3, 8.4),
    (panetone, 260, 280, 400, BY + 160 - 210, 5, 10.8),
]
LABELS = [
    (3.2, 6.0, 1, "Protetor solar", "Porque o sol de Mato Grosso<br>não tira folga nem no Natal."),
    (6.0, 8.4, 2, "Capa de chuva", "Pro temporal das 4 da tarde,<br>que também não avisa."),
    (8.4, 10.8, 3, "Luva nova", "EPI é o presente<br>que protege o ano inteiro."),
    (10.8, 13.2, 4, "Panetone", "Porque é Natal, né?<br>Ninguém é de ferro."),
    (13.2, 16.4, 5, "5 estrelas + comentário", 'O único item que fica<br>no <span class="o">perfil dele</span> o ano todo.'),
]

EXTRA_CSS = """
.stage{position:absolute;inset:0;display:none;background:#F3F5F7}
.it{position:absolute;will-change:transform}
.lab{position:absolute;left:%dpx;right:%dpx;top:%dpx;display:none}
.glow{position:absolute;width:760px;height:760px;border-radius:50%%;background:radial-gradient(circle,rgba(244,123,32,.45) 0,rgba(244,123,32,0) 65%%);opacity:0}
.cnt{display:inline-flex;align-items:center;gap:14px;background:#252A31;color:#fff;border-radius:999px;padding:14px 30px;font-family:PJS;font-weight:800;font-size:36px}
""" % (PADL, PADR - 40, PADT - 30)

EXTRA_JS = """
const _st=setTime; setTime=function(t){_st(t);
 document.querySelectorAll('.stage').forEach(s=>{s.style.display=(t>=+s.dataset.in&&t<+s.dataset.out)?'block':'none'});
 document.querySelectorAll('.lab').forEach(l=>{const a=+l.dataset.a,b=+l.dataset.b; const on=t>=a&&t<b; l.style.display=on?'block':'none';
   if(on){let p=Math.min(1,(t-a)/0.3); p=1-Math.pow(1-p,3); l.style.opacity=p; l.style.transform=`translateY(${(1-p)*40}px)`;}});
 document.querySelectorAll('.it').forEach(e=>{const a=+e.dataset.t, r=+e.dataset.r, mode=e.dataset.m;
   if(t<a){e.style.opacity=0;return;} e.style.opacity=1; let k=t-a; let y;
   if(mode=='drop'){ const T=0.5; if(k<T){const p=k/T; y=-1300*(1-p*p);} else {const q=k-T; y=-38*Math.abs(Math.sin(q*9))*Math.exp(-q*6);}
     e.style.transform=`translateY(${y}px) rotate(${r}deg)`;}
   else { let p=Math.min(1,k/0.45); const s=0.3+0.7*(1-Math.pow(1-p,3))+(p<1?Math.sin(p*Math.PI)*0.12:0);
     const fl=Math.sin(Math.max(0,k-0.45)*3)*10; e.style.transform=`translateY(${fl}px) scale(${s}) rotate(${r}deg)`;}
 });
 document.querySelectorAll('.glow').forEach(g=>{const a=+g.dataset.t; const k=t-a; g.style.opacity=k<0?0:Math.min(1,k/0.4)*(0.8+0.2*Math.sin(k*5));});
}
"""

def stage(a, b):
    back = f'<div style="position:absolute;left:{BX-380}px;top:{BY-300}px">{cesta_fundo()}</div>'
    front = f'<div style="position:absolute;left:{BX-380}px;top:{BY}px;z-index:5">{cesta_frente()}</div>'
    items = ""
    for fn, w, hh, x, y, r, t in ITENS:
        items += f'<div class="it" data-t="{t}" data-r="{r}" data-m="drop" style="left:{x - w//2}px;top:{y}px;z-index:3;opacity:0">{fn()}</div>'
    glow = f'<div class="glow" data-t="13.3" style="left:{BX-380}px;top:{BY-530}px;z-index:4"></div>'
    star = f'<div class="it" data-t="13.3" data-r="-4" data-m="pop" style="left:{BX-230}px;top:{BY-270}px;z-index:6;opacity:0">{estrelas()}</div>'
    labs = ""
    for la, lb, n, t1, t2 in LABELS:
        final = n == 5
        labs += (f'<div class="lab" data-a="{la}" data-b="{lb}">'
                 f'<div class="cnt" style="{"background:#F47B20" if final else ""}">{icon("star" if final else "check",38,"#fff",2.6)} ITEM {n}/5{" · O PRINCIPAL" if final else ""}</div>'
                 f'<div class="h" style="font-size:{86 if final else 104}px;margin-top:30px">{t1}</div>'
                 f'<div style="font-size:44px;font-weight:600;color:#252A31;margin-top:24px;line-height:1.3">{t2}</div></div>')
    return (f'<div class="stage grain" data-in="{a}" data-out="{b}">{back}{items}{glow}{star}{front}{labs}</div>')

def build():
    hook = sc("dark", 0, 3.2,
              el(f'<div style="display:inline-flex;align-items:center;gap:14px;background:{OR};color:#fff;border-radius:999px;padding:16px 32px;'
                 f'font-family:PJS;font-weight:800;font-size:36px">{icon("star",40,"#fff",2.4)} CESTA DE NATAL · VERSÃO MT</div>', -1, "fade",
                 "align-self:flex-start;margin-bottom:56px"),
              el(h(["Montando a cesta", "de Natal pro", '<span class="o">profissional</span>'], 100, "#fff"), -1, "fade"),
              el(f'<div style="font-size:54px;color:#fff;font-weight:700;margin-top:44px;line-height:1.3">que salvou a minha casa<br>em 2026. 🧺</div>', 0.8, "up"),
              el(f'<div style="font-size:38px;color:{CI};font-weight:600;margin-top:40px">Pedreiro, eletricista, encanador, pintor…</div>', 1.6, "up"))
    s = [
        hook,
        stage(3.2, 16.4),
        sc("dark", 16.4, 19.4,
           el(h(["O último item", 'não custa <span class="o">nada.</span>'], 110, "#fff"), 16.45, "up"),
           el(f'<div style="font-size:48px;color:#fff;font-weight:600;margin-top:50px;line-height:1.35">Contratou pelo TRAMPIN?<br>Avalia. Sua nota fica no perfil<br>e ajuda <span class="o">quem faz bem</span> a aparecer.</div>', 17.0, "up")),
        sc("light", 19.4, 21.6,
           el(f'<div style="background:#fff;border-radius:34px;padding:36px 40px;box-shadow:0 10px 30px rgba(37,42,49,.08)">'
              f'<div class="h" style="font-size:40px;color:{OR}">PRECISA DE SERVIÇO?</div>'
              f'<div class="h" style="font-size:58px;margin-top:12px">Publica o pedido e<br>recebe propostas.</div></div>', 19.45, "left"),
           el(f'<div style="background:{GR};color:#fff;border-radius:34px;padding:36px 40px;margin-top:30px">'
              f'<div class="h" style="font-size:40px;color:{OR}">FAZ O SERVIÇO?</div>'
              f'<div class="h" style="font-size:58px;margin-top:12px">Perfil grátis, portfólio<br>e pedidos da sua cidade.</div></div>', 19.8, "left")),
        sc("orange", 21.6, D + 1,
           el(logo(64, mono="#fff"), 21.65, "pop", "margin-bottom:50px"),
           el(h(["Quem faz bem,", "aparece."], 118, "#fff"), 21.8),
           el(f'<div style="font-size:40px;color:#fff;margin-top:36px;font-weight:600">{icon("pin",40,"#fff",2.4)} 11 cidades de Mato Grosso</div>', 22.1),
           el(f'<div style="display:inline-block;margin-top:40px;background:{GR};color:#fff;border-radius:26px;padding:26px 38px;font-family:PJS;font-weight:800;font-size:52px">Grátis · link na bio</div>', 22.3, "up")),
    ]
    return "".join(s)

def main(name="cesta", bpm=100):
    from playwright.sync_api import sync_playwright
    out = ROOT / "out"; out.mkdir(exist_ok=True)
    html = page(build(), W, H, CSS + EXTRA_CSS).replace("</body>", f"<script>{JS}{EXTRA_JS}setTime(0)</script></body>")
    fr = ROOT / "frames" / name
    shutil.rmtree(fr, ignore_errors=True); fr.mkdir(parents=True)
    only = [float(x) for x in sys.argv[1:]]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
        pg.set_content(html, wait_until="load"); pg.wait_for_timeout(200)
        if only:
            for t in only:
                pg.evaluate(f"setTime({t})"); pg.screenshot(path=str(out / f"chk_{t:05.2f}.jpg"), type="jpeg", quality=80)
            b.close(); return
        for i in range(int(D * FPS)):
            pg.evaluate(f"setTime({i / FPS})")
            pg.screenshot(path=str(fr / f"{i:04d}.jpg"), type="jpeg", quality=92)
        b.close()
    wav = out / f"{name}.wav"
    subprocess.run([sys.executable, str(ROOT / "music.py"), str(D), str(wav), str(bpm)], check=True)
    mp4 = out / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(fr / "%04d.jpg"), "-i", str(wav),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high",
                    "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-shortest", "-movflags", "+faststart", str(mp4)], check=True)
    print(name, "ok", D)

if __name__ == "__main__":
    main()
