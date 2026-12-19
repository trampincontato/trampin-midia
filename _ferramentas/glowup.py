"""TikTok 20/12/2026 — "Glow up de fim de ano: versão casa". Formato antes x depois ilustrado (corte no beat),
estrutura da trend de "glow up" (sequência de transformação) puxada para a casa. Sem pessoa na câmera, ilustração 100% por código."""
from video import *
import subprocess, shutil, sys

D = 23.5
CARD = 860

# ---------- ilustrações (viewBox 860x860) ----------
def svg(inner):
    return (f'<svg width="{CARD}" height="{CARD}" viewBox="0 0 860 860" xmlns="http://www.w3.org/2000/svg">'
            '<defs><filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>'
            '<filter id="bl2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="8"/></filter></defs>'
            f'{inner}</svg>')

def fachada(after):
    sky = '<rect width="860" height="860" fill="%s"/>' % ("#9ED3F5" if after else "#B9BEC3")
    sun = '<circle cx="720" cy="130" r="60" fill="#FFD36B"/>' if after else ""
    roof = '<polygon points="140,300 430,120 720,300" fill="%s"/>' % ("#C8663C" if after else "#8E6A5A")
    ground = '<rect y="740" width="860" height="120" fill="%s"/>' % ("#7E9C5A" if after else "#8B7B66")
    if after:
        wall = ('<rect x="50" y="300" width="760" height="440" fill="#F6E6CF"/>'
                '<rect x="40" y="288" width="780" height="26" rx="6" fill="#D96113"/>'
                '<rect x="50" y="700" width="760" height="40" fill="#737B86"/>')
        gate = "".join(f'<rect x="{336 + i * 28}" y="470" width="12" height="270" rx="4" fill="#252A31"/>' for i in range(7))
        gate += '<rect x="326" y="462" width="208" height="16" rx="6" fill="#252A31"/><rect x="326" y="610" width="208" height="12" fill="#252A31"/>'
        extra = ('<rect x="120" y="600" width="90" height="100" rx="10" fill="#5E8C3A"/><circle cx="165" cy="590" r="46" fill="#6FA444"/>'
                 '<rect x="650" y="600" width="90" height="100" rx="10" fill="#5E8C3A"/><circle cx="695" cy="590" r="46" fill="#6FA444"/>')
    else:
        wall = ('<rect x="50" y="300" width="760" height="440" fill="#A8A299"/>'
                '<rect x="40" y="288" width="780" height="26" rx="6" fill="#8D877E"/>')
        bricks = ""
        for (bx, by) in [(110, 360), (590, 420), (180, 560), (640, 600)]:
            for r in range(3):
                for c in range(3):
                    bricks += f'<rect x="{bx + c * 46 + (r % 2) * 22}" y="{by + r * 26}" width="40" height="20" rx="3" fill="#B5674A" opacity=".9"/>'
        stains = ('<ellipse cx="250" cy="725" rx="200" ry="60" fill="#5F5A52" opacity=".45" filter="url(#bl2)"/>'
                  '<ellipse cx="650" cy="730" rx="170" ry="50" fill="#5F5A52" opacity=".45" filter="url(#bl2)"/>'
                  '<path d="M720 310 L705 370 L725 410 L700 470 L715 520" stroke="#4E4A44" stroke-width="5" fill="none"/>')
        wall += bricks + stains
        gate = "".join(f'<rect x="{336 + i * 28}" y="{470 + (i % 3) * 6}" width="12" height="{270 - (i % 3) * 6}" rx="2" fill="#7A5A44"/>' for i in range(7))
        gate += '<rect x="326" y="466" width="208" height="14" fill="#6B4C38" transform="rotate(-2 430 470)"/>'
        extra = '<rect x="140" y="690" width="70" height="50" fill="#6E6A63" opacity=".6"/>'
    return svg(sky + sun + roof + ground + wall + gate + extra)

