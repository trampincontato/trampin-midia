"""TikTok 27/12/2026 — "Simpatias de Ano Novo pra casa: a versão que funciona".
Estrutura de "simpatia x realidade" (meme de fim de ano), puxada para os temporais e a casa em Mato Grosso,
lado do CLIENTE. Sem pessoa na câmera, ilustração 100% por código."""
from video import *
import subprocess, shutil, sys

D = 23.0

CARDS = [
    # (a, b, n, simpatia, realidade (html), chip, ícone)
    (3.0, 6.4, 1, "Pular 7 ondas<br>na virada.",
     'Mato Grosso não tem mar.<br>Tem <span class="o">calha entupida</span><br>no temporal.', "Encanador · Pedreiro", "drop"),
    (6.4, 9.8, 2, "Roupa branca<br>pra começar bem.",
     'Bonito mesmo é<br><span class="o">parede branca</span><br>sem mancha de umidade.', "Pintor · Pedreiro", "crack"),
    (9.8, 13.2, 3, "12 uvas<br>à meia-noite.",
     'Sorte mesmo é a<br><span class="o">tomada não esquentar</span><br>com a geladeira lotada.', "Eletricista", "plug"),
    (13.2, 16.6, 4, "Entrar no ano<br>com o pé direito.",
     'Direito mesmo é<br><span class="o">porta e janela</span><br>fechando sem tranco.', "Carpinteiro", "house"),
]

EXTRA_CSS = """
.fw{position:absolute;inset:0;pointer-events:none;overflow:hidden}
.dot{position:absolute;width:12px;height:12px;border-radius:50%;margin:-6px 0 0 -6px}
.cardx{background:#fff;color:#252A31;border-radius:44px;padding:46px 48px;box-shadow:0 30px 60px rgba(0,0,0,.35)}
.lb{font-family:PJS;font-weight:800;font-size:32px;letter-spacing:.08em}
.strike{position:absolute;left:-10px;right:-10px;top:52%;height:14px;border-radius:7px;background:#F47B20;transform-origin:left center;transform:scaleX(0)}
.cnt{display:inline-flex;align-items:center;gap:14px;background:#F47B20;color:#fff;border-radius:999px;padding:14px 30px;font-family:PJS;font-weight:800;font-size:36px}
.chipx{display:inline-flex;align-items:center;gap:14px;background:#252A31;color:#fff;border-radius:999px;padding:16px 30px;font-family:PJS;font-weight:800;font-size:36px;margin-top:30px}
"""

EXTRA_JS = """
const _st=setTime; setTime=function(t){_st(t);
 document.querySelectorAll('.strike').forEach(s=>{const a=+s.dataset.t; let p=Math.max(0,Math.min(1,(t-a)/0.35)); p=1-Math.pow(1-p,3); s.style.transform=`scaleX(${p})`;});
 document.querySelectorAll('.sim').forEach(s=>{const a=+s.dataset.t; const on=t>=a; s.style.color=on?'#9AA1AA':'#252A31';
   s.style.textDecoration=on?'line-through':'none'; s.style.textDecorationColor='#F47B20'; s.style.textDecorationThickness='12px';});
 document.querySelectorAll('.burst').forEach(bu=>{const t0=+bu.dataset.t0, per=+bu.dataset.per; let k=(t-t0)%per; if(t<t0) k=-1;
   bu.querySelectorAll('.dot').forEach((d,i)=>{ if(k<0||k>1.3){d.style.opacity=0;return;}
     const ang=i/14*Math.PI*2, r=170*(1-Math.pow(1-Math.min(1,k/0.9),3)); const fall=40*k*k;
     d.style.transform=`translate(${Math.cos(ang)*r}px,${Math.sin(ang)*r+fall}px)`; d.style.opacity=Math.max(0,1-k/1.3);});
 });
}
"""

def fireworks(bursts):
    out = '<div class="fw">'
    for (x, y, t0, per, col) in bursts:
        out += f'<div class="burst" data-t0="{t0}" data-per="{per}" style="position:absolute;left:{x}px;top:{y}px">'
        out += "".join(f'<div class="dot" style="background:{col};opacity:0"></div>' for _ in range(14))
        out += '</div>'
    return out + '</div>'

