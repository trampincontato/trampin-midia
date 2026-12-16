"""Estático IG 17/12/2026 — trend "I feel like I haven't done much this year" (um momento por mês) em formato de calendário:
o ano de um profissional em 12 trampos. Exemplos ilustrativos, falados em 2ª pessoa."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import page, render_pngs, logo, symbol, OR, OR2, GR, CI, GE, BR
from arvore import IC

W, H = 1080, 1350
OUT = sys.argv[1] if len(sys.argv) > 1 else "out_ano12"

MESES = [
 ("JAN", "Encanador", "Ralo que voltava água, resolvido"),
 ("FEV", "Pedreiro", "Reboco refeito na parede úmida"),
 ("MAR", "Eletricista", "Disjuntor parou de cair no temporal"),
 ("ABR", "Pintor", "Fachada pintada na trégua da chuva"),
 ("MAI", "Gesseiro", "Forro novo na sala da família"),
 ("JUN", "Carpinteiro", "Madeiramento do telhado no seco"),
 ("JUL", "Servente", "Massa virada no sol de julho"),
 ("AGO", "Pedreiro", "Muro do quintal no prumo"),
 ("SET", "Eletricista", "Ventilador no lugar antes do calorão"),
 ("OUT", "Encanador", "Caixa d'água sem vazamento"),
 ("NOV", "Pintor", "Quarto pintado pra visita de fim de ano"),
 ("DEZ", "Gesseiro", "Sanca pronta antes da ceia"),
]

CSS = """
.top{position:absolute;left:72px;right:72px;top:56px;display:flex;justify-content:space-between;align-items:center}
.quote{position:absolute;left:72px;right:72px;top:150px}
.quote .q{font-family:'PJS';font-weight:800;font-size:64px;letter-spacing:-.035em;line-height:1.03;color:#252A31}
.quote .s{margin-top:16px;font-family:'PJS';font-weight:700;font-size:34px;color:#737B86;letter-spacing:-.01em}
.grid{position:absolute;left:60px;right:60px;top:390px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.cell{background:#fff;border-radius:22px;height:178px;padding:18px 20px 16px;display:flex;flex-direction:column;
 box-shadow:0 4px 0 rgba(37,42,49,.06),0 10px 24px rgba(37,42,49,.06);position:relative}
.cell .hd{display:flex;align-items:center;justify-content:space-between}
.cell .m{font-family:'PJS';font-weight:800;font-size:30px;color:#F47B20;letter-spacing:.02em}
.cell .ic{width:44px;height:44px;border-radius:50%;background:#FDEBDD;display:flex;align-items:center;justify-content:center}
.cell .cat{font-family:'PJS';font-weight:700;font-size:19px;color:#737B86;text-transform:uppercase;letter-spacing:.06em;margin-top:4px}
.cell .t{font-family:'PJS';font-weight:800;font-size:25px;line-height:1.12;color:#252A31;letter-spacing:-.015em;margin-top:6px}
.cell.last{background:#252A31}
.cell.last .t{color:#fff}
.cell.last .cat{color:#B9C0C9}
.cell.last .ic{background:rgba(244,123,32,.22)}
.ok{position:absolute;right:16px;bottom:14px;width:30px;height:30px;border-radius:50%;background:#2E9E5B;display:flex;align-items:center;justify-content:center}
.band{position:absolute;left:0;right:0;bottom:0;height:178px;background:#F47B20;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 72px}
.band .b1{font-family:'PJS';font-weight:800;font-size:52px;letter-spacing:-.03em;line-height:1.02}
.band .b2{font-family:'PJS';font-weight:700;font-size:26px;margin-top:10px;opacity:.95}
.band .r{text-align:right;font-family:'PJS';font-weight:800;font-size:30px;line-height:1.25}
"""

def ic(name, color=OR):
    return (f'<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="2.3" '
            f'stroke-linecap="round" stroke-linejoin="round">{IC[name]}</svg>')

def cell(m, cat, t, last=False):
    ok = ('<div class="ok"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3.4" '
          'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7"/></svg></div>')
    return (f'<div class="cell{" last" if last else ""}"><div class="hd"><span class="m">{m}</span><span class="ic">{ic(cat)}</span></div>'
            f'<div class="cat">{cat}</div><div class="t">{t}</div>{ok}</div>')

def build():
    top = (f'<div class="top">{logo(34)}<span style="font-family:PJS;font-weight:700;font-size:26px;color:{CI}">'
           f'Retrospectiva de quem trabalha</span></div>')
    quote = ('<div class="quote"><div class="q">“Sinto que não fiz<br>nada esse <span class="o">ano.</span>”</div>'
             '<div class="s">Profissional, olha de novo:</div></div>')
    cells = "".join(cell(m, c, t, i == 11) for i, (m, c, t) in enumerate(MESES))
    grid = f'<div class="grid">{cells}</div>'
    band = ('<div class="band"><div><div class="b1">Você fez. Só faltou<br>aparecer.</div></div>'
            f'<div class="r">Perfil grátis<br>trampin.com.br</div></div>')
    body = f'<div class="c" style="background:{GE}">{top}{quote}{grid}{band}</div>'
    return page(body, W, H, CSS)

if __name__ == "__main__":
    render_pngs([("ano12_ig.png", build(), W, H)], OUT)
    print("ok", OUT)
