"""Carrossel de fotos TikTok 16/12/2026 — "Os 5 tipos de cliente que todo profissional de MT conhece em dezembro"
(humor de identificação em formato de 'cartas de personagem' com raridade, estilo jogo de cartas; faltam 9 dias pro Natal).
Estrutura de listas "tipos de cliente" de criadores de negócios; só a estrutura."""
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import page, render_pngs, logo, symbol, icon, OR, OR2, GR, CI, GE, BR

W, H = 1080, 1920
OUT = sys.argv[1] if len(sys.argv) > 1 else "out_tipos"
TOT = 7
PAD = "padding:190px 150px 400px 90px"

CSS = """
.paper{background:#F3F5F7}
.night{background:radial-gradient(120% 80% at 80% 0%,#3a3f47 0%,#252A31 45%,#171a1f 100%);color:#fff}
.foot{position:absolute;left:90px;right:150px;bottom:380px;display:flex;justify-content:space-between;align-items:center}
.pg{font-family:'PJS';font-weight:700;font-size:30px}
.card{background:#fff;border-radius:44px;box-shadow:0 24px 60px rgba(37,42,49,.16);overflow:hidden;border:6px solid #252A31}
.cardh{background:#252A31;color:#fff;padding:30px 40px;display:flex;justify-content:space-between;align-items:center}
.num{font-family:'PJS';font-weight:800;font-size:34px;letter-spacing:.1em;color:#F47B20}
.stars{font-size:40px;letter-spacing:4px;color:#F47B20}
.stars s{color:rgba(255,255,255,.25);text-decoration:none}
.art{height:300px;display:flex;align-items:center;justify-content:center;background:repeating-linear-gradient(135deg,#FFF3E9 0 26px,#FDE7D5 26px 52px);border-bottom:6px solid #252A31;position:relative}
.cat{position:absolute;right:28px;bottom:24px;background:#F47B20;color:#fff;font-family:'PJS';font-weight:800;font-size:30px;border-radius:999px;padding:10px 26px}
.cardb{padding:34px 40px 40px}
.name{font-family:'PJS';font-weight:800;font-size:60px;letter-spacing:-.035em;line-height:1.04;color:#252A31}
.lbl{font-family:'PJS';font-weight:800;font-size:27px;letter-spacing:.1em;text-transform:uppercase;color:#737B86;margin-top:30px}
.txt{font-size:38px;line-height:1.36;color:#3a414b;margin-top:8px}
.quote{font-size:40px;line-height:1.32;font-style:italic;font-weight:600;color:#252A31;margin-top:8px}
.tip{margin-top:30px;background:#FFF3E9;border-left:12px solid #F47B20;border-radius:20px;padding:24px 28px;font-size:36px;line-height:1.36;color:#252A31}
.tip b{font-family:'PJS';font-weight:800;color:#D96113}
.pn{margin-left:-.06em}
"""

def foot(n, dark=False):
    c = "rgba(255,255,255,.6)" if dark else CI
    arrow = " →" if n < TOT else ""
    return f'<div class="foot">{logo(36, dark=dark)}<span class="pg" style="color:{c}">{n}/{TOT}{arrow}</span></div>'

def stars(n, total=5):
    return f'<span class="stars">{"★"*n}<s>{"★"*(total-n)}</s></span>'

def card(n, rarity_txt, rarity_n, ic, cat, name, quote, fraq, tip, legend=False):
    border = "border-color:#F47B20" if legend else ""
    head = "background:#F47B20" if legend else ""
    numc = "color:#fff" if legend else ""
    return f"""<div class="c paper" style="{PAD}">
  <div class="card" style="{border};margin-top:10px">
    <div class="cardh" style="{head}"><span class="num" style="{numc}">TIPO {n} · {rarity_txt}</span>{stars(rarity_n).replace('class="stars"', 'class="stars" style="color:#fff"') if legend else stars(rarity_n)}</div>
    <div class="art">{icon(ic, 190, OR if not legend else OR2, 1.6)}<span class="cat">{cat}</span></div>
    <div class="cardb">
      <div class="name">{name}</div>
      <div class="lbl">Frase típica</div>
      <div class="quote">“{quote}”</div>
      <div class="lbl">Ponto fraco</div>
      <div class="txt">{fraq}</div>
      <div class="tip"><b>Dica:</b> {tip}</div>
    </div>
  </div>
  {foot(n+1)}
</div>"""

slides = []

