"""Reel IG 08/12/2026 — trend "Give me a sign" (me dá um sinal): o profissional pede um sinal e as placas de obra respondem."""
from kit import *
import subprocess, shutil, sys

W, H, FPS, D = 1080, 1920, 30, 17.5

def diamond(ic, size=420):
    s = int(size / 1.4142)
    return (f'<div style="width:{size}px;height:{size}px;display:flex;align-items:center;justify-content:center">'
            f'<div style="width:{s}px;height:{s}px;transform:rotate(45deg);background:{OR};border-radius:34px;'
            f'box-shadow:0 30px 60px rgba(0,0,0,.45), inset 0 0 0 16px {OR}, inset 0 0 0 26px #252A31;'
            f'display:flex;align-items:center;justify-content:center">'
            f'<div style="transform:rotate(-45deg)">{icon(ic, int(size*.42), "#252A31", 2.2)}</div></div></div>')

def post_(h_):
    return h_

def sign_scene(n, a, b, ic, lines, stars=''):
    txt = "<br>".join(lines)
    return (f'<div class="sc" data-in="{a}" data-out="{b}" style="background:radial-gradient(circle at 50% 30%,#323945 0%,#252A31 60%,#1B1F25 100%)">'
            f'{stars}'
            f'<div class="sh" data-a="{a}" data-b="99" data-anim="pop" style="position:absolute;left:90px;top:300px">'
            f'<div style="display:inline-flex;align-items:center;gap:14px;background:rgba(255,255,255,.1);color:#fff;border-radius:999px;padding:14px 30px;font-family:PJS;font-weight:800;font-size:40px">'
            f'Sinal <span style="color:{OR}">{n}</span><span style="color:rgba(255,255,255,.45)">/3</span></div></div>'
            f'<div class="drop" data-a="{a+.05}" style="position:absolute;left:50%;top:430px;margin-left:-230px;transform-origin:50% 0">{diamond(ic, 460)}</div>'
            f'<div class="sh h" data-a="{a+.45}" data-b="99" style="position:absolute;left:90px;right:90px;top:980px;font-size:84px;color:#fff;line-height:1.08">{txt}</div>'
            f'</div>')