def sala(after):
    wall = '<rect width="860" height="860" fill="#E9E4DC"/>'
    floor = '<rect y="690" width="860" height="170" fill="#B88A5E"/>'
    win = ('<rect x="560" y="250" width="220" height="250" rx="10" fill="#9ED3F5" stroke="#FFFFFF" stroke-width="14"/>'
           '<path d="M670 250V500M560 375H780" stroke="#FFFFFF" stroke-width="10"/>')
    frame = '<rect x="120" y="300" width="200" height="140" rx="6" fill="#F47B20" stroke="#252A31" stroke-width="10"/>'
    sofa = ('<rect x="80" y="540" width="440" height="140" rx="40" fill="#4A525C"/>'
            '<rect x="100" y="480" width="400" height="110" rx="36" fill="#58616C"/>'
            '<rect x="60" y="560" width="70" height="120" rx="30" fill="#3E454E"/><rect x="470" y="560" width="70" height="120" rx="30" fill="#3E454E"/>')
    plant = '<rect x="640" y="600" width="80" height="90" rx="10" fill="#C8663C"/><ellipse cx="680" cy="560" rx="70" ry="70" fill="#5E8C3A"/>'
    if after:
        ceil = ('<rect width="860" height="150" fill="#FFFFFF"/>'
                '<rect x="0" y="150" width="860" height="26" fill="#FFE2B0" filter="url(#bl)"/>'
                '<rect x="0" y="146" width="860" height="10" fill="#FFF4DE"/>'
                '<rect x="0" y="160" width="860" height="160" fill="url(#gl)" opacity=".9"/>'
                + "".join(f'<circle cx="{x}" cy="75" r="16" fill="#FFF6E0"/><circle cx="{x}" cy="90" r="40" fill="#FFD9A0" opacity=".55" filter="url(#bl2)"/>' for x in (180, 430, 680)))
        defs = '<defs><linearGradient id="gl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFD9A0" stop-opacity=".7"/><stop offset="1" stop-color="#FFD9A0" stop-opacity="0"/></linearGradient></defs>'
        return svg(defs + wall + ceil + win + frame + floor + sofa + plant)
    ceil = ('<rect width="860" height="120" fill="#D9D3C9"/>'
            '<path d="M430 120 C 425 180, 438 220, 430 270" stroke="#252A31" stroke-width="5" fill="none"/>'
            '<rect x="418" y="266" width="24" height="26" rx="4" fill="#3A3F46"/>'
            '<circle cx="430" cy="312" r="24" fill="#FFF1C2"/><circle cx="430" cy="312" r="60" fill="#FFF1C2" opacity=".25" filter="url(#bl2)"/>'
            '<path d="M120 120 L160 160 L150 200" stroke="#9A9286" stroke-width="5" fill="none"/>')
    dark = '<rect width="860" height="860" fill="#1C2026" opacity=".38"/>'
    return svg(wall + ceil + win + frame + floor + sofa + plant + dark)

