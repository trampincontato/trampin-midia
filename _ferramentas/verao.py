"""Carrossel IG 22/12/2026 — "Começou o verão. Em Mato Grosso, sol de rachar e temporal convivem."
Newsjacking do início do verão (solstício 21/12/2026, 17h50 de Brasília — Catraca Livre 03/12/2026)
na estrutura split-screen da trend "These can coexist btw" (SocialBee, 26/11/2026). Só a estrutura.
Sem números inventados."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import page, render_pngs, logo, icon, OR, OR2, GR, CI, GE, BR

W, H = 1080, 1350
OUT = sys.argv[1] if len(sys.argv) > 1 else "out_verao"
TOT = 7

SUN = """<svg width="%(s)d" height="%(s)d" viewBox="0 0 200 200"><g stroke="#FFE2C2" stroke-width="10" stroke-linecap="round">
<line x1="100" y1="10" x2="100" y2="38"/><line x1="100" y1="162" x2="100" y2="190"/><line x1="10" y1="100" x2="38" y2="100"/><line x1="162" y1="100" x2="190" y2="100"/>
<line x1="36" y1="36" x2="56" y2="56"/><line x1="144" y1="144" x2="164" y2="164"/><line x1="36" y1="164" x2="56" y2="144"/><line x1="144" y1="56" x2="164" y2="36"/></g>
<circle cx="100" cy="100" r="46" fill="#FFE2C2"/><circle cx="100" cy="100" r="34" fill="#FFF4E8"/></svg>"""

RAIN = """<svg width="%(s)d" height="%(s)d" viewBox="0 0 200 200">
<path d="M52 118a30 30 0 0 1-2-60 42 42 0 0 1 80-8 34 34 0 0 1 18 68z" fill="#3A414B" stroke="#5B6573" stroke-width="5"/>
<path d="M104 118l-14 28h16l-10 26 28-36h-16l10-18z" fill="#F47B20"/>
<g stroke="#7FA6C9" stroke-width="7" stroke-linecap="round"><line x1="56" y1="134" x2="46" y2="160"/><line x1="76" y1="140" x2="66" y2="166"/>
<line x1="146" y1="134" x2="136" y2="160"/><line x1="160" y1="150" x2="152" y2="172"/><line x1="64" y1="174" x2="58" y2="190"/></g></svg>"""

CSS = """
.top{position:absolute;left:70px;right:70px;top:52px;display:flex;justify-content:space-between;align-items:center;z-index:3}
.pg{font-family:'PJS';font-weight:700;font-size:28px}
.foot{position:absolute;left:70px;right:70px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font-size:26px;font-weight:600}
.half{position:absolute;left:40px;right:40px;border-radius:34px;overflow:hidden;padding:40px 48px;display:flex;flex-direction:column;justify-content:center}
.sun{background:linear-gradient(135deg,#F47B20,#D96113);color:#fff}
.rain{background:#252A31;color:#fff}
.tag{font-family:'PJS';font-weight:800;font-size:24px;letter-spacing:.16em;text-transform:uppercase;opacity:.85}
.ph{font-family:'PJS';font-weight:800;font-size:58px;letter-spacing:-.03em;line-height:1.08;margin-top:12px;max-width:640px;position:relative;z-index:1}
.art{position:absolute;right:26px;top:50%;transform:translateY(-50%);opacity:.95}
.btw{position:absolute;left:50%;transform:translate(-50%,-50%);z-index:4;background:#fff;color:#252A31;font-family:'PJS';font-weight:800;font-size:30px;padding:14px 32px;border-radius:999px;border:5px solid #252A31;white-space:nowrap}
.fix{position:absolute;left:40px;right:40px;background:#fff;border-radius:30px;padding:30px 40px;box-shadow:0 10px 0 #E2E6EA}
.lbl{font-family:'PJS';font-weight:800;font-size:23px;letter-spacing:.14em;text-transform:uppercase;color:#737B86}
.tx{font-size:35px;line-height:1.36;color:#252A31;margin-top:10px}
.chip2{font-family:'PJS';font-weight:800;font-size:30px;background:#252A31;color:#fff;border-radius:999px;padding:10px 26px;display:inline-flex;align-items:center;gap:12px;margin-right:12px}
"""

def top(n, dark=False):
    c = "rgba(255,255,255,.75)" if dark else CI
    return f'<div class="top">{logo(36, dark=dark)}<span class="pg" style="color:{c}">{n}/{TOT}{" →" if n < TOT else ""}</span></div>'

def foot(dark=False):
    c = "rgba(255,255,255,.85)" if dark else CI
    return f'<div class="foot" style="color:{c}"><span>Quem faz bem, aparece.</span><span>trampin.com.br</span></div>'

def capa():
    body = f"""<div class="c light">
  {top(1)}
  <div style="position:absolute;left:70px;right:70px;top:140px">
    <div class="lbl" style="color:{OR}">O verão começou · 21/12</div>
    <div class="h" style="font-size:88px;margin-top:16px">Em Mato Grosso,<br>ele só deixou<br><span class="o">oficial.</span></div>
  </div>
  <div class="half sun" style="top:540px;height:300px">
    <div class="tag">14h</div><div class="ph" style="font-size:64px">Sol de rachar.</div>
    <div class="art">{SUN % {'s': 250}}</div></div>
  <div class="btw" style="top:860px">e convivem, viu?</div>
  <div class="half rain" style="top:880px;height:300px">
    <div class="tag">16h</div><div class="ph" style="font-size:64px">Temporal.</div>
    <div class="art">{RAIN % {'s': 250}}</div></div>
  <div style="position:absolute;left:70px;right:70px;top:1206px;font-family:PJS;font-weight:800;font-size:34px;color:#252A31">A sua casa sente os dois. Arrasta →</div>
</div>"""
    return page(body, W, H, CSS)

def par(n, ic, sol, chuva, fix, cats):
    chips = "".join(f'<span class="chip2">{icon(ic, 34, OR, 2.2) if i == 0 else ""}{c}</span>' for i, c in enumerate(cats))
    body = f"""<div class="c light">
  {top(n)}
  <div class="half sun" style="top:130px;height:330px">
    <div class="tag">☀ Sol</div><div class="ph">{sol}</div>
    <div class="art" style="opacity:.55">{SUN % {'s': 230}}</div></div>
  <div class="btw" style="top:478px">os dois convivem</div>
  <div class="half rain" style="top:496px;height:330px">
    <div class="tag">⛈ Chuva</div><div class="ph">{chuva}</div>
    <div class="art" style="opacity:.6">{RAIN % {'s': 230}}</div></div>
  <div class="fix" style="top:856px;height:378px;display:flex;flex-direction:column">
    <div class="lbl" style="color:{OR}">O que resolve os dois</div>
    <div class="tx">{fix}</div>
    <div style="margin-top:auto"><span class="lbl" style="margin-right:16px">Quem faz</span>{chips}</div>
  </div>
  {foot()}
</div>"""
    return page(body, W, H, CSS)

def cta():
    step = lambda k, t: (f'<div style="display:flex;gap:24px;align-items:flex-start;margin:20px 0">'
                         f'<span style="flex:none;width:60px;height:60px;border-radius:50%;background:{OR};color:#fff;font-family:PJS;font-weight:800;font-size:32px;display:flex;align-items:center;justify-content:center">{k}</span>'
                         f'<span style="font-size:38px;line-height:1.32;color:#fff;padding-top:6px">{t}</span></div>')
    body = f"""<div class="c dark grain">
  {top(7, dark=True)}
  <div style="position:absolute;left:80px;right:80px;top:170px">
    <div class="h" style="font-size:84px;color:#fff">Sol e chuva convivem.<br>Verão e casa em dia<br><span class="o">também.</span></div>
    <div style="margin-top:36px">
      {step(1, "Publica o pedido no TRAMPIN: o que precisa, cidade e bairro.")}
      {step(2, "Recebe propostas com mão de obra, materiais e prazo.")}
      {step(3, "Conversa pelo chat e escolhe pela nota de quem já contratou.")}
    </div>
    <div style="margin-top:26px;background:rgba(255,255,255,.08);border-radius:22px;padding:26px 32px;font-size:34px;line-height:1.38;color:rgba(255,255,255,.9)">
      <b style="color:#fff">Profissional?</b> Verão é temporada de chamado. Perfil grátis, botão "disponível" ligado e os pedidos da sua cidade.</div>
    <div style="margin-top:34px;display:flex;gap:20px;align-items:center">
      <span style="background:{OR};color:#fff;font-family:PJS;font-weight:800;font-size:40px;border-radius:999px;padding:14px 34px">Grátis</span>
      <span style="font-size:30px;color:rgba(255,255,255,.75);line-height:1.3">pra quem contrata e pra quem trabalha<br>11 cidades de Mato Grosso</span>
    </div>
  </div>
  {foot(dark=True)}
</div>"""
    return page(body, W, H, CSS)

P = [
 ("house", "Telhado esquentando a tarde inteira.", "Temporal testando cada telha.",
  "Telha quebrada ou fora do lugar e calha entupida: dá pra ver no seco. Melhor revisar antes do próximo temporal do que no meio dele.",
  ["Pedreiro"]),
 ("plug", "Ventilador ligado o dia todo, em todo cômodo.", "Tomada do quintal pegando chuva.",
  "Circuito sobrecarregado e tomada externa sem proteção contra água não são coisa pra improvisar. Isso é com eletricista.",
  ["Eletricista"]),
 ("crack", "Calçada e muro trincando no calor.", "Poça na garagem que não vai embora.",
  "Trinca deixa a água entrar, e piso sem caimento pro ralo junta poça. O conserto certo resolve os dois de uma vez.",
  ["Pedreiro", "Servente"]),
 ("drop", "Água saindo quente da torneira no meio da tarde.", "Ralo e calha transbordando no temporal.",
  "Caixa d'água tampada, cano exposto ao sol protegido, ralo e caixa de gordura limpos antes das chuvas.",
  ["Encanador"]),
 ("tool", "Fachada desbotando no sol.", "Porta de madeira inchando e emperrando.",
  "Tinta própria pra área externa protege a fachada. Porta que emperra na umidade tem ajuste e acabamento que protege a madeira.",
  ["Pintor", "Carpinteiro"]),
]
items = [("verao_ig_1.png", capa(), W, H)]
for i, (ic, s, c, f, cats) in enumerate(P, 2):
    items.append((f"verao_ig_{i}.png", par(i, ic, s, c, f, cats), W, H))
items.append(("verao_ig_7.png", cta(), W, H))
render_pngs(items, OUT)
print("ok", OUT)
