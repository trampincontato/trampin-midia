"""Carrossel IG 01/12/2026 — comparativo "pedido A × pedido B": como escrever um pedido que recebe proposta boa."""
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import page, render_pngs, logo, icon, OR, OR2, GR, CI, GE, BR

W, H = 1080, 1350
OUT = sys.argv[1] if len(sys.argv) > 1 else "out_pedido"
TOT = 7
RED = "#C8412B"
GRN = "#1F8A5B"

CSS = """
.foot{position:absolute;left:80px;right:80px;bottom:60px;display:flex;justify-content:space-between;align-items:center}
.pg{font-family:'PJS';font-weight:700;font-size:28px}
.label{font-family:'PJS';font-weight:800;font-size:30px;letter-spacing:.08em;text-transform:uppercase;color:#F47B20}
.body{font-size:42px;line-height:1.38;font-weight:500}
.card{background:#fff;border-radius:36px;box-shadow:0 18px 50px rgba(37,42,49,.13);padding:44px 48px;position:relative}
.card .bar{display:flex;align-items:center;gap:14px;font-family:'PJS';font-weight:700;font-size:26px;color:#737B86;letter-spacing:.02em;text-transform:uppercase}
.card .tt{font-family:'PJS';font-weight:800;font-size:50px;letter-spacing:-.03em;line-height:1.1;margin-top:22px}
.card .ds{font-size:34px;line-height:1.42;color:#3a414b;margin-top:18px}
.meta{display:flex;flex-wrap:wrap;gap:14px;margin-top:28px}
.meta span{font-family:'PJS';font-weight:700;font-size:26px;background:#F3F5F7;color:#252A31;border-radius:999px;padding:.4em .9em}
.stamp{position:absolute;top:-34px;right:40px;width:92px;height:92px;border-radius:50%;display:flex;align-items:center;justify-content:center;
 font-family:'PJS';font-weight:800;font-size:52px;color:#fff}
.note{display:flex;align-items:flex-start;gap:22px;font-size:38px;line-height:1.3;font-weight:600}
.ic{flex:none;width:54px;height:54px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-family:'PJS';font-weight:800;color:#fff;font-size:34px;margin-top:-2px}
.num{flex:none;width:78px;height:78px;border-radius:22px;background:#F47B20;color:#fff;display:flex;align-items:center;justify-content:center;font-family:'PJS';font-weight:800;font-size:44px}
.row{display:flex;align-items:center;gap:30px}
.row .t{font-family:'PJS';font-weight:800;font-size:44px;letter-spacing:-.02em;line-height:1.1}
.row .s{font-size:32px;color:#5b636e;margin-top:6px;line-height:1.3}
.tag{display:inline-flex;align-items:center;font-family:'PJS';font-weight:800;color:#fff;background:#F47B20;border-radius:18px;padding:.3em .7em;letter-spacing:-.02em}
"""

def foot(n, dark=False, mono=None):
    c = "rgba(255,255,255,.6)" if dark else CI
    if mono: c = "rgba(255,255,255,.85)"
    arrow = " →" if n < TOT else ""
    return f'<div class="foot">{logo(34, dark=dark, mono=mono)}<span class="pg" style="color:{c}">{n}/{TOT}{arrow}</span></div>'

def cardA(small=False):
    st = "padding:34px 44px" if small else ""
    return f"""<div class="card" style="{st}">
  <div class="stamp" style="background:{RED}">A</div>
  <div class="bar">{icon("doc", 34, CI, 2)}Pedido · Pedreiro</div>
  <div class="tt">Preciso de pedreiro</div>
  <div class="ds">Urgente. Alguém disponível?</div>
  <div class="meta"><span>📍 Sinop</span></div>
</div>"""

def cardB(small=False):
    st = "padding:34px 44px" if small else ""
    return f"""<div class="card" style="{st}">
  <div class="stamp" style="background:{GRN}">B</div>
  <div class="bar">{icon("doc", 34, CI, 2)}Pedido · Pedreiro</div>
  <div class="tt">{"Reboco de muro, uns 12 metros" if small else "Reboco de muro externo, uns 12 metros"}</div>
  <div class="ds">{"Falta rebocar os dois lados. Já tenho cimento e areia. Visita à tarde." if small else "Muro já levantado, falta rebocar os dois lados. Já tenho cimento e areia. Posso receber visita à tarde. Queria terminar ainda em dezembro."}</div>
  <div class="meta"><span>📍 Sinop</span><span>Bairro: Centro</span></div>
</div>"""

def s1():
    return f"""<div class="c light" style="padding:84px 80px 160px">
  <div style="display:flex;justify-content:space-between;align-items:baseline"><div class="label">Pergunta pra quem é pedreiro</div><div style="font-size:24px;color:{CI};font-weight:600">Exemplos ilustrativos</div></div>
  <div class="h" style="font-size:86px;margin-top:24px">Qual desses pedidos<br>você responde <span class="o">primeiro?</span></div>
  <div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:54px;margin-top:10px">
    {cardA(True)}
    {cardB(True)}
  </div>
  {foot(1)}
</div>"""