def build_html():
    stars = "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{s}px;height:{s}px;border-radius:50%;background:#fff;opacity:{o}"></div>'
                    for x, y, s, o in [(120,180,5,.5),(310,120,3,.4),(520,210,4,.35),(760,150,6,.5),(950,260,4,.4),(80,520,3,.3),
                                       (1000,600,5,.35),(200,1500,4,.3),(880,1450,3,.35),(640,1600,4,.3),(980,1100,3,.3),(60,1150,4,.3)])
    css = (".sc{position:absolute;inset:0;display:none;overflow:hidden}.sh{opacity:0}.drop{opacity:0}"
           f".stars{{position:absolute;inset:0}}")
    # scene 1 — hook (texto já visível no 1º frame)
    s1 = (f'<div class="sc" data-in="0" data-out="3.0" style="background:radial-gradient(circle at 50% 30%,#323945 0%,#252A31 60%,#1B1F25 100%)">'
          f'{stars}<div id="shoot" style="position:absolute;width:220px;height:5px;border-radius:5px;background:linear-gradient(90deg,transparent,#fff);transform:rotate(-24deg)"></div>'
          f'<div style="position:absolute;left:90px;top:300px">'
          f'<div style="display:inline-flex;align-items:center;gap:12px;background:{OR};color:#fff;border-radius:999px;padding:14px 30px;font-family:PJS;font-weight:800;font-size:38px">'
          f'{icon("house",44,"#fff",2.4)} Profissional de obra em MT</div></div>'
          f'<div class="h" style="position:absolute;left:90px;right:90px;top:500px;font-size:120px;color:#fff">Universo,<br>me dá um <span class="o">sinal</span></div>'
          f'<div class="h" style="position:absolute;left:90px;right:90px;top:820px;font-size:78px;color:rgba(255,255,255,.88);line-height:1.1">se é hora de parar<br>de depender só<br>de indicação.</div>'
          f'<div class="sh" data-a="1.3" data-b="99" data-anim="pop" style="position:absolute;left:90px;top:1180px;font-size:130px">🙏</div>'
          f'</div>')
    s2 = sign_scene(1, 3.0, 5.4, "phone", ["O celular só toca", 'quando alguém <span class="o">lembra</span>', '<span class="o">de você.</span>'], stars)
    s3 = sign_scene(2, 5.4, 7.8, "camera", ["Seu melhor serviço", "do ano? Quem viu", 'foi só o <span class="o">dono da casa.</span>'], stars)
    s4 = sign_scene(3, 7.8, 10.2, "chat", ["Pediram indicação", "de pedreiro no grupo", 'da cidade. E você <span class="o">nem tava lá.</span>'], stars)
    s5 = (f'<div class="sc" data-in="10.2" data-out="11.8" style="background:#F3F5F7">'
          f'<div class="sh h" data-a="10.2" data-b="99" data-anim="pop" style="position:absolute;left:90px;right:90px;top:560px;font-size:132px;color:{GR}">Ok, universo.</div>'
          f'<div class="sh h" data-a="10.6" data-b="99" style="position:absolute;left:90px;right:90px;top:760px;font-size:132px;color:{OR}">Entendi o<br>recado.</div>'
          f'</div>')

    def step(n, t1, t2, a):
        return (f'<div class="sh" data-a="{a}" data-b="99" data-anim="left" style="display:flex;align-items:center;gap:30px;background:#fff;border-radius:30px;padding:30px 34px;margin-top:26px">'
                f'<span class="h" style="flex:none;width:100px;height:100px;border-radius:50%;background:{OR};color:#fff;display:flex;align-items:center;justify-content:center;font-size:58px">{n}</span>'
                f'<div><div class="h" style="font-size:54px">{t1}</div><div style="font-size:32px;color:{CI};font-weight:600;margin-top:6px">{t2}</div></div></div>')
    s6 = (f'<div class="sc" data-in="11.8" data-out="14.6" style="background:#F3F5F7;display:flex;flex-direction:column;justify-content:center;padding:230px 90px 430px">'
          f'<div class="sh h" data-a="11.85" data-b="99" style="font-size:92px">No <span class="o">TRAMPIN</span>,<br>você aparece:</div>'
          + step(1, "Perfil grátis", "Especialidades, cidade e bio", 12.2)
          + step(2, "Fotos do capricho", "Seu portfólio no perfil", 12.6)
          + step(3, "Mande propostas", "Pros pedidos da sua especialidade", 13.0)
          + '</div>')
    s7 = (f'<div class="sc" data-in="14.6" data-out="99" style="background:{OR};color:#fff;display:flex;flex-direction:column;justify-content:center;padding:230px 90px 430px">'
          f'<div class="sh" data-a="14.65" data-b="99" data-anim="pop" style="margin-bottom:56px">{logo(64, mono="#fff")}</div>'
          f'<div class="sh h" data-a="14.8" data-b="99" style="font-size:120px">Quem faz bem,<br>aparece.</div>'
          f'<div class="sh" data-a="15.3" data-b="99" style="font-size:40px;margin-top:36px;font-weight:600;display:flex;align-items:center;gap:12px">{icon("pin",44,"#fff",2.4)} 11 cidades de Mato Grosso</div>'
          f'<div class="sh" data-a="15.6" data-b="99" style="margin-top:44px"><div style="display:inline-block;background:#252A31;border-radius:26px;padding:26px 38px;font-family:PJS;font-weight:800;font-size:52px">Grátis · trampin.com.br</div></div>'
          f'</div>')
    js = """
const ease=x=>1-Math.pow(1-x,3), cl=x=>Math.max(0,Math.min(1,x));
function bounce(p){const n1=7.5625,d1=2.75; if(p<1/d1)return n1*p*p; if(p<2/d1)return n1*(p-=1.5/d1)*p+.75; if(p<2.5/d1)return n1*(p-=2.25/d1)*p+.9375; return n1*(p-=2.625/d1)*p+.984375;}
function setTime(t){
 document.querySelectorAll('.sc').forEach(s=>{const a=+s.dataset.in,b=+s.dataset.out;s.style.display=(t>=a&&t<b)?(s.style.flexDirection?'flex':'block'):'none'});
 document.querySelectorAll('.sh').forEach(e=>{const a=+e.dataset.a,b=+e.dataset.b,an=e.dataset.anim||'up';
  if(t<a||t>=b){e.style.opacity=0;return}
  const p=ease(cl((t-a)/0.35)); e.style.opacity=p;
  e.style.transform= an=='pop'?`scale(${0.6+0.4*p+(p<1?Math.sin(p*Math.PI)*0.08:0)})`: an=='left'?`translateX(${(1-p)*-120}px)`:`translateY(${(1-p)*60}px)`;
 });
 document.querySelectorAll('.drop').forEach(e=>{const a=+e.dataset.a; if(t<a){e.style.opacity=0;return}
  const k=t-a, p=bounce(cl(k/0.7)); e.style.opacity=1;
  const sw=Math.exp(-k*2.2)*Math.sin(k*9)*7 + Math.sin(k*2)*1.2;
  e.style.transform=`translateY(${(1-p)*-700}px) rotate(${sw}deg)`;});
 const sh=document.getElementById('shoot'); if(sh){const q=cl((t-0.4)/1.1); sh.style.opacity=(q>0&&q<1)?1:0; sh.style.left=(1100-q*1300)+'px'; sh.style.top=(110+q*560)+'px';}
}
"""
    return page(s1 + s2 + s3 + s4 + s5 + s6 + s7, W, H, css).replace("</body>", f"<script>{js}setTime(0)</script></body>")

def render(name="sinal_ig"):
    from playwright.sync_api import sync_playwright
    html = build_html()
    fr = ROOT / "frames" / name
    shutil.rmtree(fr, ignore_errors=True); fr.mkdir(parents=True)
    (ROOT / "out").mkdir(exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": W, "height": H})
        pg.set_content(html, wait_until="load"); pg.wait_for_timeout(300)
        for i in range(int(D * FPS)):
            pg.evaluate(f"setTime({i / FPS})")
            pg.screenshot(path=str(fr / f"{i:04d}.jpg"), type="jpeg", quality=92)
        b.close()
    wav = ROOT / "out" / f"{name}.wav"
    subprocess.run([sys.executable, str(ROOT / "music.py"), str(D), str(wav), "96"], check=True)
    mp4 = ROOT / "out" / f"{name}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", str(fr / "%04d.jpg"), "-i", str(wav),
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-profile:v", "high",
                    "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-shortest", "-movflags", "+faststart", str(mp4)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(fr / f"{int(1.8*FPS):04d}.jpg"), "-q:v", "2", str(ROOT / "out" / f"{name}_capa.jpg")], check=True)
    print("ok", mp4)

if __name__ == "__main__":
    render()
