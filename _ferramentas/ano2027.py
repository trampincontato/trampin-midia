"""Carrossel de fotos TikTok 02/12/2026 — meme "2026 vai ser meu ano" (eu em janeiro x eu em dezembro)
-> profissional: 5 coisas pra fazer ainda em dezembro e 2027 começar diferente (perfil no TRAMPIN)."""
import sys, pathlib, re
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import page, render_pngs, logo, symbol, icon, OR, OR2, GR, CI, GE, BR

W, H = 1080, 1920
OUT = sys.argv[1] if len(sys.argv) > 1 else "out_ano2027"
TOT = 7
PAD = "padding:200px 160px 420px 90px"

CSS = """
.paper{background:#F3F5F7}
.night{background:radial-gradient(120% 80% at 80% 0%,#3a3f47 0%,#252A31 45%,#171a1f 100%);color:#fff}
.foot{position:absolute;left:90px;right:160px;bottom:400px;display:flex;justify-content:space-between;align-items:center}
.pg{font-family:'PJS';font-weight:700;font-size:30px}
.body{font-size:48px;line-height:1.36;font-weight:500}
.label{font-family:'PJS';font-weight:800;font-size:32px;letter-spacing:.08em;text-transform:uppercase;color:#F47B20}
.cal{background:#fff;border-radius:34px;box-shadow:0 18px 50px rgba(37,42,49,.14);overflow:hidden}
.calh{font-family:'PJS';font-weight:800;color:#fff;font-size:40px;letter-spacing:.1em;padding:22px 40px;display:flex;justify-content:space-between;align-items:center}
.calb{padding:34px 40px 40px}
.quote{font-family:'PJS';font-weight:800;font-size:64px;letter-spacing:-.035em;line-height:1.05;color:#252A31}
.rings{display:flex;gap:26px}
.rings i{display:block;width:16px;height:16px;border-radius:50%;background:rgba(255,255,255,.75)}
.stamp{font-family:'PJS';font-weight:800;font-size:104px;line-height:.85;color:#F47B20;letter-spacing:-.06em}
.ex{background:#fff;border-radius:28px;padding:34px 38px;font-size:42px;line-height:1.4;color:#3a414b;border-left:12px solid #F47B20}
.tag{display:inline-block;background:#252A31;color:#fff;border-radius:999px;padding:10px 26px;font-family:'PJS';font-weight:700;font-size:30px;margin:0 12px 14px 0}
.pn{margin-left:-.06em}
"""

def foot(n, dark=False):
    c = "rgba(255,255,255,.6)" if dark else CI
    arrow = " →" if n < TOT else ""
    return f'<div class="foot">{logo(36, dark=dark)}<span class="pg" style="color:{c}">{n}/{TOT}{arrow}</span></div>'

def cal(mes, cor, inner, rot=0):
    return f"""<div class="cal" style="transform:rotate({rot}deg)">
  <div class="calh" style="background:{cor}"><span>{mes}</span><span class="rings"><i></i><i></i><i></i></span></div>
  <div class="calb">{inner}</div></div>"""

def s1():
    jan = cal("JANEIRO 2026", OR, '<div class="quote">“2026 vai ser<br>o meu ano”</div>', -2)
    dez = cal("DEZEMBRO 2026", GR,
              '<div class="quote" style="font-size:56px">Celular em silêncio.<br><span style="color:#737B86">Cliente só por indicação.</span></div>', 1.5)
    return f"""<div class="c paper" style="{PAD};justify-content:center">
  <div class="label">Profissional de obra em MT</div>
  <div style="margin-top:46px">{jan}</div>
  <div style="margin-top:44px">{dez}</div>
  <div class="h" style="font-size:78px;margin-top:70px">Ainda dá tempo de<br><span class="o">2027 ser diferente.</span></div>
  <div class="body" style="font-size:40px;margin-top:22px;color:#3a414b">5 coisas pra fazer ainda em dezembro →</div>
  {foot(1)}
</div>"""