# 1 capa
slides.append(f"""<div class="c night" style="{PAD}">
  <div style="display:inline-flex;align-self:flex-start;align-items:center;gap:14px;background:{OR};color:#fff;border-radius:999px;padding:16px 32px;font-family:'PJS';font-weight:800;font-size:36px;margin-top:30px">🎄 FALTAM 9 DIAS PRO NATAL</div>
  <div class="h" style="font-size:104px;margin-top:60px">Os 5 tipos<br>de cliente<br><span class="o">em dezembro.</span></div>
  <div style="font-size:46px;line-height:1.36;margin-top:46px;color:rgba(255,255,255,.85)">Todo profissional de obra em Mato Grosso já atendeu os 5.</div>
  <div style="display:flex;gap:22px;margin-top:70px">
    {''.join(f'<div style="width:150px;height:210px;border-radius:22px;background:#fff;border:5px solid {OR};transform:rotate({r}deg);display:flex;align-items:center;justify-content:center">{icon(i,80,OR,1.8)}</div>' for i,r in [("clock",-8),("drop",-3),("crack",3),("house",8)])}
    <div style="width:150px;height:210px;border-radius:22px;background:{OR};transform:rotate(12deg);display:flex;align-items:center;justify-content:center">{icon("star",80,"#fff",2)}</div>
  </div>
  <div class="h" style="font-size:58px;margin-top:70px">Qual deles<br>é <span class="o">você?</span> →</div>
  {foot(1, True)}
</div>""")

slides.append(card(1, "COMUM", 1, "clock", "Qualquer serviço", "O “tem que ficar pronto até dia 24”",
    "É coisinha rápida, né?",
    "Pediu ontem um serviço que leva três semanas.",
    "serviço grande tem prazo próprio. Pede proposta com antecedência e combina o prazo antes de começar."))
slides.append(card(2, "COMUM", 2, "drop", "Encanador", "O que lembrou da descarga quando a família confirmou",
    "Com 15 pessoas em casa, agora vai.",
    "A descarga corre sem parar desde o meio do ano.",
    "vazamento pequeno vira conta grande. Encanador antes da visita chegar."))
slides.append(card(3, "RARO", 3, "crack", "Pedreiro", "O da rachadura que já tem nome",
    "Ela tá ali desde 2023. Já é da família.",
    "Agora ela vai aparecer em todas as fotos da ceia.",
    "rachadura que cresce merece um pedreiro olhando. Melhor saber o porquê antes de cobrir."))
slides.append(card(4, "RARO", 4, "house", "Pintor", "O “só uma demão rapidinha”",
    "Passa uma tinta por cima que some.",
    "A mancha é de umidade, e umidade não some com tinta.",
    "primeiro resolve a causa da umidade, depois pinta. Aí a cor dura bem mais que o Natal."))
slides.append(card(5, "LENDÁRIO", 5, "star", "Muito procurado", "O que pediu proposta em novembro",
    "Natal? Já tá tudo pronto.",
    "Nenhum. Comparou propostas, combinou prazo e ainda avaliou o serviço.",
    "esse tipo existe. E dá pra virar ele no ano que vem.", legend=True))

cities = ("Cuiabá · Várzea Grande · Rondonópolis · Sinop · Tangará da Serra · Sorriso · Nova Mutum · "
          "Lucas do Rio Verde · Primavera do Leste · Barra do Garças · Cáceres")
slides.append(f"""<div class="c night" style="{PAD}">
  <div style="margin-top:20px">{symbol(110)}</div>
  <div class="h" style="font-size:84px;margin-top:44px">Seja qual for<br>o seu tipo,<br><span class="o">dá pra resolver.</span></div>
  <div style="margin-top:44px;background:rgba(255,255,255,.08);border-radius:28px;padding:28px 32px">
    <div class="h" style="font-size:40px;color:{OR}">Vai contratar?</div>
    <div style="font-size:38px;line-height:1.36;margin-top:8px;color:rgba(255,255,255,.9)">Publica o pedido e recebe propostas com mão de obra, materiais e prazo.</div>
  </div>
  <div style="margin-top:22px;background:rgba(255,255,255,.08);border-radius:28px;padding:28px 32px">
    <div class="h" style="font-size:40px;color:{OR}">É profissional?</div>
    <div style="font-size:38px;line-height:1.36;margin-top:8px;color:rgba(255,255,255,.9)">Monta o perfil e vê os pedidos abertos da sua cidade.</div>
  </div>
  <div style="margin-top:30px;font-size:28px;line-height:1.5;color:rgba(255,255,255,.6);font-weight:600">{cities}</div>
  <div style="position:absolute;left:90px;right:150px;bottom:380px;display:flex;justify-content:space-between;align-items:center">
    <div style="background:{OR};color:#fff;border-radius:999px;padding:22px 36px;font-family:'PJS';font-weight:800;font-size:40px">Grátis · link na bio</div>
    <div class="h" style="font-size:34px;text-align:right;line-height:1.2;letter-spacing:-.02em">Quem faz bem,<br><span class="o">aparece.</span></div>
  </div>
</div>""")

def fixp(h):
    return re.sub(r"(?<=[A-Za-zÀ-ú>])([.?!,])(?=\s|<|$)", r'<span class="pn">\1</span>', h)

if __name__ == "__main__":
    render_pngs([(f"tipos_tt_{i+1}.png", page(fixp(s), W, H, CSS), W, H) for i, s in enumerate(slides)], OUT)
    from PIL import Image
    for i in range(len(slides)):
        p = pathlib.Path(OUT) / f"tipos_tt_{i+1}.png"
        Image.open(p).convert("RGB").save(p.with_suffix(".jpg"), "JPEG", quality=92)
    print("ok", OUT)
