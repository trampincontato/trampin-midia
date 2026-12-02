"""Reel IG 03/12/2026 — trend "espera, deixa eu limpar a lente": limpa a lente... e o problema era a parede."""
from kit import *
import subprocess, shutil, sys

W, H, FPS, D = 1080, 1920, 30, 17.0
VW, VH = 900, 820  # viewfinder

def room(bad=True):
    wall = "#E7D7BF" if bad else "#F7EFE3"
    s = [f'<svg width="{VW}" height="{VH}" viewBox="0 0 {VW} {VH}" xmlns="http://www.w3.org/2000/svg">',
         '<defs><radialGradient id="mf"><stop offset="0" stop-color="#4F5A3E" stop-opacity=".9"/><stop offset="1" stop-color="#5E6B4E" stop-opacity="0"/></radialGradient>'
         '<radialGradient id="mf2"><stop offset="0" stop-color="#7A6A4C" stop-opacity=".55"/><stop offset="1" stop-color="#7A6A4C" stop-opacity="0"/></radialGradient></defs>',
         f'<rect width="{VW}" height="{VH}" fill="{wall}"/>',
         # floor + baseboard
         f'<rect y="640" width="{VW}" height="180" fill="#B98A5E"/>',
         *[f'<line x1="{x}" y1="640" x2="{x-60}" y2="820" stroke="#A47548" stroke-width="4"/>' for x in range(80, VW + 80, 150)],
         f'<rect y="620" width="{VW}" height="26" fill="{"#D8C6AA" if bad else "#FFFFFF"}"/>',
         # window
         '<rect x="90" y="120" width="300" height="300" rx="10" fill="#9FD0EE" stroke="#FFFFFF" stroke-width="18"/>',
         '<line x1="240" y1="120" x2="240" y2="420" stroke="#FFFFFF" stroke-width="12"/>',
         '<line x1="90" y1="270" x2="390" y2="270" stroke="#FFFFFF" stroke-width="12"/>',
         '<rect x="72" y="420" width="336" height="22" rx="6" fill="#FFFFFF"/>']
    if bad:
        s += [
            # mold stain in upper right corner
            '<ellipse cx="800" cy="60" rx="220" ry="170" fill="url(#mf)"/>',
            '<ellipse cx="700" cy="20" rx="120" ry="80" fill="url(#mf2)"/>',
            '<ellipse cx="860" cy="160" rx="80" ry="110" fill="url(#mf2)"/>',
            # crack from window corner
            '<polyline points="390,120 430,95 455,110 490,70 520,82 560,40 585,52 610,0" fill="none" stroke="#5B4A38" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>',
            '<polyline points="490,70 505,40 498,18" fill="none" stroke="#5B4A38" stroke-width="4" stroke-linecap="round"/>',
            '<polyline points="408,442 440,470 430,500 465,530 455,560" fill="none" stroke="#5B4A38" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>',
            # peeling paint patches
            '<path d="M560 300 q40 -30 80 0 q30 20 10 50 q-40 30 -80 10 q-30 -30 -10 -60z" fill="#D6C2A2" stroke="#BFA57F" stroke-width="3"/>',
            '<path d="M140 520 q30 -20 60 5 q15 25 -15 40 q-35 10 -50 -15z" fill="#D6C2A2" stroke="#BFA57F" stroke-width="3"/>',
            # loose socket with wires
            '<g transform="translate(700 470) rotate(-14)"><rect x="-55" y="-75" width="110" height="150" rx="16" fill="#F2F2F2" stroke="#BDBDBD" stroke-width="4"/>'
            '<circle cx="-18" cy="-8" r="11" fill="#555"/><circle cx="18" cy="-8" r="11" fill="#555"/><circle cx="0" cy="30" r="9" fill="#555"/></g>',
            '<path d="M680 540 q-10 50 20 80 q20 20 5 40" fill="none" stroke="#C0392B" stroke-width="8" stroke-linecap="round"/>',
            '<path d="M715 545 q20 40 0 70 q-15 25 10 45" fill="none" stroke="#2C6FB7" stroke-width="8" stroke-linecap="round"/>',
            '<path d="M700 655 l-10 12 M725 660 l8 12" stroke="#B87333" stroke-width="5" stroke-linecap="round"/>',
        ]
    else:
        s += [
            # straight socket
            '<g transform="translate(700 470)"><rect x="-55" y="-75" width="110" height="150" rx="16" fill="#FFFFFF" stroke="#D5D5D5" stroke-width="4"/>'
            '<circle cx="-18" cy="-8" r="11" fill="#555"/><circle cx="18" cy="-8" r="11" fill="#555"/><circle cx="0" cy="30" r="9" fill="#555"/></g>',
            # frame with TRAMPIN check symbol
            '<rect x="560" y="120" width="220" height="170" rx="10" fill="#FFFFFF" stroke="#252A31" stroke-width="10"/>',
            '<g transform="translate(626 160) scale(1.4)"><path d="M9 13H51" stroke="#F47B20" stroke-width="11" stroke-linecap="round"/>'
            '<path d="M22 13V43L30 51L52 29" stroke="#F47B20" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" fill="none"/></g>',
            # plant
            '<path d="M150 640 l20 -110 h100 l20 110z" fill="#F47B20"/>',
            '<path d="M220 530 q-60 -60 -40 -150 q50 50 40 150z" fill="#4E8A4A"/>',
            '<path d="M220 530 q50 -70 30 -170 q-50 60 -30 170z" fill="#5FA35A"/>',
            '<path d="M220 530 q-90 -20 -120 -90 q80 0 120 90z" fill="#3F7A3C"/>',
            # sparkles
            *[f'<g transform="translate({x} {y})"><path d="M0 -22 L5 -5 L22 0 L5 5 L0 22 L-5 5 L-22 0 L-5 -5z" fill="#FFFFFF"/></g>' for x, y in [(470, 90), (840, 360), (420, 560)]],
        ]
    s.append('</svg>')
    return "".join(s)