def tip(n, title, body, ic, extra="", dark=False):
    tc = "#fff" if dark else GR
    bc = "rgba(255,255,255,.85)" if dark else "#3a414b"
    return f"""<div class="c {'night' if dark else 'paper'}" style="{PAD};justify-content:center">
  <div style="display:flex;align-items:center;gap:36px;margin-bottom:50px">
    <div class="stamp">{n}</div>
    <div style="width:4px;height:90px;background:{OR};opacity:.4;border-radius:2px"></div>
    <div class="label" style="font-size:30px;color:{CI if not dark else 'rgba(255,255,255,.6)'}">Dezembro<br>checklist</div>
  </div>
  <div style="position:absolute;right:110px;top:260px;opacity:.10">{icon(ic, 420, OR, 1.4)}</div>
  <div class="h" style="font-size:104px;color:{tc};position:relative">{title}</div>
  <div class="body" style="margin-top:46px;color:{bc};font-size:50px;position:relative">{body}</div>
  {extra}
  {foot(int(n)+1, dark)}
</div>"""

cats = "".join(f'<span class="tag">{c}</span>' for c in
               ["Pedreiro", "Servente", "Eletricista", "Encanador", "Pintor", "Gesseiro", "Carpinteiro"])

slides = [
    s1(),
    tip("1", "Crie seu perfil<br><span class=\"o\">grátis.</span>",
        "No TRAMPIN: escolha suas especialidades e a sua cidade. Leva poucos minutos e não custa nada.", "users",
        f'<div style="margin-top:46px">{cats}</div>'),
    tip("2", "Escolha 5 fotos<br>do seu <span class=\"o\">capricho.</span>",
        "Tá tudo aí no celular: aquele reboco no prumo, a pintura sem mancha, o quadro elétrico organizado. Vira o seu portfólio.",
        "camera"),
    tip("3", "Uma bio que diz<br>o que você <span class=\"o\">resolve.</span>",
        "Curta e direta. Exemplo:", "chat",
        '<div class="ex" style="margin-top:34px">“Eletricista em Sorriso. Padrão, quadro e tomadas. Chego no horário combinado.”</div>'),
    tip("4", "Deixa o<br><span class=\"o\">“disponível”</span><br>ligado.",
        "Quem procura profissional no app pode filtrar por quem está disponível agora. Dezembro é quando a casa entra na lista de todo mundo.",
        "check"),
    tip("5", "Proposta<br><span class=\"o\">completa.</span>",
        "Mão de obra, materiais e prazo, tudo claro. Serviço concluído, o cliente avalia com estrelas, e a sua nota aparece no perfil.",
        "star", dark=True),
]

def s7():
    cities = ("Cuiabá · Várzea Grande · Rondonópolis · Sinop · Tangará da Serra · Sorriso · Nova Mutum · "
              "Lucas do Rio Verde · Primavera do Leste · Barra do Garças · Cáceres")
    return f"""<div class="c night" style="{PAD}">
  <div style="margin-top:40px">{symbol(120)}</div>
  <div class="h" style="font-size:92px;margin-top:50px">2027 vai ser<br>o seu ano.<br><span class="o">Começa em<br>dezembro.</span></div>
  <div class="body" style="margin-top:46px;color:rgba(255,255,255,.85);font-size:44px">Crie seu perfil no TRAMPIN e veja os pedidos abertos de clientes da sua cidade.</div>
  <div class="h" style="margin-top:34px;font-size:56px;color:#fff">Grátis. Sem taxa, sem comissão.</div>
  <div style="margin-top:34px;font-size:29px;line-height:1.5;color:rgba(255,255,255,.6);font-weight:600">{cities}</div>
  <div style="position:absolute;left:90px;right:160px;bottom:400px;display:flex;justify-content:space-between;align-items:center">
    <div style="background:{OR};color:#fff;border-radius:999px;padding:24px 40px;font-family:'PJS';font-weight:800;font-size:42px">trampin.com.br</div>
    <div class="h" style="font-size:34px;text-align:right;line-height:1.2;letter-spacing:-.02em">Quem faz bem,<br><span class="o">aparece.</span></div>
  </div>
</div>"""

slides.append(s7())

def fixp(h):
    return re.sub(r"(?<=[A-Za-zÀ-ú>])([.?!,])(?=\s|<|$)", r'<span class="pn">\1</span>', h)

if __name__ == "__main__":
    render_pngs([(f"ano2027_tt_{i+1}.png", page(fixp(s), W, H, CSS), W, H) for i, s in enumerate(slides)], OUT)
    from PIL import Image
    for i in range(len(slides)):
        p = pathlib.Path(OUT) / f"ano2027_tt_{i+1}.png"
        Image.open(p).convert("RGB").save(p.with_suffix(".jpg"), "JPEG", quality=92)
    print("ok", OUT)