def cozinha(after):
    wall = '<rect width="860" height="860" fill="#DDE3E8"/>'
    tiles = "".join(f'<rect x="{x}" y="{y}" width="100" height="60" fill="none" stroke="#C7CFD6" stroke-width="3"/>' for x in range(0, 860, 100) for y in range(0, 240, 60))
    top = ('<rect x="60" y="240" width="740" height="44" rx="8" fill="#737B86"/>'
           '<path d="M370 240 v-70 q0 -30 30 -30 h50 q20 0 20 20" stroke="#B6BDC4" stroke-width="16" fill="none" stroke-linecap="round"/>')
    cab = ('<rect x="90" y="284" width="680" height="470" fill="#F3F5F7" stroke="#C7CFD6" stroke-width="6"/>'
           '<rect x="150" y="314" width="560" height="420" fill="#3A3F46"/>'
           '<polygon points="90,284 150,314 150,734 90,754" fill="#FFFFFF" stroke="#C7CFD6" stroke-width="4"/>'
           '<polygon points="770,284 710,314 710,734 770,754" fill="#FFFFFF" stroke="#C7CFD6" stroke-width="4"/>')
    floor = '<rect y="754" width="860" height="106" fill="#B88A5E"/>'
    if after:
        pipe = ('<path d="M430 314 V430 q0 60 60 60 q60 0 60 -60 V400 H710" stroke="#FFFFFF" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                '<rect x="412" y="380" width="36" height="20" rx="4" fill="#D96113"/>')
        items = ('<rect x="190" y="640" width="60" height="94" rx="12" fill="#F47B20"/><rect x="265" y="660" width="54" height="74" rx="10" fill="#6FA8DC"/>'
                 '<rect x="600" y="650" width="70" height="84" rx="12" fill="#7E9C5A"/>')
        ok = f'<circle cx="640" cy="560" r="50" fill="#FFFFFF"/><path d="M618 560l15 15 28-30" stroke="#2E9E5B" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        return svg(wall + tiles + top + cab + pipe + items + ok + floor)
    pipe = ('<path d="M430 314 V430 q0 60 60 60 q60 0 60 -60 V400 H710" stroke="#8D949B" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            '<rect x="412" y="380" width="36" height="20" rx="4" fill="#6B5A4A"/>'
            '<path d="M380 410 h-20 M478 470 h-30" stroke="#5E5040" stroke-width="10" stroke-linecap="round"/>')
    drops = "".join(f'<path d="M{x} {y} c-10 16 -14 24 -14 32 a14 14 0 0 0 28 0 c0 -8 -4 -16 -14 -32z" fill="#6FA8DC"/>' for x, y in ((490, 520), (490, 580), (430, 450)))
    bucket = '<polygon points="420,640 560,640 545,734 435,734" fill="#C9483A"/><ellipse cx="490" cy="640" rx="70" ry="14" fill="#A93A2E"/>'
    puddle = '<ellipse cx="560" cy="742" rx="160" ry="22" fill="#6FA8DC" opacity=".75"/>'
    dark = '<rect width="860" height="860" fill="#1C2026" opacity=".25"/>'
    return svg(wall + tiles + top + cab + pipe + drops + bucket + floor + puddle + dark)

def prateleira(after):
    wall = '<rect width="860" height="860" fill="#E3DCD0"/>'
    floor = '<rect y="720" width="860" height="140" fill="#9C7451"/>'
    if after:
        sh = ""
        for y in (330, 560):
            sh += (f'<rect x="150" y="{y}" width="560" height="30" rx="5" fill="#C98B55"/>'
                   f'<path d="M210 {y + 30} v40 h40 M650 {y + 30} v40 h-40" stroke="#252A31" stroke-width="10" fill="none" stroke-linejoin="round"/>')
        books = "".join(f'<rect x="{180 + i * 44}" y="{330 - hgt}" width="36" height="{hgt}" rx="4" fill="{c}"/>'
                        for i, (hgt, c) in enumerate([(130, "#F47B20"), (110, "#252A31"), (140, "#737B86"), (120, "#D96113"), (100, "#6FA8DC")]))
        level = ('<rect x="440" y="510" width="230" height="50" rx="10" fill="#FFC24D" stroke="#252A31" stroke-width="6"/>'
                 '<rect x="520" y="520" width="70" height="30" rx="15" fill="#E8F7D8" stroke="#252A31" stroke-width="4"/>'
                 '<circle cx="555" cy="535" r="10" fill="#7E9C5A"/>')
        plant = '<rect x="210" y="490" width="70" height="70" rx="10" fill="#C8663C"/><ellipse cx="245" cy="465" rx="56" ry="46" fill="#5E8C3A"/>'
        ok = '<circle cx="740" cy="200" r="50" fill="#FFFFFF"/><path d="M718 200l15 15 28-30" stroke="#2E9E5B" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        return svg(wall + floor + sh + books + level + plant + ok)
    sh = ('<g transform="rotate(9 430 345)"><rect x="150" y="330" width="560" height="30" rx="5" fill="#A9825E"/></g>'
          '<path d="M210 372 v40 h40" stroke="#6E655A" stroke-width="10" fill="none"/>'
          '<g transform="rotate(-6 430 575)"><rect x="150" y="560" width="560" height="30" rx="5" fill="#A9825E"/></g>'
          '<circle cx="660" cy="380" r="7" fill="#6E655A"/><circle cx="700" cy="400" r="7" fill="#6E655A"/>')
    books = ('<g transform="rotate(9 430 345)">'
             + "".join(f'<rect x="{430 + i * 44}" y="{330 - hgt}" width="36" height="{hgt}" rx="4" fill="{c}" transform="rotate(14 {448 + i * 44} 330)"/>'
                       for i, (hgt, c) in enumerate([(130, "#B07A55"), (110, "#4A525C"), (140, "#8A9098")]))
             + '</g>')
    fallen = ('<rect x="560" y="680" width="130" height="36" rx="4" fill="#9A6B4E" transform="rotate(-8 620 700)"/>'
              '<rect x="300" y="690" width="110" height="30" rx="4" fill="#6E7680"/>')
    dark = '<rect width="860" height="860" fill="#1C2026" opacity=".25"/>'
    return svg(wall + floor + sh + books + fallen + dark)

EXTRA_CSS = """
.card{position:relative;width:%dpx;height:%dpx;border-radius:44px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.35);align-self:center;border:10px solid #fff}
.card .lay{position:absolute;inset:0}
.card .bef{filter:saturate(.45)}
.wipe{position:absolute;top:0;bottom:0;width:16px;background:#fff;box-shadow:0 0 40px 14px rgba(255,255,255,.85);opacity:0}
.tag{position:absolute;left:26px;top:26px;font-family:PJS;font-weight:800;font-size:38px;border-radius:999px;padding:12px 28px;letter-spacing:.04em}
.flash{position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none}
.top{position:absolute;inset:0;display:none;flex-direction:column;justify-content:center;padding:%dpx %dpx 380px %dpx}
""" % (CARD, CARD, PADT - 40, PADR - 60, PADL - 20)

EXTRA_JS = """
const _st=setTime; setTime=function(t){_st(t);
 document.querySelectorAll('.card').forEach(c=>{const a=+c.dataset.sw; let p=Math.max(0,Math.min(1,(t-a)/0.4)); p=p*p*(3-2*p);
  c.querySelector('.aft').style.clipPath=`inset(0 ${(1-p)*100}%% 0 0)`;
  const w=c.querySelector('.wipe'); w.style.left=(p*%d-8)+'px'; w.style.opacity=(p>0&&p<1)?1:0;
  const tb=c.querySelector('.tb'), ta=c.querySelector('.ta'); tb.style.opacity=p<.5?1:0; ta.style.opacity=p>=.5?1:0;
  const ch=c.parentElement.parentElement.querySelector('.chipd'); if(ch){let q=Math.max(0,Math.min(1,(t-a-0.35)/0.3)); q=1-Math.pow(1-q,3); ch.style.opacity=q; ch.style.transform=`translateY(${(1-q)*40}px)`;}
 });
 document.querySelectorAll('.flash').forEach(f=>{const a=+f.dataset.t; const k=t-a; f.style.opacity=(k>=0&&k<0.25)?(1-k/0.25)*0.3:0});
}
""" % CARD

def card(art, sw):
    b, a = art(False), art(True)
    return (f'<div class="card" data-sw="{sw}">'
            f'<div class="lay bef">{b}</div><div class="lay aft" style="clip-path:inset(0 100% 0 0)">{a}</div>'
            f'<div class="wipe"></div>'
            f'<div class="tag tb" style="background:rgba(37,42,49,.85);color:#fff">ANTES</div>'
            f'<div class="tag ta" style="background:{OR};color:#fff;opacity:0">DEPOIS ✓</div></div>')

def room(a, b, n, title, art, who, sw):
    return (f'<div class="top sc grain" data-in="{a}" data-out="{b}" style="background:{GR};color:#fff">'
            + el(f'<div style="display:flex;align-items:center;justify-content:space-between">'
                 f'<div class="h" style="font-size:76px">{title}</div>'
                 f'<div style="font-family:PJS;font-weight:800;font-size:40px;color:{OR}">{n}/4</div></div>', a, "fade", "margin-bottom:34px")
            + f'<div>{card(art, sw)}</div>'
            + f'<div class="chipd" style="opacity:0;align-self:center;margin-top:30px;display:inline-flex;align-items:center;gap:14px;background:#fff;color:{GR};'
              f'border-radius:999px;padding:16px 34px;font-family:PJS;font-weight:800;font-size:44px">{icon("check",46,OR,3)} {who}</div>'
            + f'<div class="flash" data-t="{sw}"></div>'
            + '</div>')

def step(n, t1, t2, t):
    return el(f'<div style="display:flex;align-items:center;gap:28px;background:#fff;border-radius:30px;padding:24px 30px;margin-top:20px;box-shadow:0 10px 30px rgba(37,42,49,.08)">'
              f'<span class="h" style="flex:none;width:88px;height:88px;border-radius:50%;background:{OR};color:#fff;display:flex;align-items:center;justify-content:center;font-size:50px">{n}</span>'
              f'<div><div class="h" style="font-size:48px">{t1}</div><div style="font-size:32px;color:{CI};font-weight:600;margin-top:6px">{t2}</div></div></div>', t, "left")

def build():
    # beat 100 bpm = 0.6s; trocas caem no beat
    hook = sc("dark", 0, 3.0,
              el(f'<div style="display:inline-flex;align-items:center;gap:14px;background:{OR};color:#fff;border-radius:999px;padding:16px 32px;'
                 f'font-family:PJS;font-weight:800;font-size:38px">{icon("star",42,"#fff",2.4)} GLOW UP DE FIM DE ANO</div>', -1, "fade",
                 "align-self:flex-start;margin-bottom:56px"),
              el(h(["Me", 'reconhece?'], 150, "#fff"), -1, "fade"),
              el(f'<div style="font-size:52px;color:#fff;font-weight:700;margin-top:44px;line-height:1.3">Assinado: <span class="o">a sua casa</span>,<br>depois de quem faz bem.</div>', 0.9, "up"),
              el(f'<div style="font-size:38px;color:{CI};font-weight:600;margin-top:40px">Mato Grosso · versão 2027</div>', 1.6, "up"))
    s = [
        hook,
        room(3.0, 7.0, 1, "A fachada", fachada, "Pedreiro + Pintor", 4.8),
        room(7.0, 11.0, 2, "A sala", sala, "Gesseiro + Eletricista", 8.4),
        room(11.0, 15.0, 3, "Embaixo da pia", cozinha, "Encanador", 12.6),
        room(15.0, 19.0, 4, "A prateleira", prateleira, "Carpinteiro", 16.8),
        sc("light", 19.0, 21.4,
           el(h(["Glow up de casa", 'não é <span class="o">filtro.</span>'], 92), 19.05, "up"),
           el(h(["É quem faz bem."], 72, CI, 14), 19.35, "up"),
           step(1, "Publica o pedido", "Serviço, cidade e bairro", 19.75),
           step(2, "Recebe propostas", "Mão de obra, materiais e prazo", 20.05),
           step(3, "Escolhe no chat", "E vê a nota de quem contratou", 20.35)),
        sc("orange", 21.4, D + 1,
           el(logo(64, mono="#fff"), 21.45, "pop", "margin-bottom:50px"),
           el(h(["Quem faz bem,", "aparece."], 118, "#fff"), 21.6),
           el(f'<div style="font-size:40px;color:#fff;margin-top:36px;font-weight:600">{icon("pin",40,"#fff",2.4)} 11 cidades de Mato Grosso</div>', 22.0),
           el(f'<div style="display:inline-block;margin-top:40px;background:{GR};color:#fff;border-radius:26px;padding:26px 38px;font-family:PJS;font-weight:800;font-size:52px">Grátis · link na bio</div>', 22.2, "up")),
    ]
    return "".join(s)

def main(name="glowup", bpm=100):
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
