"""TikTok 13/12/2026 — Dia do Pedreiro. Formato "POV + um dia na vida" (texto na tela, sem pessoa na câmera):
o dia de um pedreiro em Mato Grosso hora a hora (antes do sol, almoço na sombra, temporal de dezembro, fim de tarde),
com a parede subindo tijolo por tijolo ao longo do vídeo. Só a estrutura do formato; ilustração 100% por código."""
from video import *
import subprocess, shutil, sys

D = 24.5
SHADOW = "text-shadow:0 4px 28px rgba(0,0,0,.45)"

# --- parede ---
BW, BH, GAP = 124, 58, 8
WALL_W, ROWS = 792, 9
WALL_X = (W - WALL_W) // 2
GROUND_Y = 1590
ROW_TIMES = [(3.5, 4.6), (4.7, 5.8), (5.9, 7.0), (7.5, 8.5), (8.6, 9.6), (9.7, 10.7), (15.2, 16.0), (16.1, 16.9), (17.0, 17.8)]

def bricks():
    out = []
    for r in range(ROWS):
        y = GROUND_Y - (r + 1) * (BH + GAP)
        off = 0 if r % 2 == 0 else -(BW + GAP) // 2
        n = 7
        a, b = ROW_TIMES[r]
        for i in range(n):
            x = off + i * (BW + GAP)
            if x + BW <= 0 or x >= WALL_W:
                continue
            x0, w = max(0, x), min(WALL_W, x + BW) - max(0, x)
            t = a + (b - a) * i / (n - 1)
            shade = ["#C8663C", "#BF5D35", "#D06E42"][(r * 3 + i) % 3]
            out.append(f'<div class="bk" data-t="{t:.2f}" style="left:{x0}px;top:{y - (GROUND_Y - ROWS * (BH + GAP))}px;width:{w}px;height:{BH}px;background:{shade}"></div>')
    return "".join(out)

WALL_H = ROWS * (BH + GAP)
RAIN = "".join(f'<div class="rd" data-x="{(i * 137) % W}" data-s="{(i * 53) % 900}" style="left:{(i * 137) % W}px"></div>' for i in range(70))

BG = f"""
<div id="sky" style="position:absolute;inset:0"></div>
<div id="sun" style="position:absolute;width:200px;height:200px;border-radius:50%;background:radial-gradient(circle,#FFE29A 0%,#FFC24D 55%,rgba(255,194,77,0) 72%)"></div>
<div id="clouds" style="position:absolute;inset:0;opacity:0">
  <div style="position:absolute;left:-60px;top:120px;width:620px;height:220px;border-radius:120px;background:#5B636C"></div>
  <div style="position:absolute;left:380px;top:60px;width:760px;height:260px;border-radius:140px;background:#4C535B"></div>
  <div style="position:absolute;left:120px;top:250px;width:900px;height:200px;border-radius:120px;background:#636B74"></div>
</div>
<div id="rain" style="position:absolute;inset:0;opacity:0">{RAIN}</div>
<div style="position:absolute;left:0;right:0;top:{GROUND_Y}px;bottom:0;background:#6B4A33"></div>
<div style="position:absolute;left:0;right:0;top:{GROUND_Y}px;height:18px;background:#7E5A3E"></div>
<div style="position:absolute;left:{WALL_X - 30}px;top:{GROUND_Y - 6}px;width:{WALL_W + 60}px;height:30px;background:#8F959C;border-radius:4px"></div>
<div id="wall" style="position:absolute;left:{WALL_X}px;top:{GROUND_Y - WALL_H - 6}px;width:{WALL_W}px;height:{WALL_H}px">{bricks()}</div>
<div id="ok" style="position:absolute;left:{WALL_X + WALL_W - 70}px;top:{GROUND_Y - WALL_H - 70}px;width:150px;height:150px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 14px 40px rgba(0,0,0,.3);opacity:0">{symbol(96)}</div>
"""

