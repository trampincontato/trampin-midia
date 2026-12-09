"""Reel IG 10/12/2026 — "Meu amigo secreto é uma pessoa que…": as dicas do sorteio de fim de ano descrevem o profissional que faz bem."""
from kit import *
import subprocess, shutil, sys

W, H, FPS, D = 1080, 1920, 30, 19.5

BG = "background:#252A31;background-image:repeating-linear-gradient(45deg,rgba(244,123,32,.07) 0 34px,transparent 34px 68px)"

def ribbon():
    # fita de presente cruzando a tela (decoração de fundo)
    return (f'<div style="position:absolute;left:0;right:0;top:1560px;height:70px;background:{OR};opacity:.9"></div>'
            f'<div style="position:absolute;top:0;bottom:0;left:930px;width:70px;background:{OR};opacity:.9"></div>'
            f'<div style="position:absolute;left:965px;top:1595px;transform:translate(-50%,-50%)">{bow(230)}</div>')

def bow(s):
    return (f'<svg width="{s}" height="{s}" viewBox="0 0 100 100"><path d="M50 50C35 20 10 22 14 42c3 14 22 12 36 8z" fill="{OR2}" stroke="#fff" stroke-width="3"/>'
            f'<path d="M50 50C65 20 90 22 86 42c-3 14-22 12-36 8z" fill="{OR2}" stroke="#fff" stroke-width="3"/>'
            f'<circle cx="50" cy="50" r="10" fill="{OR}" stroke="#fff" stroke-width="3"/></svg>')

def head():
    return (f'<div style="position:absolute;left:90px;top:250px">'
            f'<div style="display:inline-flex;align-items:center;gap:14px;background:{OR};color:#fff;border-radius:999px;padding:14px 30px;font-family:PJS;font-weight:800;font-size:38px">'
            f'🎁 Amigo secreto da obra</div></div>')

def clue(n, a, b, ic, lines):
    txt = "<br>".join(lines)
    return (f'<div class="sc" data-in="{a}" data-out="{b}" style="{BG}">{ribbon()}{head()}'
            f'<div class="h" style="position:absolute;left:90px;right:180px;top:400px;font-size:62px;color:rgba(255,255,255,.75);line-height:1.1">Meu amigo secreto<br>é uma pessoa que…</div>'
            f'<div class="slip" data-a="{a}" style="position:absolute;left:80px;width:860px;top:640px">'
            f'<div style="background:#fff;border-radius:10px;padding:56px 60px 64px;box-shadow:0 34px 70px rgba(0,0,0,.45);'
            f'clip-path:polygon(0 0,100% 0,100% 94%,96% 100%,91% 95%,86% 100%,80% 95%,74% 100%,68% 95%,62% 100%,56% 95%,50% 100%,44% 95%,38% 100%,32% 95%,26% 100%,20% 95%,14% 100%,8% 95%,3% 100%,0 95%)">'
            f'<div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:34px">'
            f'<span style="font-family:PJS;font-weight:800;font-size:40px;color:{CI}">Dica <span style="color:{OR}">{n}</span>/4</span>'
            f'{icon(ic, 96, OR, 2.2)}</div>'
            f'<div class="h" style="font-size:86px;color:{GR};line-height:1.06">{txt}</div></div></div>'
            f'</div>')

