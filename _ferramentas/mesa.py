"""Reel IG 12/12/2026 — véspera do Dia do Pedreiro (13/12) no formato da trend "What I bring to the table" (o que eu trago pra mesa):
as ferramentas que caem na mesa contam o que um pedreiro que faz bem entrega."""
from kit import *
import subprocess, shutil, sys

W, H, FPS, D = 1080, 1920, 30, 22.6
TOP = 1430  # altura do tampo da mesa

def trowel(s):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 200 200">'
            f'<path d="M14 150 L118 96 L176 150 Z" fill="#D5DAE1" stroke="{GR}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M30 146 L118 104" stroke="#fff" stroke-width="5" opacity=".7" stroke-linecap="round"/>'
            f'<path d="M118 96 L124 62 L146 52" stroke="#AEB5BF" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<rect x="140" y="30" width="54" height="30" rx="14" fill="{OR}" stroke="{GR}" stroke-width="7" transform="rotate(-24 167 45)"/></svg>')

def level(s):
    return (f'<svg width="{s}" height="{int(s*.32)}" viewBox="0 0 200 64">'
            f'<rect x="4" y="8" width="192" height="48" rx="8" fill="{OR}" stroke="{GR}" stroke-width="6"/>'
            f'<rect x="78" y="18" width="44" height="28" rx="13" fill="#E9F7D9" stroke="{GR}" stroke-width="5"/>'
            f'<circle cx="100" cy="32" r="7" fill="#fff" stroke="{GR}" stroke-width="3"/>'
            f'<path d="M92 20v24M108 20v24" stroke="{GR}" stroke-width="3"/>'
            f'<rect x="20" y="22" width="26" height="20" rx="8" fill="#E9F7D9" stroke="{GR}" stroke-width="4"/>'
            f'<rect x="154" y="22" width="26" height="20" rx="8" fill="#E9F7D9" stroke="{GR}" stroke-width="4"/></svg>')

def plumb(s):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 200 200">'
            f'<path d="M100 0 V58" stroke="#fff" stroke-width="4"/>'
            f'<rect x="84" y="56" width="32" height="20" rx="4" fill="{OR}" stroke="{GR}" stroke-width="6"/>'
            f'<path d="M70 76 H130 L100 192 Z" fill="#D5DAE1" stroke="{GR}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M84 86 L100 160" stroke="#fff" stroke-width="5" opacity=".7" stroke-linecap="round"/></svg>')

def tape(s):
    return (f'<svg width="{int(s*1.5)}" height="{s}" viewBox="0 0 300 200">'
            f'<path d="M150 150 H290 V174 H150 Z" fill="#FFE7B3" stroke="{GR}" stroke-width="6"/>'
            + "".join(f'<path d="M{x} 150 v{12 if i%2 else 18}" stroke="{GR}" stroke-width="4"/>' for i, x in enumerate(range(166, 290, 16)))
            + f'<rect x="10" y="30" width="160" height="150" rx="34" fill="{OR}" stroke="{GR}" stroke-width="7"/>'
            f'<circle cx="90" cy="104" r="42" fill="{OR2}" stroke="{GR}" stroke-width="6"/>'
            f'<circle cx="90" cy="104" r="12" fill="{GR}"/></svg>')

def helmet(s):
    return (f'<svg width="{s}" height="{int(s*.75)}" viewBox="0 0 200 150">'
            f'<path d="M30 118 C30 50 70 20 100 20 C130 20 170 50 170 118 Z" fill="{OR}" stroke="{GR}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M86 22 V70 M114 22 V70" stroke="{GR}" stroke-width="6"/>'
            f'<path d="M100 22 V118" stroke="{OR2}" stroke-width="14"/>'
            f'<rect x="8" y="112" width="184" height="24" rx="12" fill="{OR}" stroke="{GR}" stroke-width="7"/></svg>')

