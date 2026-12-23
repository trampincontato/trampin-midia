"""Carrossel IG 24/12/2026 — "Casa vazia no Natal, temporal em Mato Grosso: faz isso antes de fechar a porta."
Checklist salvável em formato "plaquinha de maçaneta" (door hanger), lado do CLIENTE, véspera de Natal.
Ref. de estrutura: carrossel "checklist antes de viajar / salva pra usar" de perfis de casa e organização.
Sem números inventados; dicas genéricas e corretas, com indicação do profissional."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import page, render_pngs, logo, icon, symbol, OR, OR2, GR, CI, GE, BR

W, H = 1080, 1350
OUT = sys.argv[1] if len(sys.argv) > 1 else "out_saida"
TOT = 7

CSS = """
.top{position:absolute;left:70px;right:70px;top:52px;display:flex;justify-content:space-between;align-items:center;z-index:3}
.pg{font-family:'PJS';font-weight:700;font-size:28px}
.foot{position:absolute;left:70px;right:70px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font-size:26px;font-weight:600}
.hang{position:absolute;background:#fff;border-radius:46px;box-shadow:0 18px 0 rgba(37,42,49,.10)}
.hole{position:absolute;left:50%;transform:translateX(-50%);border-radius:50%}
.band{background:#F47B20;color:#fff;display:flex;align-items:center;justify-content:space-between}
.lbl{font-family:'PJS';font-weight:800;letter-spacing:.14em;text-transform:uppercase}
.box{width:78px;height:78px;border-radius:18px;background:#fff;display:flex;align-items:center;justify-content:center}
.tx{font-size:37px;line-height:1.4;color:#252A31}
.chip2{font-family:'PJS';font-weight:800;font-size:30px;background:#252A31;color:#fff;border-radius:999px;padding:10px 26px;display:inline-flex;align-items:center;gap:12px;margin-right:12px}
"""

def top(n, dark=False):
    c = "rgba(255,255,255,.75)" if dark else CI
    return f'<div class="top">{logo(36, dark=dark)}<span class="pg" style="color:{c}">{n}/{TOT}{" →" if n < TOT else ""}</span></div>'

def foot(dark=False):
    c = "rgba(255,255,255,.85)" if dark else CI
    return f'<div class="foot" style="color:{c}"><span>Quem faz bem, aparece.</span><span>trampin.com.br</span></div>'

DOOR = """<svg width="430" height="900" viewBox="0 0 430 900">
<rect x="0" y="0" width="430" height="900" rx="10" fill="#3A414B"/>
<rect x="22" y="22" width="386" height="878" rx="6" fill="#B9692A"/>
<rect x="60" y="70" width="310" height="300" rx="10" fill="none" stroke="#9C561F" stroke-width="10"/>
<rect x="60" y="430" width="310" height="420" rx="10" fill="none" stroke="#9C561F" stroke-width="10"/>
</svg>"""

def capa():
    hanger = f"""<div class="hang" style="left:670px;top:539px;width:300px;height:560px;transform:rotate(4deg);transform-origin:50% 91px">
      <div class="hole" style="top:36px;width:110px;height:110px;background:#B9692A"></div>
      <div style="position:absolute;left:0;right:0;top:180px;text-align:center;padding:0 26px">
        <div class="lbl" style="font-size:24px;color:{CI}">Antes de sair</div>
        <div class="h" style="font-size:56px;margin-top:10px;color:#252A31">Confere<br><span class="o">tudo.</span></div>
        <div style="margin:26px auto 0;width:96px;height:96px;border-radius:22px;background:{OR};display:flex;align-items:center;justify-content:center">{icon("check", 64, BR, 3.4)}</div>
        <div style="margin-top:22px">{symbol(54)}</div>
      </div></div>"""
    body = f"""<div class="c dark grain">
  {top(1, dark=True)}
  <div style="position:absolute;left:70px;right:70px;top:140px;z-index:2">
    <div class="lbl" style="font-size:26px;color:{OR}">Véspera de Natal · 24/12</div>
    <div class="h" style="font-size:80px;margin-top:16px;color:#fff">Casa vazia no Natal.<br>Temporal em<br>Mato Grosso.</div>
  </div>
  <div style="position:absolute;left:520px;top:470px">{DOOR}</div>
  {hanger}
  <div style="position:absolute;left:792px;top:602px;width:56px;height:56px;border-radius:50%;background:#D9DDE2;border:6px solid #F3F5F7"></div>
  <div style="position:absolute;left:740px;top:620px;width:80px;height:20px;border-radius:10px;background:#F3F5F7"></div>
  <div style="position:absolute;left:70px;width:430px;top:560px">
    <div class="h" style="font-size:66px;color:#fff;line-height:1.06">Faz isso<br>antes de<br>fechar a<br><span class="o">porta.</span></div>
    <div style="margin-top:40px;font-size:34px;line-height:1.4;color:rgba(255,255,255,.82)">5 itens pra conferir antes da ceia ou da viagem.</div>
    <div style="margin-top:34px;display:inline-block;background:{OR};color:#fff;font-family:PJS;font-weight:800;font-size:30px;border-radius:999px;padding:14px 30px">Salva pro Ano Novo →</div>
  </div>
</div>"""
    return page(body, W, H, CSS)

def item(n, ic, title, why, who, cats):
    chips = "".join(f'<span class="chip2">{c}</span>' for c in cats)
    body = f"""<div class="c light grain">
  {top(n)}
  <div class="hang" style="left:110px;right:110px;top:130px;height:1110px;overflow:hidden">
    <div class="band" style="height:250px;padding:110px 60px 0 60px">
      <div class="lbl" style="font-size:30px">Item {n-1}/5 · antes de sair</div>
      <div class="box">{icon("check", 56, OR, 3.4)}</div>
    </div>
    <div class="hole" style="top:34px;width:96px;height:96px;background:{GE};box-shadow:inset 0 4px 0 rgba(0,0,0,.08)"></div>
    <div style="padding:56px 60px 0 60px">
      <div style="display:flex;gap:26px;align-items:flex-start">
        <div style="flex:none;width:104px;height:104px;border-radius:26px;background:#FDEBDD;display:flex;align-items:center;justify-content:center">{icon(ic, 66, OR, 2.1)}</div>
        <div class="h" style="font-size:68px;line-height:1.06">{title}</div>
      </div>
      <div class="tx" style="margin-top:38px;font-size:40px">{why}</div>
      <div style="margin-top:48px;height:4px;background:repeating-linear-gradient(90deg,#D5DAE0 0 18px,transparent 18px 32px)"></div>
      <div class="lbl" style="margin-top:30px;font-size:24px;color:{OR}">Se der problema, chama quem faz bem</div>
      <div class="tx" style="margin-top:10px;font-size:37px;color:{CI}">{who}</div>
      <div style="margin-top:26px">{chips}</div>
    </div>
  </div>
  {foot()}
</div>"""
    return page(body, W, H, CSS)

def step(n, t):
    return (f'<div style="display:flex;gap:22px;align-items:center;margin:16px 0">'
            f'<span style="flex:none;width:62px;height:62px;border-radius:50%;background:{OR};color:#fff;font-family:PJS;font-weight:800;font-size:32px;display:flex;align-items:center;justify-content:center">{n}</span>'
            f'<span style="font-size:35px;line-height:1.3;color:#fff">{t}</span></div>')

def cta():
    body = f"""<div class="c dark grain">
  {top(7, dark=True)}
  <div style="position:absolute;left:70px;right:70px;top:150px">
    <div class="lbl" style="font-size:26px;color:{OR}">Achou um item que não passou?</div>
    <div class="h" style="font-size:78px;color:#fff;margin-top:14px">Resolve antes de sair.<br>Ou logo na <span class="o">volta.</span></div>
    <div style="margin-top:34px">
      {step(1, "Publica o pedido no TRAMPIN: o que precisa, cidade e bairro.")}
      {step(2, "Recebe propostas com mão de obra, materiais e prazo.")}
      {step(3, "Conversa pelo chat e escolhe pela nota de quem já contratou.")}
    </div>
    <div style="margin-top:26px;background:rgba(255,255,255,.08);border-radius:22px;padding:26px 32px;font-size:33px;line-height:1.38;color:rgba(255,255,255,.9)">
      <b style="color:#fff">Profissional?</b> Janeiro começa com casa pedindo conserto. Perfil grátis, botão "disponível" ligado e os pedidos da sua cidade.</div>
    <div style="margin-top:30px;display:flex;gap:20px;align-items:center">
      <span style="background:{OR};color:#fff;font-family:PJS;font-weight:800;font-size:40px;border-radius:999px;padding:14px 34px">Grátis</span>
      <span style="font-size:30px;color:rgba(255,255,255,.75);line-height:1.3">pra quem contrata e pra quem trabalha<br>11 cidades de Mato Grosso</span>
    </div>
    <div class="h" style="margin-top:44px;font-size:48px;color:#fff">Feliz Natal, com a casa <span class="o">em dia.</span></div>
  </div>
  {foot(dark=True)}
</div>"""
    return page(body, W, H, CSS)

P = [
 ("drop", "Fecha o registro geral da água.",
  "Cano que estoura ou boia que trava com a casa vazia é água correndo por dias, e você só descobre na volta.",
  "Registro emperrado, que não fecha direito ou pingando:", ["Encanador"]),
 ("plug", "Tira da tomada a TV e o pisca-pisca.",
  "Computador e carregador também. Temporal de fim de tarde é comum em MT nesta época, e aparelho fora da tomada não sofre com oscilação.",
  "Tomada esquentando ou disjuntor que cai toda hora:", ["Eletricista"]),
 ("cloud", "Limpa ralo do quintal e calha.",
  "Folha acumulada entope rápido. Com chuva forte e ninguém em casa, a água sobe pela área e procura caminho pela parede.",
  "Ralo que volta água, calha furada ou parede com mancha de umidade:", ["Encanador", "Pedreiro"]),
 ("bolt", "Geladeira da ceia: tomada só dela.",
  "Ela fica ligada enquanto você viaja. Nada de benjamim ou extensão dividida com micro-ondas e air fryer.",
  "Tomada frouxa, plugue esquentando ou extensão derretida:", ["Eletricista"]),
 ("house", "Porta e janela fechando direito.",
  "Porta que só tranca no tranco e janela que não veda deixam a chuva de vento entrar, e a casa fica menos protegida.",
  "Dobradiça caída, batente empenado ou porta que arrasta no chão:", ["Carpinteiro"]),
]
items = [("saida_ig_1.png", capa(), W, H)]
for i, (ic, t, w, who, cats) in enumerate(P, 2):
    items.append((f"saida_ig_{i}.png", item(i, ic, t, w, who, cats), W, H))
items.append(("saida_ig_7.png", cta(), W, H))
render_pngs(items, OUT)
print("ok", OUT)