EXTRA_CSS = """
.bk{position:absolute;border-radius:5px;box-shadow:inset 0 5px 0 rgba(255,255,255,.14),inset 0 -6px 0 rgba(0,0,0,.12);opacity:0}
.rd{position:absolute;top:0;width:4px;height:70px;border-radius:2px;background:rgba(210,225,240,.55);transform:rotate(12deg)}
.top{position:absolute;inset:0;display:none;flex-direction:column;justify-content:flex-start;padding:%dpx %dpx 0 %dpx}
""" % (PADT - 20, PADR - 40, PADL)

KEYS = [  # t, céu topo, céu base, sol x, sol y, nuvens, chuva
    (0.0, "#0E1628", "#2E3150", 860, 1560, 0, 0),
    (3.2, "#22365F", "#F2A65A", 820, 1250, 0, 0),
    (7.2, "#1F6FC0", "#8EC8EE", 700, 260, 0, 0),
    (11.0, "#39424C", "#6C7680", 700, 260, 1, 1),
    (15.0, "#3A2A4C", "#F47B20", 150, 820, 0, 0),
    (18.6, "#3A2A4C", "#F47B20", 150, 820, 0, 0),
]

EXTRA_JS = """
const KEYS=%s;
function hx(c){return [1,3,5].map(i=>parseInt(c.substr(i,2),16))}
function mix(a,b,p){const A=hx(a),B=hx(b);return 'rgb('+A.map((v,i)=>Math.round(v+(B[i]-v)*p)).join(',')+')'}
function bgAt(t){
 let i=0; while(i<KEYS.length-1 && t>=KEYS[i+1][0]) i++;
 const k=KEYS[i], n=KEYS[Math.min(i+1,KEYS.length-1)];
 let p=0; if(n!==k){const s=n[0]-0.9; p=Math.max(0,Math.min(1,(t-s)/0.9)); p=p*p*(3-2*p);}
 const L=(a,b)=>a+(b-a)*p;
 document.getElementById('sky').style.background=`linear-gradient(180deg,${mix(k[1],n[1],p)} 0%%,${mix(k[2],n[2],p)} 100%%)`;
 const s=document.getElementById('sun'); s.style.left=(L(k[3],n[3])-100)+'px'; s.style.top=(L(k[4],n[4])-100)+'px'; s.style.opacity=1-L(k[5],n[5]);
 document.getElementById('clouds').style.opacity=L(k[5],n[5]);
 document.getElementById('rain').style.opacity=L(k[6],n[6]);
 document.querySelectorAll('.rd').forEach(r=>{const y=((+r.dataset.s)+t*1800)%%1700-100; r.style.top=y+'px'});
 document.querySelectorAll('.bk').forEach(b=>{const a=+b.dataset.t; let q=Math.max(0,Math.min(1,(t-a)/0.22)); q=1-Math.pow(1-q,3);
   b.style.opacity=q; b.style.transform=`translateY(${(1-q)*-90}px)`});
 const ok=document.getElementById('ok'); let q=Math.max(0,Math.min(1,(t-18.0)/0.35)); q=1-Math.pow(1-q,3);
 ok.style.opacity=q; ok.style.transform=`scale(${0.5+0.5*q+(q<1?Math.sin(q*Math.PI)*0.15:0)})`;
}
const _st=setTime; setTime=function(t){bgAt(t); _st(t);}
""" % (str([list(k) for k in KEYS]).replace("'", '"'))

def clock(hhmm, t):
    return el(f'<div style="display:inline-flex;align-items:center;gap:16px;background:#fff;color:{GR};border-radius:999px;padding:14px 32px 14px 22px;'
              f'font-family:PJS;font-weight:800;font-size:52px;box-shadow:0 10px 30px rgba(0,0,0,.25)">{icon("clock",56,OR,2.4)}{hhmm}</div>',
              t, "pop", "align-self:flex-start;margin-bottom:40px")

def day(a, b, hhmm, lines, sub, size=88):
    return (f'<div class="top sc" data-in="{a}" data-out="{b}">'
            + clock(hhmm, a)
            + el(h(lines, size, "#fff"), a + .15, "up", SHADOW)
            + el(f'<div style="font-size:44px;line-height:1.3;color:#fff;font-weight:600;margin-top:28px;{SHADOW}">{sub}</div>', a + .7, "up")
            + '</div>')