def cloth(orange=False):
    if orange:
        inner = symbol(150, "#FFFFFF")
        bg, st = OR, OR2
    else:
        inner = ""
        bg, st = "#8FB7D9", "#6E99BF"
    return (f'<div style="width:330px;height:420px;border-radius:60px 80px 70px 90px;background:{bg};border:6px dashed {st};'
            f'box-shadow:0 30px 60px rgba(0,0,0,.35);display:flex;align-items:center;justify-content:center;'
            f'background-image:repeating-linear-gradient(45deg,rgba(255,255,255,.12) 0 6px,transparent 6px 14px)">{inner}</div>')

def chip(txt, bg=OR, col="#fff", fs=36, ic=None):
    i = icon(ic, fs + 6, col, 2.4) if ic else ""
    return (f'<div style="display:inline-flex;align-items:center;gap:12px;background:{bg};color:{col};border-radius:999px;'
            f'padding:14px 28px;font-family:PJS;font-weight:800;font-size:{fs}px;white-space:nowrap">{i}{txt}</div>')

def tag(txt, who, x, y, t):
    return (f'<div class="sh" data-a="{t}" data-b="9.25" data-anim="pop" style="position:absolute;left:{x}px;top:{y}px">'
            f'<div style="background:#252A31;color:#fff;border-radius:22px;padding:14px 22px;box-shadow:0 12px 30px rgba(0,0,0,.35)">'
            f'<div style="font-family:PJS;font-weight:800;font-size:34px">{txt}</div>'
            f'<div style="font-family:PJS;font-weight:700;font-size:28px;color:{OR};margin-top:2px">{who}</div></div></div>')

def head(lines, a, b, size=96, color=GR):
    txt = "<br>".join(lines)
    return f'<div class="sh h" data-a="{a}" data-b="{b}" style="position:absolute;left:90px;right:90px;top:230px;font-size:{size}px;color:{color}">{txt}</div>'

CORN = "".join(
    f'<div style="position:absolute;{v}:18px;{hz}:18px;width:70px;height:70px;border-{v}:8px solid #fff;border-{hz}:8px solid #fff;border-radius:{"14px 0 0 0" if (v,hz)==("top","left") else "0"}"></div>'
    for v in ("top", "bottom") for hz in ("left", "right"))