# (svg grande, svg pequeno na mesa, nome, frase, x na mesa)
ITEMS = [
    (trowel(380), trowel(170), "Colher de pedreiro", ["Reboco liso,", 'sem <span class="o">remendo.</span>'], 70),
    (level(520), level(230), "Nível", ["Piso sem", '<span class="o">barriga.</span>'], 250),
    (plumb(380), plumb(170), "Prumo", ["Parede reta", 'de <span class="o">verdade.</span>'], 480),
    (tape(300), tape(130), "Trena", ["Mede duas vezes,", 'corta <span class="o">uma.</span>'], 640),
    (helmet(380), helmet(190), "Capacete (EPI)", ["Trabalha seguro", 'e volta <span class="o">inteiro.</span>'], 840),
]
T0, STEP = 3.0, 1.9  # início dos itens e duração de cada um

def table():
    return (f'<div style="position:absolute;left:-40px;right:-40px;top:{TOP}px;height:60px;background:#C98A4B;border-radius:12px;'
            f'box-shadow:inset 0 -10px 0 #A86E36, 0 20px 40px rgba(0,0,0,.4)"></div>'
            f'<div style="position:absolute;left:-40px;right:-40px;top:{TOP+60}px;bottom:0;background:#8E5A2B;'
            f'background-image:repeating-linear-gradient(0deg,rgba(0,0,0,.08) 0 4px,transparent 4px 46px)"></div>')

def chip(txt):
    return (f'<div style="display:inline-flex;align-items:center;gap:14px;background:{OR};color:#fff;border-radius:999px;'
            f'padding:14px 30px;font-family:PJS;font-weight:800;font-size:38px">{txt}</div>')