def step(n, t1, t2, t):
    return el(f'<div style="display:flex;align-items:center;gap:28px;background:#fff;border-radius:30px;padding:26px 30px;margin-top:22px;box-shadow:0 10px 30px rgba(37,42,49,.08)">'
              f'<span class="h" style="flex:none;width:92px;height:92px;border-radius:50%;background:{OR};color:#fff;display:flex;align-items:center;justify-content:center;font-size:52px">{n}</span>'
              f'<div><div class="h" style="font-size:50px">{t1}</div><div style="font-size:32px;color:{CI};font-weight:600;margin-top:6px">{t2}</div></div></div>', t, "left")

def build():
    hook = (f'<div class="top sc" data-in="0" data-out="3.2">'
            + el(f'<div style="display:inline-flex;align-items:center;gap:14px;background:{OR};color:#fff;border-radius:999px;padding:16px 32px;'
                 f'font-family:PJS;font-weight:800;font-size:38px">{icon("tool",44,"#fff",2.4)} 13/12 · DIA DO PEDREIRO</div>', -1, "fade",
                 "align-self:flex-start;margin-bottom:56px")
            + el(h(["POV:", "você é pedreiro", 'em <span class="o">Mato Grosso.</span>'], 112, "#fff"), -1, "fade", SHADOW)
            + el(f'<div style="font-size:48px;color:#fff;font-weight:700;margin-top:40px;{SHADOW}">Um dia inteiro numa parede só.</div>', 1.1, "up")
            + '</div>')
    s = [
        hook,
        day(3.2, 7.2, "05:50", ["Chega antes", 'do <span class="o">sol.</span>'],
            "Capacete, água e protetor.<br>Às 11h, o calor de MT não perdoa."),
        day(7.2, 11.0, "11:30", ["Almoço na sombra", "da única árvore", 'do <span class="o">lote.</span>'],
            "E a parede já passou da metade."),
        day(11.0, 15.0, "15:00", ["Dezembro em MT:", 'o céu <span class="o">fecha.</span>'],
            "Cobre a massa, espera a chuva.<br>Capricho também é saber parar."),
        day(15.0, 18.6, "17:40", ["Parede no prumo.", 'Reboco <span class="o">liso.</span>'],
            "Quem passar na rua amanhã<br>nem vai saber quem fez."),
        sc("light", 18.6, 21.9,
           el(h(["Todo trabalho", "bem feito merece", 'ser <span class="o">visto.</span>'], 92), 18.65, "up"),
           step(1, "Perfil grátis", "Especialidade e cidade", 19.4),
           step(2, "Fotos do capricho", "Viram seu portfólio", 19.8),
           step(3, "Pedidos da sua cidade", "Você manda a proposta", 20.2)),
        sc("orange", 21.9, D + 1,
           el(logo(64, mono="#fff"), 21.95, "pop", "margin-bottom:50px"),
           el(h(["Feliz Dia", "do Pedreiro."], 120, "#fff"), 22.1),
           el(h(["Quem faz bem, aparece."], 64, GR, 26), 22.5),
           el(f'<div style="font-size:40px;color:#fff;margin-top:34px;font-weight:600">{icon("pin",40,"#fff",2.4)} 11 cidades de Mato Grosso</div>', 22.8),
           el(f'<div style="display:inline-block;margin-top:40px;background:{GR};color:#fff;border-radius:26px;padding:26px 38px;font-family:PJS;font-weight:800;font-size:52px">Grátis · link na bio</div>', 23.0, "up")),
    ]
    return BG + "".join(s)

def main(name="diapedreiro", bpm=100):
    from playwright.sync_api import sync_playwright
    out = ROOT / "out"; out.mkdir(exist_ok=True)
    html = page(build(), W, H, CSS + EXTRA_CSS).replace("</body>", f"<script>{JS}{EXTRA_JS}setTime(0)</script></body>")
    fr = ROOT / "frames" / name
    shutil.rmtree(fr, ignore_errors=True); fr.mkdir(parents=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
        pg.set_content(html, wait_until="load"); pg.wait_for_timeout(200)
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
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(fr / f"{int(2.6 * FPS):04d}.jpg"), str(out / f"{name}_capa.jpg")], check=True)
    print(name, "ok", D)

if __name__ == "__main__":
    main()
