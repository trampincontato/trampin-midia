"""Carrossel IG 15/12/2026 — "Faça × Não faça": 5 ajustes de celular pra foto do serviço pronto (portfólio do profissional)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import page, render_pngs, logo, icon, symbol, OR, OR2, GR, CI, GE, BR

W, H = 1080, 1350
OUT = sys.argv[1] if len(sys.argv) > 1 else "out_foto"
TOT = 7
RED = "#C8412B"
GRN = "#1F8A5B"

CSS = """
.foot{position:absolute;left:80px;right:80px;bottom:60px;display:flex;justify-content:space-between;align-items:center}
.pg{font-family:'PJS';font-weight:700;font-size:28px}
.label{font-family:'PJS';font-weight:800;font-size:30px;letter-spacing:.08em;text-transform:uppercase;color:#F47B20}
.sub{font-size:38px;line-height:1.36;font-weight:500;color:#3a414b}
.pair{display:flex;gap:56px;justify-content:center;align-items:center!important}
.col{display:flex;flex-direction:column;align-items:center;width:420px}
.ph{position:relative;width:420px;height:530px;border-radius:30px;overflow:hidden;background:#000;
 box-shadow:0 18px 44px rgba(37,42,49,.22);border:10px solid #fff}
.ph svg{display:block;width:100%;height:100%}
.badge{position:absolute;top:-30px;left:50%;transform:translateX(-50%);width:76px;height:76px;border-radius:50%;
 display:flex;align-items:center;justify-content:center;font-family:'PJS';font-weight:800;font-size:46px;color:#fff;z-index:3;
 box-shadow:0 8px 20px rgba(0,0,0,.2)}
.cap{margin-top:28px;text-align:center;font-family:'PJS';font-weight:700;font-size:32px;line-height:1.2;letter-spacing:-.01em}
.wrap{position:relative;padding-top:30px}
.mini{display:flex;gap:16px}
.mini .ph{width:202px}
.mini .ph{width:202px;height:270px;border-width:7px;border-radius:22px}
.mt{font-family:'PJS';font-weight:800;font-size:22px;letter-spacing:.06em;text-transform:uppercase;color:#737B86;text-align:center;margin-top:10px}
.step{display:flex;align-items:center;gap:28px;margin:20px 0}
.num{flex:none;width:72px;height:72px;border-radius:20px;background:#F47B20;color:#fff;display:flex;align-items:center;justify-content:center;font-family:'PJS';font-weight:800;font-size:40px}
.step .t{font-family:'PJS';font-weight:800;font-size:42px;letter-spacing:-.02em;line-height:1.12;color:#fff}
.step .s{font-size:30px;color:rgba(255,255,255,.72);margin-top:6px;line-height:1.3}
.cov .cap{filter:brightness(1.6)}
.chip{display:inline-flex;font-family:'PJS';font-weight:700;border-radius:999px;padding:.4em .9em;font-size:26px}
"""

# ---------- cena ilustrada (parede pintada, janela, tomada, piso) ----------
def scene(state="after", vb="0 0 300 400", mess=False, rot=0, dark=False, uid="a"):
    wall = "#EFE5D6" if state == "after" else "#D6CBB8"
    g = []
    g.append(f'<defs><linearGradient id="sky{uid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9FD0EE"/><stop offset="1" stop-color="#E3F2FA"/></linearGradient>'
             f'<radialGradient id="stain{uid}" cx=".5" cy=".6" r=".5"><stop offset="0" stop-color="#8C7457" stop-opacity=".75"/><stop offset="1" stop-color="#8C7457" stop-opacity="0"/></radialGradient>'
             f'<radialGradient id="flash{uid}" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".35" stop-color="#fff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>')
    g.append(f'<rect x="-400" y="-400" width="1100" height="690" fill="{wall}"/>')
    # teto/linha
    g.append('<rect x="-400" y="-400" width="1100" height="402" fill="#F7F2EA"/>' if state == "after" else '<rect x="-400" y="-400" width="1100" height="402" fill="#E2D9CA"/>')
    # janela
    g.append(f'<rect x="168" y="58" width="104" height="124" rx="4" fill="#fff" stroke="#B7AB9A" stroke-width="3"/>'
             f'<rect x="177" y="67" width="86" height="106" fill="url(#sky{uid})"/>'
             '<path d="M220 67V173M177 120H263" stroke="#fff" stroke-width="6"/>'
             '<path d="M188 160 Q200 150 212 160" stroke="#7FB36A" stroke-width="6" fill="none"/>'
             '<rect x="160" y="180" width="120" height="8" rx="2" fill="#fff" stroke="#B7AB9A" stroke-width="2"/>')
    # rodapé + piso
    g.append('<rect x="-400" y="288" width="1100" height="12" fill="#CDBFA9"/>')
    floor = "#CFC6B9" if state == "after" else "#B9AE9F"
    g.append(f'<rect x="-400" y="300" width="1100" height="500" fill="{floor}"/>')
    lines = "".join(f'<path d="M{150+(x-150)*0.55} 300 L{x} 400" stroke="#ffffff" stroke-opacity=".7" stroke-width="2"/>' for x in range(-150, 460, 75))
    g.append(lines + '<path d="M-400 328H700M-400 362H700" stroke="#fff" stroke-opacity=".7" stroke-width="2"/>')
    if state == "after":
        # tomada com espelho
        g.append('<rect x="58" y="214" width="32" height="44" rx="5" fill="#fff" stroke="#BDB3A4" stroke-width="2"/>'
                 '<rect x="64" y="221" width="20" height="30" rx="4" fill="none" stroke="#D9D2C6" stroke-width="1.5"/>'
                 '<circle cx="74" cy="231" r="2.4" fill="#5d5d5d"/><circle cx="74" cy="241" r="2.4" fill="#5d5d5d"/>')
        # quadro na parede (toque de capricho)
        g.append(f'<rect x="40" y="88" width="78" height="58" rx="3" fill="#fff" stroke="#B7AB9A" stroke-width="3"/>'
                 f'<path d="M50 136 L70 112 L84 126 L94 116 L108 136Z" fill="{OR}" opacity=".85"/><circle cx="96" cy="102" r="6" fill="#F6C28F"/>')
    else:
        # mancha, rachadura, buraco de tomada com fio
        g.append(f'<ellipse cx="60" cy="250" rx="80" ry="70" fill="url(#stain{uid})"/>')
        g.append('<path d="M128 30 L120 60 L132 82 L118 110 L126 140 L114 170" stroke="#6E5E4A" stroke-width="2.5" fill="none"/>')
        g.append('<rect x="62" y="220" width="24" height="34" rx="2" fill="#3A332B"/>'
                 '<path d="M70 236 q-8 14 2 22 M78 236 q10 12 -2 24" stroke="#C8412B" stroke-width="3" fill="none"/>')
        g.append('<path d="M170 196 L270 196" stroke="#A89A86" stroke-width="2" stroke-dasharray="4 5"/>')
    if mess:
        g.append('<g>'
                 # balde
                 '<path d="M30 306 L84 306 L78 372 L36 372Z" fill="#8E9399"/><path d="M28 306 H86" stroke="#6E747A" stroke-width="6"/>'
                 '<path d="M34 306 Q57 270 80 306" stroke="#6E747A" stroke-width="3" fill="none"/>'
                 # saco
                 '<path d="M180 318 L262 312 L270 384 L176 390Z" fill="#D8C9A6"/><path d="M190 338 H252" stroke="#B9A57E" stroke-width="5"/>'
                 # bandeja de rolo + rolo
                 '<path d="M100 372 L160 368 L170 392 L96 396Z" fill="#5f6670"/>'
                 '<rect x="112" y="350" width="46" height="16" rx="8" fill="#E8DCC6"/><path d="M135 358 L150 330" stroke="#444" stroke-width="4"/>'
                 # fita e fios
                 '<path d="M-10 286 Q60 300 120 286 T240 296" stroke="#3a3a3a" stroke-width="3" fill="none"/>'
                 '<circle cx="250" cy="300" r="13" fill="none" stroke="#E5C44A" stroke-width="7"/>'
                 '</g>')
    inner = "".join(g)
    if rot:
        inner = f'<g transform="rotate({rot} 150 200) translate(-12 10)">{inner}</g>'
    post = ""
    if dark:
        post = (f'<rect x="-400" y="-400" width="1100" height="1200" fill="#0b0d1a" opacity=".55"/>'
                f'<rect x="-400" y="-400" width="1100" height="1200" fill="#d79b2a" opacity=".12"/>'
                f'<ellipse cx="220" cy="120" rx="70" ry="70" fill="url(#flash{uid})"/>')
    return (f'<svg viewBox="{vb}" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg">'
            f'{inner}{post}</svg>')

def phone(svg, ok, cap=None, cls=""):
    b = (f'<div class="badge" style="background:{GRN}">✓</div>' if ok else f'<div class="badge" style="background:{RED}">✕</div>')
    c = f'<div class="cap" style="color:{GRN if ok else RED}">{cap}</div>' if cap else ""
    return f'<div class="col"><div class="wrap">{b}<div class="ph {cls}">{svg}</div></div>{c}</div>'

def foot(n, dark=False):
    c = "rgba(255,255,255,.6)" if dark else CI
    arrow = " →" if n < TOT else ""
    return f'<div class="foot">{logo(34, dark=dark)}<span class="pg" style="color:{c}">{n}/{TOT}{arrow}</span></div>'

# ---------- lâminas ----------
def s1():
    a = phone(scene("after", mess=True, rot=8, dark=True, uid="c1"), False, "A foto que espanta")
    b = phone(scene("after", uid="c2"), True, "A foto que chama")
    return f"""<div class="c dark grain cov" style="padding:84px 80px 160px">
  <div class="label">Pra quem é profissional de obra</div>
  <div class="h" style="font-size:94px;margin-top:22px;color:#fff">O serviço ficou lindo.<br>A foto, <span class="o">nem tanto.</span></div>
  <div class="sub" style="color:rgba(255,255,255,.78);margin-top:26px">5 ajustes de celular pra foto do seu trabalho fazer o próximo cliente te chamar.</div>
  <div style="flex:1;display:flex;align-items:center;justify-content:center" class="pair">{a}{b}</div>
  {foot(1, True)}
</div>"""

def tip(n, title, sub, left, right):
    return f"""<div class="c light" style="padding:84px 80px 160px">
  <div class="label">Ajuste {n} de 5</div>
  <div class="h" style="font-size:84px;margin-top:20px">{title}</div>
  <div class="sub" style="margin-top:22px">{sub}</div>
  <div style="flex:1;display:flex;align-items:center;justify-content:center" class="pair">{left}{right}</div>
  {foot(n+1)}
</div>"""

def s2():
    return tip(1, 'Luz do dia,<br>sem <span class="o">flash.</span>',
               "Flash estoura a parede e esconde o acabamento. Em MT, foge do sol do meio-dia batendo direto: antes das 10h ou depois das 16h a luz fica macia.",
               phone(scene("after", dark=True, uid="d1"), False, "À noite, no flash"),
               phone(scene("after", uid="d2"), True, "Luz da janela"))

def s3():
    return tip(2, 'Celular reto,<br>serviço <span class="o">reto.</span>',
               "Foto torta faz parede no prumo parecer torta. Liga a grade da câmera e alinha com a linha do piso ou do teto.",
               phone(scene("after", rot=9, uid="e1"), False, "Torta"),
               phone(scene("after", uid="e2"), True, "Alinhada na grade"))

def s4():
    return tip(3, 'Limpa antes<br>do <span class="o">clique.</span>',
               "Balde, saco, fio e ferramenta no chão viram dúvida na cabeça de quem vê. Dois minutos de arrumação valem mais que qualquer filtro.",
               phone(scene("after", mess=True, uid="f1"), False, "Com a bagunça"),
               phone(scene("after", uid="f2"), True, "Ambiente limpo"))

def s5():
    nao = (f'<div class="col"><div class="wrap"><div class="badge" style="background:{RED}">✕</div><div class="mini">'
           f'<div><div class="ph">{scene("before", vb="-60 -40 300 400", rot=-6, uid="g1")}</div><div class="mt">Antes</div></div>'
           f'<div><div class="ph">{scene("after", uid="g2")}</div><div class="mt">Depois</div></div>'
           f'</div></div><div class="cap" style="color:{RED}">Cada uma de um jeito</div></div>')
    sim = (f'<div class="col"><div class="wrap"><div class="badge" style="background:{GRN}">✓</div><div class="mini">'
           f'<div><div class="ph">{scene("before", uid="g3")}</div><div class="mt">Antes</div></div>'
           f'<div><div class="ph">{scene("after", uid="g4")}</div><div class="mt">Depois</div></div>'
           f'</div></div><div class="cap" style="color:{GRN}">Mesmo ponto</div></div>')
    return tip(4, 'Antes e depois<br>do <span class="o">mesmo ponto.</span>',
               "Fotografa o antes já pensando no depois: marca onde você ficou em pé e repete o ângulo no fim do serviço.",
               nao, sim)

def s6():
    return tip(5, 'Uma de longe,<br>uma de <span class="o">perto.</span>',
               "Só a foto geral esconde o capricho. Chega perto do que mostra o seu nível: o rodapé, a tomada no esquadro, o rejunte, o canto do gesso.",
               phone(scene("after", vb="-260 -300 820 1093", uid="h1"), False, "Só de longe"),
               phone(scene("after", vb="38 196 96 128", uid="h2"), True, "O detalhe de perto"))

def s7():
    steps = [("Monta o perfil grátis", "Especialidades, cidade e uma bio que diz o que você resolve."),
             ("Sobe as fotos no portfólio", "Quem procura profissional na sua cidade vê o seu capricho."),
             ("Manda proposta pros pedidos", "Mão de obra, materiais e prazo. Sem taxa, sem mensalidade.")]
    rows = "".join(f'<div class="step"><div class="num">{i+1}</div><div><div class="t">{t}</div><div class="s">{s}</div></div></div>' for i, (t, s) in enumerate(steps))
    cats = ["Pedreiro", "Servente", "Eletricista", "Encanador", "Pintor", "Gesseiro", "Carpinteiro"]
    ch = "".join(f'<span class="chip" style="background:rgba(255,255,255,.1);color:#fff">{c}</span>' for c in cats)
    return f"""<div class="c dark grain" style="padding:84px 80px 160px">
  <div class="label">Foto boa tem lugar certo</div>
  <div class="h" style="font-size:84px;margin-top:20px;color:#fff">Seu portfólio<br>no <span class="o">TRAMPIN.</span></div>
  <div style="margin-top:34px">{rows}</div>
  <div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:30px">{ch}</div>
  <div style="margin-top:30px;font-size:28px;line-height:1.4;color:rgba(255,255,255,.7)">Sempre pede licença ao cliente antes de postar. Sem rosto, número da casa ou placa de carro.</div>
  <div style="margin-top:30px;background:{OR};border-radius:24px;padding:26px 34px;display:flex;justify-content:space-between;align-items:center">
    <div class="h" style="font-size:44px;color:#fff">trampin.com.br</div>
    <div style="font-family:PJS;font-weight:700;font-size:28px;color:#fff;text-align:right;line-height:1.25">Grátis · 11 cidades de MT<br>Quem faz bem, aparece.</div>
  </div>
  {foot(7, True)}
</div>"""

if __name__ == "__main__":
    slides = [s1, s2, s3, s4, s5, s6, s7]
    items = [(f"foto_ig_{i+1}.png", page(f(), W, H, CSS), W, H) for i, f in enumerate(slides)]
    render_pngs(items, OUT)
    print("ok", OUT)