def build_html():
    BG = "background:radial-gradient(circle at 50% 25%,#323945 0%,#252A31 60%,#1D2127 100%)"
    css = (".sc{position:absolute;inset:0;display:none;overflow:hidden}.sh{opacity:0}.big{opacity:0}.small{opacity:0}"
           ".cap{position:absolute;left:90px;right:90px}")
    # cena única da mesa (0 → fim dos itens): o gancho fica no topo e os itens caem
    tEnd = T0 + STEP * len(ITEMS) + 2.0
    s = (f'<div class="sc" data-in="0" data-out="{tEnd}" style="{BG}">{table()}'
         f'<div style="position:absolute;left:90px;top:250px">{chip("🧱 Amanhã, 13/12: Dia do Pedreiro")}</div>'
         f'<div class="hook h" style="position:absolute;left:90px;right:90px;top:360px;font-size:104px;color:#fff">O que um pedreiro<br>que faz bem<br><span class="o">traz pra mesa:</span></div>'
         f'<div class="mini h" style="position:absolute;left:90px;right:90px;top:360px;font-size:54px;color:rgba(255,255,255,.7);opacity:0">O que um pedreiro que faz bem<br>traz pra mesa:</div>')
    for i, (big, small, name, lines, x) in enumerate(ITEMS):
        a = T0 + i * STEP
        b = a + STEP
        s += (f'<div class="big" data-a="{a}" data-b="{b}" style="position:absolute;left:0;right:0;top:600px;text-align:center">'
              f'<div style="height:400px;display:flex;align-items:flex-end;justify-content:center">{big}</div>'
              f'<div style="margin-top:40px;font-family:PJS;font-weight:800;font-size:40px;color:{OR};text-transform:uppercase;letter-spacing:.05em">{i+1}. {name}</div>'
              f'<div class="h" style="font-size:88px;color:#fff;margin-top:14px;line-height:1.05">{"<br>".join(lines)}</div></div>'
              f'<div class="small" data-a="{b-0.25}" style="position:absolute;left:{x}px;bottom:{1920-TOP-6}px">{small}</div>')
    # 6º item: a palavra
    a6 = T0 + STEP * len(ITEMS)
    s += (f'<div class="big" data-a="{a6}" data-b="{tEnd}" style="position:absolute;left:0;right:0;top:620px;text-align:center">'
          f'<div style="font-family:PJS;font-weight:800;font-size:40px;color:{OR};text-transform:uppercase;letter-spacing:.05em">E o que não cabe na caixa:</div>'
          f'<div style="display:inline-block;margin-top:40px;background:#fff;border-radius:34px;padding:50px 60px;box-shadow:0 30px 60px rgba(0,0,0,.45);transform:rotate(-2deg)">'
          f'<div class="h" style="font-size:96px;color:{GR}">Combinou,<br><span class="o">tá combinado.</span></div></div></div>')
    s += '</div>'

    t1 = tEnd
    s2 = (f'<div class="sc" data-in="{t1}" data-out="{t1+2.8}" style="background:#F3F5F7;display:flex;flex-direction:column;justify-content:center;padding:230px 90px 430px">'
          f'<div class="sh" data-a="{t1}" data-b="99" data-anim="pop" style="margin-bottom:40px">{icon("star",130,OR,1.8)}</div>'
          f'<div class="sh h" data-a="{t1+.1}" data-b="99" style="font-size:104px">Isso tem nome:<br><span class="o">capricho.</span></div>'
          f'<div class="sh h" data-a="{t1+.9}" data-b="99" style="font-size:60px;margin-top:50px;color:{CI};line-height:1.15">Marca aqui o pedreiro<br>que traz tudo isso<br>pra mesa. 👇</div>'
          f'</div>')

    def step(t0, t1_, t2, a, ic):
        return (f'<div class="sh" data-a="{a}" data-b="99" data-anim="left" style="display:flex;align-items:center;gap:30px;background:#fff;border-radius:30px;padding:30px 34px;margin-top:26px">'
                f'<span style="flex:none;width:104px;height:104px;border-radius:50%;background:{OR};display:flex;align-items:center;justify-content:center">{icon(ic,58,"#fff",2.3)}</span>'
                f'<div><div style="font-size:30px;color:{OR};font-family:PJS;font-weight:800;text-transform:uppercase;letter-spacing:.04em">{t0}</div>'
                f'<div class="h" style="font-size:50px;margin-top:4px">{t1_}</div><div style="font-size:31px;color:{CI};font-weight:600;margin-top:6px">{t2}</div></div></div>')
    t2 = t1 + 2.8
    s3 = (f'<div class="sc" data-in="{t2}" data-out="{t2+2.8}" style="background:#F3F5F7;display:flex;flex-direction:column;justify-content:center;padding:230px 90px 430px">'
          f'<div class="sh h" data-a="{t2+.05}" data-b="99" style="font-size:84px">No <span class="o">TRAMPIN</span>,<br>o capricho aparece:</div>'
          + step("Pedreiro", "Perfil grátis", "Fotos do serviço viram portfólio", t2 + .4, "camera")
          + step("Quem contrata", "Publica o pedido", "E recebe propostas da sua cidade", t2 + .8, "doc")
          + step("No fim", "Avaliação real", "Só quem contratou dá a nota", t2 + 1.2, "star")
          + '</div>')
    t3 = t2 + 2.8
    s4 = (f'<div class="sc" data-in="{t3}" data-out="99" style="background:{OR};color:#fff;display:flex;flex-direction:column;justify-content:center;padding:230px 90px 430px">'
          f'<div class="sh" data-a="{t3+.05}" data-b="99" data-anim="pop" style="margin-bottom:56px">{logo(64, mono="#fff")}</div>'
          f'<div class="sh h" data-a="{t3+.2}" data-b="99" style="font-size:120px">Quem faz bem,<br>aparece.</div>'
          f'<div class="sh" data-a="{t3+.6}" data-b="99" style="font-size:40px;margin-top:36px;font-weight:600;display:flex;align-items:center;gap:12px">{icon("pin",44,"#fff",2.4)} 11 cidades de Mato Grosso</div>'
          f'<div class="sh" data-a="{t3+.9}" data-b="99" style="margin-top:44px"><div style="display:inline-block;background:#252A31;border-radius:26px;padding:26px 38px;font-family:PJS;font-weight:800;font-size:52px">Grátis · trampin.com.br</div></div>'
          f'</div>')
    js = """
const ease=x=>1-Math.pow(1-x,3), cl=x=>Math.max(0,Math.min(1,x));
const bounce=x=>{const n=7.5625,d=2.75; if(x<1/d)return n*x*x; if(x<2/d)return n*(x-=1.5/d)*x+.75; if(x<2.5/d)return n*(x-=2.25/d)*x+.9375; return n*(x-=2.625/d)*x+.984375;};
function setTime(t){
 document.querySelectorAll('.sc').forEach(s=>{const a=+s.dataset.in,b=+s.dataset.out;s.style.display=(t>=a&&t<b)?(s.style.flexDirection?'flex':'block'):'none'});
 document.querySelectorAll('.sh').forEach(e=>{const a=+e.dataset.a,b=+e.dataset.b,an=e.dataset.anim||'up';
  if(t<a||t>=b){e.style.opacity=0;return}
  const p=ease(cl((t-a)/0.35)); e.style.opacity=p;
  e.style.transform= an=='pop'?`scale(${0.6+0.4*p+(p<1?Math.sin(p*Math.PI)*0.08:0)})`: an=='left'?`translateX(${(1-p)*-120}px)`:`translateY(${(1-p)*60}px)`;});
 // gancho grande até T0, depois vira subtítulo pequeno
 const hook=document.querySelector('.hook'), mini=document.querySelector('.mini');
 if(hook){const q=cl((t-2.7)/0.3); hook.style.opacity=1-q; mini.style.opacity=q;}
 document.querySelectorAll('.big').forEach(e=>{const a=+e.dataset.a,b=+e.dataset.b;
  if(t<a||t>=b){e.style.opacity=0;return}
  const p=bounce(cl((t-a)/0.55)); const out=cl((t-(b-0.25))/0.25);
  e.style.opacity=cl((t-a)/0.12)*(1-out);
  e.style.transform=`translateY(${(1-p)*-520 + out*260}px) scale(${1-out*0.45})`;});
 document.querySelectorAll('.small').forEach(e=>{const a=+e.dataset.a;
  if(t<a){e.style.opacity=0;return}
  const p=bounce(cl((t-a)/0.4)); e.style.opacity=cl((t-a)/0.1);
  e.style.transform=`translateY(${(1-p)*-180}px)`;});
}
"""
    return page(s + s2 + s3 + s4, W, H, css).replace("</body>", f"<script>{js}setTime(0)</script></body>")

