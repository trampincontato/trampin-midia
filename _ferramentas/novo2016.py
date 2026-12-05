"""TikTok 06/12/2026 — trend '2026 é o novo 2016' (nostalgia) aplicada a como se acha profissional. Só a estrutura da trend."""
from video import *

def chip(txt, bg=OR, col="#fff", ic=None, fs=38):
    i = icon(ic, fs + 6, col, 2.4) if ic else ""
    return (f'<div style="display:inline-flex;align-items:center;gap:14px;background:{bg};color:{col};border-radius:999px;'
            f'padding:16px 32px;font-family:PJS;font-weight:800;font-size:{fs}px">{i}{txt}</div>')

def polaroid(ic, caption, rot):
    inner = (f'<div style="position:relative;width:640px;height:520px;border-radius:6px;overflow:hidden;'
             f'background:linear-gradient(150deg,#FFB36B 0%,#FF7A59 45%,#E8508A 100%);display:flex;align-items:center;justify-content:center">'
             f'<div style="position:absolute;inset:0;background:radial-gradient(circle at 50% 45%,rgba(255,255,255,.35),rgba(0,0,0,.35) 95%)"></div>'
             f'<div style="position:relative">{icon(ic,260,"#fff",1.5)}</div>'
             f'<div style="position:absolute;right:22px;bottom:16px;font-family:monospace;font-weight:700;font-size:40px;color:#FFB020;'
             f'text-shadow:0 0 8px rgba(255,140,0,.9)">\'16 12 06</div></div>')
    return (f'<div style="align-self:center;background:#fff;padding:30px 30px 0;border-radius:10px;box-shadow:0 30px 70px rgba(0,0,0,.45);'
            f'transform:rotate({rot}deg)">{inner}'
            f'<div style="width:640px;padding:30px 10px 40px;font-family:PJS;font-weight:800;font-size:50px;line-height:1.1;color:{GR};letter-spacing:-.02em">{caption}</div></div>')

def sticker(txt):
    return (f'<div style="display:inline-block;background:{OR};color:#fff;border:6px solid #fff;border-radius:22px;padding:18px 30px;'
            f'font-family:PJS;font-weight:800;font-size:50px;transform:rotate(-4deg);box-shadow:0 14px 30px rgba(0,0,0,.35)">{txt}</div>')

def memory(a, b, ic, cap, stk, rot):
    return sc("dark", a, b,
              el(f'<div style="font-family:PJS;font-weight:800;font-size:44px;color:#C9CED6;letter-spacing:.08em;margin-bottom:34px">2016</div>', a, "fade"),
              el(polaroid(ic, cap, rot), a + .05, "pop"),
              el(f'<div style="margin-top:-6px;align-self:flex-end;margin-right:10px;position:relative;z-index:2">{sticker(stk)}</div>', a + 1.25, "pop"))

def row(ic, title, sub, t):
    return el(f'<div style="display:flex;align-items:center;gap:30px;background:#fff;border-radius:30px;padding:30px 34px;margin-bottom:26px;box-shadow:0 10px 30px rgba(37,42,49,.08)">'
              f'<div style="flex:none;width:120px;height:120px;border-radius:30px;background:{OR};display:flex;align-items:center;justify-content:center">{icon(ic,74,"#fff",2)}</div>'
              f'<div><div class="h" style="font-size:52px">{title}</div><div style="font-size:34px;color:{CI};margin-top:8px;font-weight:600">{sub}</div></div></div>', t, "left")

def build():
    D = 18
    s = [
        sc("dark", 0, 2.8,
           el(chip("2026 É O NOVO 2016", ic="camera"), 0, "pop", "align-self:flex-start;margin-bottom:64px"),
           el(h(["Até na hora", "de achar", '<span class="o">pedreiro.</span>'], 140, "#fff"), .2),
           el('<div style="font-size:46px;color:#C9CED6;margin-top:44px;font-weight:600">Bora relembrar?</div>', 1.1)),
        memory(2.8, 5.4, "phone", "O telefone do pedreiro num papelzinho na geladeira", "2026: ainda tá lá", -3),
        memory(5.4, 8.0, "chat", "“Alguém conhece um eletricista?” no grupo da família", "2026: só figurinha", 2.5),
        memory(8.0, 10.6, "clock", "“Amanhã eu passo aí pra ver.”", "2026: ainda esperando", -2),
        sc("dark", 10.6, 13.0,
           el(h(["Tem trend", "que vale voltar."], 128, "#fff"), 10.65),
           el(h(['Essa, <span class="o">não.</span>'], 150, None, 40), 11.5, "pop")),
        sc("light", 13.0, 15.8,
           el(h(['Em <span class="o">2026</span> é assim:'], 96, None), 13.0, "up", "margin-bottom:50px"),
           row("doc", "Publica o pedido", "Serviço, cidade e bairro", 13.3),
           row("chat", "Recebe propostas", "Mão de obra, materiais e prazo", 13.7),
           row("star", "Escolhe e combina", "Chat do pedido e nota de quem já contratou", 14.1)),
        sc("orange", 15.8, D + 1,
           el(logo(64, mono="#fff"), 15.85, "pop", "margin-bottom:56px"),
           el(h(["Deixa 2016", "no álbum de fotos."], 104, "#fff"), 16.0),
           el(f'<div style="font-size:40px;color:#fff;margin-top:34px;font-weight:600">{icon("pin",40,"#fff",2.4)} 11 cidades de Mato Grosso</div>', 16.4),
           el('<div style="display:inline-block;margin-top:44px;background:#252A31;color:#fff;border-radius:26px;padding:26px 38px;font-family:PJS;font-weight:800;font-size:52px">Grátis · link na bio</div>', 16.7, "up")),
    ]
    return D, s

if __name__ == "__main__":
    (ROOT / "out").mkdir(exist_ok=True)
    render("novo2016", build, 102)