def build_html():
    vf_top = 520
    vf = (f'<div style="position:absolute;left:{(W-VW)//2}px;top:{vf_top}px;width:{VW}px;height:{VH}px;border-radius:36px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.25)">'
          f'<div id="bad" style="position:absolute;inset:-30px;padding:30px;filter:blur(26px)">{room(True)}</div>'
          f'<div id="sharp" style="position:absolute;inset:0;clip-path:inset(0 100% 0 0)">{room(True)}</div>'
          f'<div id="good" style="position:absolute;inset:0;clip-path:inset(0 100% 0 0)">{room(False)}</div>'
          f'{CORN}'
          f'<div style="position:absolute;top:30px;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:12px;background:rgba(0,0,0,.45);color:#fff;border-radius:999px;padding:8px 22px;font-family:PJS;font-weight:800;font-size:28px">'
          f'<span id="rec" style="width:18px;height:18px;border-radius:50%;background:#E53935"></span>REC</div>'
          f'<div id="focus" style="position:absolute;bottom:30px;left:50%;transform:translateX(-50%);background:rgba(0,0,0,.45);color:#fff;border-radius:999px;padding:8px 22px;font-family:PJS;font-weight:700;font-size:26px;white-space:nowrap">sem foco…</div>'
          f'</div>')
    tags = (tag("Rachadura", "Pedreiro", 430, vf_top + 140, 5.9)
            + tag("Mancha de umidade", "Pedreiro + Pintor", 640, vf_top + 230, 6.5)
            + tag("Tomada solta", "Eletricista", 560, vf_top + 600, 7.1))
    heads = (head(["Espera, deixa eu", '<span class="o">limpar a lente…</span>'], 0, 3.35, 100)
             + head(["…não era a lente.", 'Era a <span class="o">parede.</span>'], 3.45, 5.7, 100)
             + head(["Isso pano", '<span class="o">nenhum resolve.</span>'], 5.75, 8.7, 100)
             + head(["Isso aqui resolve", 'quem <span class="o">faz bem.</span>'], 8.75, 11.4, 96))
    agora = f'<div class="sh" data-a="10.6" data-b="11.4" data-anim="pop" style="position:absolute;left:0;right:0;top:{vf_top+VH+34}px;display:flex;justify-content:center">{chip("Agora sim.", ic="check", fs=44)}</div>'
    c1 = f'<div id="c1" style="position:absolute;left:0;top:{vf_top+200}px;opacity:0">{cloth(False)}</div>'
    c2 = f'<div id="c2" style="position:absolute;left:0;top:{vf_top+200}px;opacity:0">{cloth(True)}</div>'
    scene1 = f'<div class="sc grain" data-in="0" data-out="11.4" style="background:#F3F5F7">{vf}{tags}{heads}{agora}{c1}{c2}</div>'

    def step(n, t1, t2, a):
        return (f'<div class="sh" data-a="{a}" data-b="99" data-anim="left" style="display:flex;align-items:center;gap:30px;background:#fff;border-radius:30px;padding:30px 34px;margin-top:26px">'
                f'<span class="h" style="flex:none;width:100px;height:100px;border-radius:50%;background:{OR};color:#fff;display:flex;align-items:center;justify-content:center;font-size:58px">{n}</span>'
                f'<div><div class="h" style="font-size:54px">{t1}</div><div style="font-size:32px;color:{CI};font-weight:600;margin-top:6px">{t2}</div></div></div>')
    scene2 = (f'<div class="sc grain" data-in="11.4" data-out="14.2" style="background:#F3F5F7;display:flex;flex-direction:column;justify-content:center;padding:230px 90px 430px">'
              f'<div class="sh h" data-a="11.45" data-b="99" style="font-size:96px">No <span class="o">TRAMPIN</span><br>é assim:</div>'
              + step(1, "Publique o pedido", "Conte o que precisa e onde", 11.8)
              + step(2, "Receba propostas", "Mão de obra, materiais e prazo", 12.2)
              + step(3, "Converse e escolha", "Pelo chat do pedido", 12.6)
              + '</div>')
    scene3 = (f'<div class="sc grain" data-in="14.2" data-out="99" style="background:{OR};color:#fff;display:flex;flex-direction:column;justify-content:center;padding:230px 90px 430px">'
              f'<div class="sh" data-a="14.25" data-b="99" data-anim="pop" style="margin-bottom:56px">{logo(64, mono="#fff")}</div>'
              f'<div class="sh h" data-a="14.4" data-b="99" style="font-size:120px">Quem faz bem,<br>aparece.</div>'
              f'<div class="sh" data-a="14.9" data-b="99" style="font-size:40px;margin-top:36px;font-weight:600;display:flex;align-items:center;gap:12px">{icon("pin",44,"#fff",2.4)} 11 cidades de Mato Grosso</div>'
              f'<div class="sh" data-a="15.2" data-b="99" style="margin-top:44px"><div style="display:inline-block;background:#252A31;border-radius:26px;padding:26px 38px;font-family:PJS;font-weight:800;font-size:52px">Grátis · trampin.com.br</div></div>'
              f'</div>')
    css = ".sc{position:absolute;inset:0;display:none}.sh{opacity:0}"
    js = """
const ease=x=>1-Math.pow(1-x,3), cl=x=>Math.max(0,Math.min(1,x));
function wipe(t,a,dur){return cl((t-a)/dur)}
function setTime(t){
 document.querySelectorAll('.sc').forEach(s=>{const a=+s.dataset.in,b=+s.dataset.out;s.style.display=(t>=a&&t<b)?(s.style.flexDirection?'flex':'block'):'none'});
 document.querySelectorAll('.sh').forEach(e=>{const a=+e.dataset.a,b=+e.dataset.b,an=e.dataset.anim||'up';
  if(t<a||t>=b){e.style.opacity=0;return}
  const p=ease(cl((t-a)/0.35)); e.style.opacity=p;
  e.style.transform= an=='pop'?`scale(${0.6+0.4*p+(p<1?Math.sin(p*Math.PI)*0.08:0)})`: an=='left'?`translateX(${(1-p)*-120}px)`:`translateY(${(1-p)*60}px)`;
 });
 // camera wobble + focus label while blurred
 const bad=document.getElementById('bad'); bad.style.transform=`translate(${Math.sin(t*3)*6}px,${Math.cos(t*2.3)*5}px)`;
 document.getElementById('rec').style.opacity=(Math.floor(t*2)%2)?0.25:1;
 // wipe 1: 1.9 -> 3.3
 const p1=wipe(t,1.9,1.4); const VW=900, L=90;
 document.getElementById('sharp').style.clipPath=`inset(0 ${100-p1*100}% 0 0)`;
 const c1=document.getElementById('c1');
 c1.style.opacity=(t>1.7&&t<3.6)?1:0;
 const x1=-260+p1*(VW+120); c1.style.transform=`translate(${L+x1}px,${Math.sin(p1*Math.PI*4)*60}px) rotate(${-12+Math.sin(p1*Math.PI*4)*10}deg)`;
 document.getElementById('focus').textContent= t<3.3?'sem foco…':(t<9.4?'foco: ok':'foco: ok');
 // wipe 2: 9.2 -> 10.5 reveals fixed room
 const p2=wipe(t,9.2,1.3);
 document.getElementById('good').style.clipPath=`inset(0 ${100-p2*100}% 0 0)`;
 const c2=document.getElementById('c2');
 c2.style.opacity=(t>9.0&&t<10.8)?1:0;
 const x2=-260+p2*(VW+120); c2.style.transform=`translate(${L+x2}px,${Math.sin(p2*Math.PI*4)*60}px) rotate(${-12+Math.sin(p2*Math.PI*4)*10}deg)`;
}
"""
    return page(scene1 + scene2 + scene3, W, H, css).replace("</body>", f"<script>{js}setTime(0)</script></body>")

def render(name="lente"):
    from playwright.sync_api import sync_playwright
    html = build_html()
    fr = ROOT / "frames" / name
    shutil.rmtree(fr, ignore_errors=True); fr.mkdir(parents=True)
    (ROOT / "out").mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
        pg.set_content(html, wait_until="load"); pg.wait_for_timeout(200)
        for i in range(int(D * FPS)):
            pg.evaluate(f"setTime({i / FPS})")
            pg.screenshot(path=str(fr / f"{i:04d}.jpg"), type="jpeg", quality=92)
        b.close()
    wav = ROOT / "out" / f"{name}.wav"
    subprocess.run([sys.executable, str(ROOT / "music.py"), str(D), str(wav), "102"], check=True)
    mp4 = ROOT / "out" / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(fr / "%04d.jpg"), "-i", str(wav),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high",
                    "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-shortest", "-movflags", "+faststart", str(mp4)], check=True)
    print("ok", mp4)

if __name__ == "__main__":
    render()