FW_HOOK = [(220, 360, 0.0, 2.2, "#F47B20"), (860, 300, 0.6, 2.4, "#FFD36B"), (600, 1500, 1.2, 2.3, "#F47B20")]
FW_CARD = [(180, 200, 0.3, 2.6, "#FFD36B"), (900, 1650, 1.4, 2.8, "#F47B20")]

def card_scene(a, b, n, sim, real, chip, ic):
    s = a + .05
    return sc("dark", a, b,
        fireworks([(x, y, t0 + a, per, c) for x, y, t0, per, c in FW_CARD]),
        el(f'<div class="cnt">{icon("star",38,"#fff",2.6)} SIMPATIA {n}/4</div>', s, "pop", "align-self:flex-start;margin-bottom:34px;position:relative"),
        el(f'<div class="cardx">'
           f'<div class="lb" style="color:{CI}">A SIMPATIA</div>'
           f'<div class="h sim" data-t="{a+.9}" style="font-size:80px;margin-top:14px">{sim}</div>'
           f'<div style="height:4px;background:#E3E7EB;border-radius:2px;margin:36px 0"></div>'
           f'<div class="el" data-in="{a+1.25}" data-anim="up" style="opacity:0">'
           f'<div class="lb" style="color:{OR}">A VERSÃO QUE FUNCIONA</div>'
           f'<div class="h" style="font-size:56px;margin-top:14px;line-height:1.1">{real}</div>'
           f'<div class="chipx">{icon(ic,40,"#F47B20",2.4)} {chip}</div></div>'
           f'</div>', s + .1, "up", "position:relative"))

def build():
    hook = sc("dark", 0, 3.0,
              fireworks(FW_HOOK),
              el(f'<div style="display:inline-flex;align-items:center;gap:14px;background:{OR};color:#fff;border-radius:999px;padding:16px 32px;'
                 f'font-family:PJS;font-weight:800;font-size:36px">{icon("star",40,"#fff",2.4)} VIRADA 2026 → 2027 · VERSÃO MT</div>', -1, "fade",
                 "align-self:flex-start;margin-bottom:56px;position:relative"),
              el(h(["Simpatia de", "Ano Novo não", '<span class="o">tira goteira.</span>'], 112, "#fff"), -1, "fade", "position:relative"),
              el(f'<div style="font-size:52px;color:#fff;font-weight:700;margin-top:48px;line-height:1.3">4 simpatias pra casa,<br>na versão que funciona. 👇</div>', 0.7, "up", "position:relative"))
    s = [hook] + [card_scene(*c) for c in CARDS] + [
        sc("light", 16.6, 19.8,
           el(h(["A melhor simpatia", "pra 2027:"], 96), 16.65, "up"),
           el(h(['fazer o <span class="o">pedido certo.</span>'], 96, None, 10), 17.1, "up"),
           el(f'<div style="background:#fff;border-radius:34px;padding:36px 40px;margin-top:56px;box-shadow:0 10px 30px rgba(37,42,49,.08);font-size:44px;font-weight:600;line-height:1.35">'
              f'Publica o pedido no TRAMPIN, recebe propostas com mão de obra, materiais e prazo, e escolhe pela <span class="o" style="font-weight:800">nota de quem já contratou.</span></div>', 17.7, "up")),
        sc("orange", 19.8, D + 1,
           el(logo(64, mono="#fff"), 19.85, "pop", "margin-bottom:50px"),
           el(h(["Quem faz bem,", "aparece."], 118, "#fff"), 20.0),
           el(f'<div style="font-size:40px;color:#fff;margin-top:36px;font-weight:600">{icon("pin",40,"#fff",2.4)} 11 cidades de Mato Grosso</div>', 20.3),
           el(f'<div style="display:inline-block;margin-top:40px;background:{GR};color:#fff;border-radius:26px;padding:26px 38px;font-family:PJS;font-weight:800;font-size:52px">Grátis · link na bio</div>', 20.5, "up")),
    ]
    return "".join(s)

def main(name="simpatia", bpm=112):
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