def render(name="mesa_ig", only=None):
    from playwright.sync_api import sync_playwright
    html = build_html()
    fr = ROOT / "frames" / name
    shutil.rmtree(fr, ignore_errors=True); fr.mkdir(parents=True)
    (ROOT / "out").mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
        pg.set_content(html, wait_until="load"); pg.wait_for_timeout(300)
        frames = only if only else range(int(D * FPS))
        for i in frames:
            pg.evaluate(f"setTime({i / FPS})")
            pg.screenshot(path=str(fr / f"{i:04d}.jpg"), type="jpeg", quality=92)
        b.close()
    if only:
        print("frames ok"); return
    wav = ROOT / "out" / f"{name}.wav"
    subprocess.run([sys.executable, str(ROOT / "music.py"), str(D), str(wav), "100"], check=True)
    mp4 = ROOT / "out" / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(fr / "%04d.jpg"), "-i", str(wav),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high",
                    "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-shortest", "-movflags", "+faststart", str(mp4)], check=True)
    # capa: gancho com a mesa (frame 1,5s)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(fr / f"{int(1.5*FPS):04d}.jpg"), "-q:v", "2", str(ROOT / "out" / f"{name}_capa.jpg")], check=True)
    print("ok", mp4)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        render(only=[int(float(x) * FPS) for x in sys.argv[1:]])
    else:
        render()
