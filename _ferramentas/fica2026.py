"""Carrossel IG 26/12/2026 — "Coisas que eu deixo em 2026 na hora de contratar serviço."
Trend "Things I'm leaving behind in 2026" (lista de hábitos que ficam no ano velho, 1 por lâmina, fecha com pergunta),
puxada pros hábitos de contratação, lado do CLIENTE, com linha pro profissional.
Visual: caixas de papelão "FICA EM 2026" (cara de mudança/arrumação de fim de ano) × card branco "EM 2027".
Sem números inventados; só funções reais do app."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import page, render_pngs, logo, icon, symbol, OR, OR2, GR, CI, GE, BR

W, H = 1080, 1350
OUT = sys.argv[1] if len(sys.argv) > 1 else "out_fica"
TOT = 7
KR, KR2, KR3 = "#C9955E", "#B3804B", "#DDB07C"

CSS = """
.top{position:absolute;left:70px;right:70px;top:52px;display:flex;justify-content:space-between;align-items:center;z-index:3}
.pg{font-family:'PJS';font-weight:700;font-size:28px}
.foot{position:absolute;left:70px;right:70px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font-size:26px;font-weight:600}
.lbl{font-family:'PJS';font-weight:800;letter-spacing:.14em;text-transform:uppercase}
.box{position:absolute;border-radius:10px;box-shadow:0 22px 0 rgba(37,42,49,.10)}
.mk{font-family:'PJS';font-weight:800;color:#2B2622;letter-spacing:-0.02em}
.stamp{display:inline-block;border:6px solid #E0482B;color:#E0482B;border-radius:12px;font-family:'PJS';font-weight:800;letter-spacing:.08em;text-transform:uppercase}
.card{position:absolute;background:#fff;border-radius:34px;box-shadow:0 14px 0 rgba(37,42,49,.08);overflow:hidden}
.tx{font-size:37px;line-height:1.38;color:#252A31}
.chip2{font-family:'PJS';font-weight:800;font-size:28px;background:#252A31;color:#fff;border-radius:999px;padding:10px 24px;display:inline-flex;align-items:center;gap:10px;margin:0 12px 12px 0}
"""

def top(n, dark=False):
    c = "rgba(255,255,255,.75)" if dark else CI
    return f'<div class="top">{logo(36, dark=dark)}<span class="pg" style="color:{c}">{n}/{TOT}{" →" if n < TOT else ""}</span></div>'

def foot(dark=False):
    c = "rgba(255,255,255,.85)" if dark else CI
    return f'<div class="foot" style="color:{c}"><span>Quem faz bem, aparece.</span><span>trampin.com.br</span></div>'

def box(left, top_, w, h, inner="", rot=0):
    """Caixa de papelão vista de frente, abas de cima abertas, fita laranja."""
    flap = int(h * 0.20)
    return f"""<div style="position:absolute;left:{left}px;top:{top_}px;width:{w}px;height:{h + flap}px;transform:rotate({rot}deg)">
  <div style="position:absolute;left:-{int(w*0.06)}px;top:0;width:{int(w*0.56)}px;height:{flap}px;background:{KR3};transform:skewX(-18deg);border-radius:8px 8px 0 0"></div>
  <div style="position:absolute;right:-{int(w*0.06)}px;top:0;width:{int(w*0.56)}px;height:{flap}px;background:{KR2};transform:skewX(18deg);border-radius:8px 8px 0 0"></div>
  <div class="box" style="left:0;top:{flap}px;width:{w}px;height:{h}px;background:{KR}">
    <div style="position:absolute;left:0;right:0;top:0;height:16px;background:{KR2};border-radius:10px 10px 0 0"></div>
    <div style="position:absolute;left:{w//2-38}px;top:0;width:76px;height:{int(h*0.32)}px;background:{OR};opacity:.92"></div>
    {inner}
  </div>
</div>"""

def capa():
    lab = f"""<div style="position:absolute;left:70px;right:70px;top:150px;background:#FBF6EE;border-radius:10px;padding:26px 30px;transform:rotate(-2deg);box-shadow:0 6px 0 rgba(0,0,0,.08)">
      <div class="mk" style="font-size:44px;line-height:1.15">Orçamento de boca.<br>Só o mais barato.<br>Tudo no áudio…</div></div>
      <div style="position:absolute;right:46px;bottom:44px;transform:rotate(-8deg)"><span class="stamp" style="font-size:44px;padding:10px 22px;background:rgba(255,255,255,.55)">Fica em 2026</span></div>"""
    body = f"""<div class="c light grain">
  {top(1)}
  <div style="position:absolute;left:70px;right:70px;top:140px;z-index:2">
    <div class="lbl" style="font-size:26px;color:{OR}">Arrumação de fim de ano</div>
    <div class="h" style="font-size:86px;margin-top:14px">Coisas que eu deixo<br>em <span class="o">2026</span><br>na hora de contratar.</div>
  </div>
  {box(150, 560, 780, 480, lab, -1.5)}
  <div style="position:absolute;left:70px;right:70px;bottom:44px;display:flex;justify-content:space-between;align-items:center">
    <span style="font-size:30px;font-weight:600;color:{CI}">5 hábitos que dão dor de cabeça na obra</span>
    <span style="background:{OR};color:#fff;font-family:PJS;font-weight:800;font-size:30px;border-radius:999px;padding:12px 28px">Arrasta →</span>
  </div>
</div>"""
    return page(body, W, H, CSS)

def item(n, old, old2, ic, new_t, new_tx, chips):
    ch = "".join(f'<span class="chip2">{c}</span>' for c in chips)
    lab = f"""<div style="position:absolute;left:60px;right:60px;top:128px;background:#FBF6EE;border-radius:10px;padding:24px 30px;transform:rotate(-1.5deg);box-shadow:0 6px 0 rgba(0,0,0,.08)">
      <div class="mk" style="font-size:50px;line-height:1.08;white-space:nowrap">{old}</div>
      <div style="font-size:30px;line-height:1.3;color:#5B5149;margin-top:10px">{old2}</div></div>
      <div style="position:absolute;right:34px;bottom:26px;transform:rotate(-7deg)"><span class="stamp" style="font-size:34px;padding:8px 18px;background:rgba(255,255,255,.55)">Fica em 2026</span></div>"""
    body = f"""<div class="c light grain">
  {top(n)}
  <div class="lbl" style="position:absolute;left:70px;top:128px;font-size:26px;color:{CI}">Hábito {n-1}/5 que eu deixo</div>
  {box(90, 176, 900, 440, lab, -1)}
  <div style="position:absolute;left:0;right:0;top:722px;display:flex;justify-content:center">
    <div style="width:84px;height:84px;border-radius:50%;background:{OR};display:flex;align-items:center;justify-content:center;box-shadow:0 8px 0 rgba(217,97,19,.35)">
      <svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v16M5 13l7 7 7-7"/></svg></div>
  </div>
  <div class="card" style="left:70px;right:70px;top:826px;height:440px">
    <div style="background:{GR};color:#fff;padding:20px 40px;display:flex;justify-content:space-between;align-items:center">
      <span class="lbl" style="font-size:26px">Em 2027</span><span class="lbl" style="font-size:26px;color:{OR}">✓ do jeito certo</span></div>
    <div style="padding:30px 40px 0 40px">
      <div style="display:flex;gap:24px;align-items:center">
        <div style="flex:none;width:92px;height:92px;border-radius:24px;background:#FDEBDD;display:flex;align-items:center;justify-content:center">{icon(ic, 58, OR, 2.1)}</div>
        <div class="h" style="font-size:52px;line-height:1.05">{new_t}</div>
      </div>
      <div class="tx" style="margin-top:22px;font-size:34px">{new_tx}</div>
      <div style="margin-top:20px">{ch}</div>
    </div>
  </div>
</div>"""
    return page(body, W, H, CSS)

def step(n, t):
    return (f'<div style="display:flex;gap:22px;align-items:center;margin:15px 0">'
            f'<span style="flex:none;width:62px;height:62px;border-radius:50%;background:{OR};color:#fff;font-family:PJS;font-weight:800;font-size:32px;display:flex;align-items:center;justify-content:center">{n}</span>'
            f'<span style="font-size:35px;line-height:1.3;color:#fff">{t}</span></div>')

def cta():
    body = f"""<div class="c dark grain">
  {top(7, dark=True)}
  <div style="position:absolute;left:70px;right:70px;top:150px">
    <div class="lbl" style="font-size:26px;color:{OR}">Caixa fechada, ano novo</div>
    <div class="h" style="font-size:80px;color:#fff;margin-top:14px">2027 começa com<br>o pedido <span class="o">certo.</span></div>
    <div style="margin-top:34px">
      {step(1, "Publica o pedido no TRAMPIN: o que precisa, cidade e bairro.")}
      {step(2, "Recebe propostas com mão de obra, materiais e prazo.")}
      {step(3, "Compara pela nota, conversa no chat e fecha o contrato digital.")}
    </div>
    <div style="margin-top:26px;background:rgba(255,255,255,.08);border-radius:22px;padding:26px 32px;font-size:33px;line-height:1.38;color:rgba(255,255,255,.9)">
      <b style="color:#fff">Profissional?</b> Deixa em 2026 o orçamento só de boca. No TRAMPIN, sua proposta já sai com mão de obra, materiais e prazo. Perfil grátis.</div>
    <div style="margin-top:30px;display:flex;gap:20px;align-items:center">
      <span style="background:{OR};color:#fff;font-family:PJS;font-weight:800;font-size:40px;border-radius:999px;padding:14px 34px">Grátis</span>
      <span style="font-size:30px;color:rgba(255,255,255,.75);line-height:1.3">pra quem contrata e pra quem trabalha<br>11 cidades de Mato Grosso</span>
    </div>
    <div class="h" style="margin-top:40px;font-size:46px;color:#fff">Qual hábito <span class="o">fica em 2026</span> aí?</div>
  </div>
  {foot(dark=True)}
</div>"""
    return page(body, W, H, CSS)

P = [
 ("Orçamento de boca.", "Sem prazo no papel. “Uns três dias” viraram três semanas.",
  "doc", "Proposta por escrito.", "Mão de obra, materiais e prazo separados, do jeito que chega no pedido.", ["Proposta completa"]),
 ("Escolher só pelo mais barato.", "E depois pagar de novo pra refazer.",
  "star", "Comparar a proposta inteira.", "O que inclui, o prazo e a nota de quem já contratou. Barato que vira refazer sai caro.", ["Nota de 1 a 5 estrelas"]),
 ("Combinar tudo no áudio.", "Na hora de cobrar, ninguém lembra o que foi dito.",
  "chat", "Tudo combinado por escrito.", "Conversa no chat do pedido e contrato digital com escopo, materiais, prazo e forma de pagamento.", ["Chat do pedido", "Contrato digital"]),
 ("Comprar material no chute.", "Sobra cimento, falta piso, e a obra para no meio.",
  "tool", "Material combinado antes.", "Quem compra, o quê e quanto. A proposta já mostra os materiais à parte da mão de obra.", ["Pedreiro", "Pintor", "Gesseiro"]),
 ("Mexer na fiação pelo tutorial.", "“Vi num vídeo, parecia fácil.”",
  "bolt", "Elétrica é com eletricista.", "Disjuntor que cai, tomada que esquenta ou fio aparente: desliga e chama quem sabe.", ["Eletricista"]),
]
items = [("fica_ig_1.png", capa(), W, H)]
for i, (o, o2, ic, nt, ntx, ch) in enumerate(P, 2):
    items.append((f"fica_ig_{i}.png", item(i, o, o2, ic, nt, ntx, ch), W, H))
items.append(("fica_ig_7.png", cta(), W, H))
render_pngs(items, OUT)
print("ok", OUT)
