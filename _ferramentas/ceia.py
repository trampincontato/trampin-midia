"""TikTok 09/12/2026 — formato "história de sobrevivência em 2ª pessoa, animada, em partes" (trend de dez/2026, sem pessoa na câmera),
puxado pra casa em Mato Grosso antes da ceia de Natal. Estética de jogo (HUD com dia e barra da casa). Só a estrutura da trend."""
from video import *

RED = "#E5484D"

def choice(letter, txt, picked):
    if picked:
        st = f"background:{OR};color:#fff;border:5px solid {OR}"
    else:
        st = "background:transparent;color:rgba(255,255,255,.4);border:5px solid rgba(255,255,255,.22)"
    return (f'<div style="display:flex;align-items:center;gap:26px;border-radius:28px;padding:26px 30px;margin-top:24px;{st}">'
            f'<span class="h" style="flex:none;width:80px;height:80px;border-radius:20px;background:rgba(0,0,0,.18);display:flex;align-items:center;justify-content:center;font-size:48px">{letter}</span>'
            f'<span class="h" style="font-size:58px">{txt}</span></div>')

def hud_html(day, life):
    col = OR if life > 45 else RED
    return (f'<div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:70px">'
            f'<div style="font-family:PJS;font-weight:800;font-size:46px;color:#fff;background:rgba(255,255,255,.1);border-radius:18px;padding:14px 26px">'
            f'DIA <span style="color:{OR}">{day}</span><span style="color:rgba(255,255,255,.45)">/15</span></div>'
            f'<div style="display:flex;align-items:center;gap:16px">{icon("house",50,"#fff",2.2)}'
            f'<div style="width:280px;height:34px;border-radius:12px;background:rgba(255,255,255,.12);border:4px solid rgba(255,255,255,.35);overflow:hidden">'
            f'<div style="width:{life}%;height:100%;background:{col}"></div></div></div></div>')

def stage(a, b, day, life, ic, lines, opt_a, opt_b, life_after):
    icn = f'<div style="display:flex;align-items:center;gap:30px;margin-bottom:40px">{icon(ic,120,OR,1.8)}</div>'
    lbl0 = f'<div class="h" style="font-size:40px;color:{OR};letter-spacing:.06em;margin-top:44px;visibility:hidden">VOCÊ ESCOLHEU:</div>'
    opts0 = f'{lbl0}<div>{choice("A", opt_a, False)}{choice("B", opt_b, False)}</div>'
    lbl = f'<div class="h" style="font-size:40px;color:{OR};letter-spacing:.06em;margin-top:44px">VOCÊ ESCOLHEU:</div>'
    opts1 = f'<div>{choice("A", opt_a, True)}{choice("B", opt_b, False)}</div>'
    over = (f'<div style="position:absolute;inset:0;background:#252A31;display:flex;flex-direction:column;justify-content:center;'
            f'padding:{PADT}px {PADR}px {PADB}px {PADL}px">{hud_html(day, life_after)}{icn}{h(lines, 104, "#fff")}{lbl}{opts1}</div>')
    return sc("dark", a, b,
              el(hud_html(day, life), a, "fade"),
              el(icn, a + .05, "pop"),
              el(h(lines, 104, "#fff"), a + .15),
              el(opts0, a + .7, "up"),
              el(over, a + 1.6, "fade", "position:absolute;inset:0"))

def step(n, t1, t2, t):
    return el(f'<div style="display:flex;align-items:center;gap:30px;background:#fff;border-radius:30px;padding:28px 32px;margin-top:24px;box-shadow:0 10px 30px rgba(37,42,49,.08)">'
              f'<span class="h" style="flex:none;width:96px;height:96px;border-radius:50%;background:{OR};color:#fff;display:flex;align-items:center;justify-content:center;font-size:54px">{n}</span>'
              f'<div><div class="h" style="font-size:52px">{t1}</div><div style="font-size:32px;color:{CI};font-weight:600;margin-top:6px">{t2}</div></div></div>', t, "left")

def build():
    D = 21.5
    s = [
        sc("dark", 0, 3.0,
           el(f'<div style="display:inline-flex;align-items:center;gap:14px;background:{OR};color:#fff;border-radius:999px;padding:16px 32px;'
              f'font-family:PJS;font-weight:800;font-size:38px">{icon("house",44,"#fff",2.4)} SOBREVIVÊNCIA · PARTE 1</div>', -1, "fade",
              "align-self:flex-start;margin-bottom:60px"),
           el(h(["Faltam 15 dias", 'pra <span class="o">ceia de Natal.</span>'], 112, "#fff"), -1, "fade"),
           el(h(["A família toda", "confirmou na", "sua casa."], 84, "rgba(255,255,255,.85)", 46), -1, "fade"),
           el(f'<div style="font-size:42px;color:{OR};margin-top:50px;font-weight:700">Você tem 3 escolhas. Boa sorte.</div>', 1.0)),
        stage(3.0, 6.0, 1, 82, "drop", ["Temporal em", "Mato Grosso.", 'Pinga <span class="o">na sala.</span>'],
              "Balde e fé", "Chamar um pedreiro", 70),
        stage(6.0, 9.0, 6, 58, "bolt", ["Liga o", "pisca&#8209;pisca e o", 'disjuntor <span class="o">cai.</span>'],
              "Desligar o pisca-pisca", "Chamar um eletricista", 46),
        stage(9.0, 12.0, 11, 34, "crack", ["A mancha da goteira", 'tá lá na <span class="o">parede.</span>'],
              "Pôr a árvore na frente", "Chamar um pintor", 22),
        sc("dark", 12.0, 14.4,
           el(hud_html(15, 12), 12.0, "fade"),
           el(h(["A família", "chegou."], 128, "#fff"), 12.05, "pop"),
           el(h(['Você sobreviveu.', 'A casa, <span class="o">nem tanto.</span>'], 76, "rgba(255,255,255,.85)", 40), 12.7)),
        sc("light", 14.4, 18.4,
           el(f'<div class="h" style="font-size:40px;color:{OR};letter-spacing:.06em;margin-bottom:14px">JOGAR DE NOVO</div>', 14.4, "fade"),
           el(h(["Dessa vez,", 'escolhe o <span class="o">B</span> no dia 1:'], 88), 14.45),
           step(1, "Publica o pedido", "Pedreiro, eletricista ou pintor", 15.0),
           step(2, "Recebe propostas", "Mão de obra, materiais e prazo", 15.5),
           step(3, "Escolhe pelo chat", "E vê a nota de quem já contratou", 16.0)),
        sc("orange", 18.4, D + 1,
           el(logo(64, mono="#fff"), 18.45, "pop", "margin-bottom:56px"),
           el(h(["Quem faz bem,", "aparece."], 116, "#fff"), 18.6),
           el(f'<div style="font-size:40px;color:#fff;margin-top:34px;font-weight:600">{icon("pin",40,"#fff",2.4)} 11 cidades de Mato Grosso</div>', 19.0),
           el('<div style="display:inline-block;margin-top:44px;background:#252A31;color:#fff;border-radius:26px;padding:26px 38px;font-family:PJS;font-weight:800;font-size:52px">Grátis · link na bio</div>', 19.3, "up")),
    ]
    return D, s

if __name__ == "__main__":
    (ROOT / "out").mkdir(exist_ok=True)
    render("ceia", build, 112)