def build_html():
    css = ".sc{position:absolute;inset:0;display:none;overflow:hidden}.sh{opacity:0}.slip{opacity:0}"
    s1 = (f'<div class="sc" data-in="0" data-out="3.2" style="{BG}">{ribbon()}{head()}'
          f'<div class="h" style="position:absolute;left:90px;right:160px;top:430px;font-size:126px;color:#fff">Meu amigo<br>secreto é<br>uma pessoa<br><span class="o">que…</span></div>'
          f'<div class="sh h" data-a="1.2" data-b="99" style="position:absolute;left:90px;right:160px;top:1080px;font-size:56px;color:rgba(255,255,255,.8);line-height:1.15">Duvido você não<br>adivinhar quem é. 👀</div>'
          f'</div>')
    s2 = clue(1, 3.2, 5.4, "clock", ["chega no horário", 'que <span class="o">combinou.</span>'])
    s3 = clue(2, 5.4, 7.6, "doc", ["manda proposta", "com mão de obra,", 'materiais e <span class="o">prazo.</span>'])
    s4 = clue(3, 7.6, 9.8, "house", ["protege seus móveis", 'e deixa tudo', '<span class="o">limpo</span> no fim.'])
    s5 = clue(4, 9.8, 12.0, "camera", ["tira foto do serviço", 'pronto, de tanto', '<span class="o">orgulho.</span>'])
    # revelação: caixa de presente abre e sobe o símbolo
    box = (f'<div style="position:absolute;left:50%;top:1000px;width:520px;margin-left:-260px">'
           f'<div id="sym" style="position:absolute;left:50%;top:40px;margin-left:-110px;width:220px;height:220px">{symbol(220, OR)}</div>'
           f'<div id="lid" style="position:absolute;left:-30px;top:0;width:580px;height:110px;background:{OR2};border-radius:18px;box-shadow:0 10px 24px rgba(0,0,0,.3);transform-origin:10% 100%">'
           f'<div style="position:absolute;left:50%;margin-left:-40px;top:0;bottom:0;width:80px;background:{GR}"></div>'
           f'<div style="position:absolute;left:50%;top:-110px;margin-left:-80px">{bow(160)}</div></div>'
           f'<div style="position:absolute;left:0;top:110px;width:520px;height:400px;background:{OR};border-radius:0 0 22px 22px;box-shadow:0 30px 60px rgba(0,0,0,.4)">'
           f'<div style="position:absolute;left:50%;margin-left:-40px;top:0;bottom:0;width:80px;background:{GR}"></div></div></div>')
    s6 = (f'<div class="sc" data-in="12.0" data-out="14.4" style="background:#F3F5F7">'
          f'<div class="sh h" data-a="12.0" data-b="99" style="position:absolute;left:90px;right:90px;top:300px;font-size:84px;color:{CI}">Já sabe quem é?</div>'
          f'<div class="sh h" data-a="12.9" data-b="99" data-anim="pop" style="position:absolute;left:90px;right:90px;top:430px;font-size:122px;color:{GR}">É quem<br><span class="o">faz bem.</span></div>'
          f'{box}</div>')

    def step(t0, t1, t2, a, ic):
        return (f'<div class="sh" data-a="{a}" data-b="99" data-anim="left" style="display:flex;align-items:center;gap:30px;background:#fff;border-radius:30px;padding:30px 34px;margin-top:26px">'
                f'<span style="flex:none;width:104px;height:104px;border-radius:50%;background:{OR};display:flex;align-items:center;justify-content:center">{icon(ic,58,"#fff",2.3)}</span>'
                f'<div><div style="font-size:30px;color:{OR};font-family:PJS;font-weight:800;text-transform:uppercase;letter-spacing:.04em">{t0}</div>'
                f'<div class="h" style="font-size:50px;margin-top:4px">{t1}</div><div style="font-size:31px;color:{CI};font-weight:600;margin-top:6px">{t2}</div></div></div>')
    s7 = (f'<div class="sc" data-in="14.4" data-out="17.0" style="background:#F3F5F7;display:flex;flex-direction:column;justify-content:center;padding:230px 90px 430px">'
          f'<div class="sh h" data-a="14.45" data-b="99" style="font-size:86px">No <span class="o">TRAMPIN</span>,<br>ele aparece:</div>'
          + step("Quem contrata", "Publica o pedido", "E recebe propostas da sua cidade", 14.8, "doc")
          + step("Quem faz", "Perfil com fotos", "O capricho vira portfólio", 15.2, "camera")
          + step("Os dois", "Chat e nota", "Combina direto e avalia no fim", 15.6, "chat")
          + '</div>')
    s8 = (f'<div class="sc" data-in="17.0" data-out="99" style="background:{OR};color:#fff;display:flex;flex-direction:column;justify-content:center;padding:230px 90px 430px">'
          f'<div class="sh" data-a="17.05" data-b="99" data-anim="pop" style="margin-bottom:56px">{logo(64, mono="#fff")}</div>'
          f'<div class="sh h" data-a="17.2" data-b="99" style="font-size:120px">Quem faz bem,<br>aparece.</div>'
          f'<div class="sh" data-a="17.6" data-b="99" style="font-size:40px;margin-top:36px;font-weight:600;display:flex;align-items:center;gap:12px">{icon("pin",44,"#fff",2.4)} 11 cidades de Mato Grosso</div>'
          f'<div class="sh" data-a="17.9" data-b="99" style="margin-top:44px"><div style="display:inline-block;background:#252A31;border-radius:26px;padding:26px 38px;font-family:PJS;font-weight:800;font-size:52px">Grátis · trampin.com.br</div></div>'
          f'</div>')
    js = """
const ease=x=>1-Math.pow(1-x,3), cl=x=>Math.max(0,Math.min(1,x));
function setTime(t){
 document.querySelectorAll('.sc').forEach(s=>{const a=+s.dataset.in,b=+s.dataset.out;s.style.display=(t>=a&&t<b)?(s.style.flexDirection?'flex':'block'):'none'});
 document.querySelectorAll('.sh').forEach(e=>{const a=+e.dataset.a,b=+e.dataset.b,an=e.dataset.anim||'up';
  if(t<a||t>=b){e.style.opacity=0;return}
  const p=ease(cl((t-a)/0.35)); e.style.opacity=p;
  e.style.transform= an=='pop'?`scale(${0.6+0.4*p+(p<1?Math.sin(p*Math.PI)*0.08:0)})`: an=='left'?`translateX(${(1-p)*-120}px)`:`translateY(${(1-p)*60}px)`;
 });
 document.querySelectorAll('.slip').forEach(e=>{const a=+e.dataset.a; const k=t-a; if(k<0){e.style.opacity=0;return}
  const p=ease(cl(k/0.45)); e.style.opacity=p;
  const rot=(1-p)*-14 + Math.sin(k*1.6)*0.8 - 1.5;
  e.style.transform=`translateY(${(1-p)*260}px) rotate(${rot}deg) scale(${0.85+0.15*p})`;});
 const lid=document.getElementById('lid'), sym=document.getElementById('sym');
 if(lid){const q=ease(cl((t-12.6)/0.5)); lid.style.transform=`translate(${q*-330}px,${q*160}px) rotate(${q*-70}deg)`;
  const r=ease(cl((t-12.8)/0.6)); sym.style.transform=`translateY(${r*-250}px) scale(${0.6+0.4*r})`; sym.style.opacity=r;}
}
"""
    return page(s1 + s2 + s3 + s4 + s5 + s6 + s7 + s8, W, H, css).replace("</body>", f"<script>{js}setTime(0)</script></body>")

def render(name="amigo_ig", only=None):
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
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(fr / f"{int(1.8*FPS):04d}.jpg"), "-q:v", "2", str(ROOT / "out" / f"{name}_capa.jpg")], check=True)
    print("ok", mp4)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        render(only=[int(float(x) * FPS) for x in sys.argv[1:]])
    else:
        render()
