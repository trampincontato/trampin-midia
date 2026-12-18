"""Carrossel IG 19/12/2026 — "Segundo um estudo que eu acabei de inventar…"
Trend "A Study I Just Made Up" (frase engraçada com 'estudo inventado', NewEngen atualizado 11/12/2026),
adaptada em carrossel de fichas de 'estudo' sobre a casa em dezembro. Só a estrutura. Sem números inventados."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import page, render_pngs, logo, symbol, icon, OR, OR2, GR, CI, GE, BR

W, H = 1080, 1350
OUT = sys.argv[1] if len(sys.argv) > 1 else "out_estudo"
TOT = 7

CSS = """
.grid{background-color:#fff;background-image:linear-gradient(#E7EBEF 2px,transparent 2px),linear-gradient(90deg,#E7EBEF 2px,transparent 2px);background-size:54px 54px}
.top{position:absolute;left:80px;right:80px;top:70px;display:flex;justify-content:space-between;align-items:center}
.pg{font-family:'PJS';font-weight:700;font-size:28px}
.foot{position:absolute;left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:center;font-size:27px;font-weight:600}
.sheet{position:absolute;left:80px;right:80px;top:160px;bottom:130px;background:#fff;border:5px solid #252A31;border-radius:30px;box-shadow:14px 14px 0 #252A31;padding:46px 52px;display:flex;flex-direction:column}
.kick{font-family:'PJS';font-weight:800;font-size:26px;letter-spacing:.14em;text-transform:uppercase;color:#737B86}
.no{font-family:'PJS';font-weight:800;font-size:30px;letter-spacing:.08em;color:#F47B20}
.lbl{font-family:'PJS';font-weight:800;font-size:25px;letter-spacing:.12em;text-transform:uppercase;color:#737B86;margin-top:26px}
.find{font-family:'PJS';font-weight:800;font-size:66px;letter-spacing:-.03em;line-height:1.1;color:#252A31;margin-top:10px}
.conc{position:relative;z-index:1;margin-top:12px;background:#FFF3E9;border-left:12px solid #F47B20;border-radius:18px;padding:26px 30px;font-size:38px;line-height:1.36;color:#252A31}
.who{position:relative;z-index:1;display:flex;align-items:center;gap:20px;margin-top:auto}
.chip2{font-family:'PJS';font-weight:800;font-size:34px;background:#252A31;color:#fff;border-radius:999px;padding:14px 30px;display:inline-flex;align-items:center;gap:14px}
.stamp{position:absolute;right:46px;top:44px;transform:rotate(9deg);border:6px solid #F47B20;color:#F47B20;font-family:'PJS';font-weight:800;font-size:34px;letter-spacing:.12em;padding:8px 20px;border-radius:12px;opacity:.92;background:rgba(255,255,255,.85)}
.ast{font-size:24px;color:#737B86;margin-top:16px}
"""

def top(n, dark=False):
    c = "rgba(255,255,255,.75)" if dark else CI
    return f'<div class="top">{logo(38, dark=dark)}<span class="pg" style="color:{c}">{n}/{TOT}{" →" if n < TOT else ""}</span></div>'

def foot(dark=False):
    c = "rgba(255,255,255,.85)" if dark else CI
    return f'<div class="foot" style="color:{c}"><span>Quem faz bem, aparece.</span><span>trampin.com.br</span></div>'

def capa():
    body = f"""<div class="c orange">
  {top(1, dark=True).replace(logo(38, dark=True), logo(38, mono=BR))}
  <div style="position:absolute;left:80px;right:80px;top:190px">
    <div class="kick" style="color:rgba(255,255,255,.85)">Edição de fim de ano · Mato Grosso</div>
    <div class="h" style="font-size:132px;color:#fff;margin-top:30px">Segundo um<br>estudo que eu<br>acabei de<br><span style="color:#252A31">inventar…</span></div>
  </div>
  <div style="position:absolute;left:80px;right:80px;bottom:150px;background:#fff;border:5px solid #252A31;border-radius:28px;box-shadow:12px 12px 0 #252A31;padding:34px 40px;transform:rotate(-1.5deg)">
    <div style="font-family:PJS;font-weight:800;font-size:50px;line-height:1.15;color:#252A31">5 descobertas sobre a sua casa em dezembro.</div>
    <div style="font-size:36px;color:#737B86;margin-top:14px;line-height:1.35">Fonte: nenhuma. Mas você já viu acontecer.</div>
    <div class="stamp" style="top:-34px;right:30px">INVENTADO</div>
  </div>
  {foot(dark=True)}
</div>"""
    return page(body, W, H, CSS)

def ficha(n, ic, cat, find, conc, extra=""):
    body = f"""<div class="c grid">
  {top(n+1)}
  <div class="sheet">
    <div class="stamp">INVENTADO</div>
    <div class="no">ESTUDO Nº {n}</div>
    <div class="kick" style="margin-top:6px;font-size:22px;max-width:520px;line-height:1.4">Instituto de Coisas Que Todo Mundo Já Viu</div>
    <div style="position:absolute;right:40px;bottom:30px;opacity:.07">{icon(ic, 330, GR, 1.6)}</div>
    <div class="lbl" style="margin-top:44px">Descoberta</div>
    <div class="find">{find}</div>
    <div class="lbl" style="margin-top:40px">Conclusão (essa é séria)</div>
    <div class="conc">{conc}</div>
    <div class="who"><span class="lbl" style="margin:0">Quem resolve</span>
      <span class="chip2">{icon(ic, 40, OR, 2.2)}{cat}</span>{extra}</div>
  </div>
  {foot()}
</div>"""
    return page(body, W, H, CSS)

def cta():
    step = lambda k, t: (f'<div style="display:flex;gap:24px;align-items:flex-start;margin:22px 0">'
                         f'<span style="flex:none;width:62px;height:62px;border-radius:50%;background:{OR};color:#fff;font-family:PJS;font-weight:800;font-size:34px;display:flex;align-items:center;justify-content:center">{k}</span>'
                         f'<span style="font-size:40px;line-height:1.32;color:#fff;padding-top:6px">{t}</span></div>')
    body = f"""<div class="c dark grain">
  {top(7, dark=True)}
  <div style="position:absolute;left:80px;right:80px;top:180px">
    <div class="h" style="font-size:96px;color:#fff">Estudo inventado.<br>Solução de <span class="o">verdade.</span></div>
    <div style="margin-top:40px">
      {step(1, "Publica o pedido no TRAMPIN: o que precisa, cidade e bairro.")}
      {step(2, "Recebe propostas com mão de obra, materiais e prazo.")}
      {step(3, "Conversa pelo chat e escolhe pela nota de quem já contratou.")}
    </div>
    <div style="margin-top:30px;background:rgba(255,255,255,.08);border-radius:22px;padding:28px 32px;font-size:35px;line-height:1.38;color:rgba(255,255,255,.9)">
      <b style="color:#fff">Profissional?</b> Perfil grátis com suas fotos e os pedidos da sua cidade.</div>
    <div style="margin-top:40px;display:flex;gap:20px;align-items:center">
      <span style="background:{OR};color:#fff;font-family:PJS;font-weight:800;font-size:40px;border-radius:999px;padding:14px 34px">Grátis</span>
      <span style="font-size:31px;color:rgba(255,255,255,.75);line-height:1.3">pra quem contrata e pra quem trabalha<br>11 cidades de Mato Grosso</span>
    </div>
  </div>
  {foot(dark=True)}
</div>"""
    return page(body, W, H, CSS)

items = [("estudo_ig_1.png", capa(), W, H)]
F = [
 ("drop", "Encanador", "O ralo do box só entope no dia em que a casa tá cheia de visita.",
  "Água demorando pra descer já é o aviso. Chama antes da família chegar."),
 ("plug", "Eletricista", "A tomada que esquenta é sempre a que você mais usa.",
  "Tomada quente, com cheiro de queimado ou faísca não é normal. Para de usar e chama o eletricista."),
 ("camera", "Pintor", "A parede descascada sempre aparece no fundo da foto de família.",
  "Pintura que dura começa antes da tinta: parede lixada, corrigida e preparada."),
 ("house", "Carpinteiro", "A porta que range só range de madrugada, quando a casa toda tá dormindo.",
  "Porta rangendo, raspando no chão ou sem fechar direito tem ajuste. Não precisa esperar estragar."),
 ("crack", "Gesseiro", "A trinca no forro só aparece quando você deita no sofá depois do almoço.",
  "Com as chuvas de dezembro em MT, trinca com mancha amarelada pode ser água vindo de cima. Vale olhar o telhado também."),
]
for i, (ic, cat, f, c) in enumerate(F, 1):
    extra = '<span class="chip2" style="background:#F47B20">Pedreiro</span>' if cat == "Gesseiro" else ""
    items.append((f"estudo_ig_{i+1}.png", ficha(i, ic, cat, f, c, extra), W, H))
items.append(("estudo_ig_7.png", cta(), W, H))
render_pngs(items, OUT)
print("ok", OUT)