def s2():
    notes = ["Quanto de serviço? Um reparo ou uma obra?", "Tem material ou precisa incluir?", "Quando dá pra ir ver?"]
    rows = "".join(f'<div class="note"><span class="ic" style="background:{RED}">?</span><div>{t}</div></div>' for t in notes)
    return f"""<div class="c" style="background:#fff;padding:84px 80px 160px">
  <div class="label" style="color:{RED}">Pedido A</div>
  <div class="h" style="font-size:84px;margin-top:22px">O profissional lê<br>e fica com <span style="color:{RED}">dúvida.</span></div>
  <div style="margin-top:56px">{cardA()}</div>
  <div style="display:flex;flex-direction:column;gap:30px;margin-top:56px">{rows}</div>
  {foot(2)}
</div>"""

def s3():
    notes = ["O que é e o tamanho, mesmo aproximado", "Como está hoje e o material que já tem",
             "Quando pode receber visita e o prazo"]
    rows = "".join(f'<div class="note"><span class="ic" style="background:{GRN}">{icon("check", 30, BR, 3.2)}</span><div>{t}</div></div>' for t in notes)
    return f"""<div class="c" style="background:#fff;padding:84px 80px 160px">
  <div class="label" style="color:{GRN}">Pedido B</div>
  <div class="h" style="font-size:84px;margin-top:22px">Dá pra montar a<br>proposta <span class="o">na hora.</span></div>
  <div style="margin-top:56px">{cardB()}</div>
  <div style="display:flex;flex-direction:column;gap:26px;margin-top:50px">{rows}</div>
  {foot(3)}
</div>"""

def s4():
    its = [("O quê", "o serviço e o tamanho (m², metros, quantos pontos)"),
           ("Como está", "o que já foi feito e o que falta"),
           ("Material", "já tem, falta parte ou é pra incluir"),
           ("Quando", "prazo e horário pra visita"),
           ("Onde", "cidade e bairro")]
    rows = "".join(f'<div class="row"><div class="num">{i}</div><div><div class="t">{a}</div><div class="s">{b}</div></div></div>'
                   for i, (a, b) in enumerate(its, 1))
    return f"""<div class="c light" style="padding:84px 80px 160px;justify-content:center">
  <div class="label">Salva pra usar</div>
  <div class="h" style="font-size:92px;margin-top:22px">O pedido que<br>recebe proposta <span class="o">boa.</span></div>
  <div style="display:flex;flex-direction:column;gap:40px;margin-top:64px">{rows}</div>
  {foot(4)}
</div>"""

def s5():
    return f"""<div class="c dark" style="padding:84px 80px 160px;justify-content:center">
  <div class="label">Por que isso importa</div>
  <div class="h" style="font-size:104px;margin-top:26px">Pedido vago,<br>proposta no <span class="o">chute.</span></div>
  <div class="body" style="margin-top:56px;color:rgba(255,255,255,.86)">No TRAMPIN, cada proposta chega com <b style="color:#fff">mão de obra, materiais e prazo.</b> Quanto mais claro o pedido, mais parecidas ficam as propostas, e mais fácil comparar.</div>
  <div class="body" style="margin-top:36px;color:rgba(255,255,255,.86)">E o que faltar, vocês acertam no chat do pedido.</div>
  {foot(5, True)}
</div>"""

def s6():
    its = ["Perfil com fotos dos serviços que você já fez", "Proposta completa: mão de obra, materiais e prazo",
           "Botão de disponível ligado em dezembro"]
    rows = "".join(f'<div class="note" style="color:#fff"><span class="ic" style="background:{GR}">{icon("check", 30, BR, 3.2)}</span><div>{t}</div></div>' for t in its)
    return f"""<div class="c orange" style="padding:84px 80px 160px;justify-content:center">
  <div class="label" style="color:{GR}">E se você é profissional</div>
  <div class="h" style="font-size:96px;margin-top:26px;color:#fff">Pedido claro é<br>cliente que sabe<br>o que <span style="color:{GR}">quer.</span></div>
  <div style="display:flex;flex-direction:column;gap:30px;margin-top:58px">{rows}</div>
  {foot(6, mono=BR)}
</div>"""

def s7():
    cities = ("Cuiabá · Várzea Grande · Rondonópolis · Sinop · Tangará da Serra · Sorriso · Nova Mutum · "
              "Lucas do Rio Verde · Primavera do Leste · Barra do Garças · Cáceres")
    return f"""<div class="c dark" style="padding:84px 80px 160px;justify-content:center">
  <div class="h" style="font-size:96px">Publique seu<br>pedido <span class="o">grátis.</span></div>
  <div class="body" style="margin-top:44px;color:rgba(255,255,255,.86)">Profissionais da sua cidade mandam propostas. Você conversa no chat e escolhe. Sem taxa, pros dois lados.</div>
  <div style="margin-top:54px"><span class="tag" style="font-size:56px">trampin.com.br</span></div>
  <div style="margin-top:46px;font-size:28px;line-height:1.45;color:rgba(255,255,255,.6);font-weight:600">{cities}</div>
  <div class="h" style="font-size:44px;margin-top:50px">Quem faz bem, <span class="o">aparece.</span></div>
  {foot(7, True)}
</div>"""

if __name__ == "__main__":
    slides = [s1, s2, s3, s4, s5, s6, s7]
    def fixdots(html):
        def rep(m):
            return re.sub(r'\.(?=<|$)', '<span style="margin-left:-.11em">.</span>', m.group(0))
        return re.sub(r'<div class="h"[^>]*>.*?</div>', rep, html, flags=re.S)
    items = [(f"pedido_ig_{i}.png", page(fixdots(f()), W, H, CSS), W, H) for i, f in enumerate(slides, 1)]
    render_pngs(items, OUT)
    print(len(items), "ok")
