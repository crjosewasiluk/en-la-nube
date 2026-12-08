"""Genera las placas (carrusel, reel, historias) de redes/contenido.py.

Uso:  python3 redes/generar.py   (luego node redes/capturar.js y python3 redes/videos.py)
Escribe HTML en redes/_html/ y la lista de capturas en redes/_html/lista.json.
"""
import html
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
from contenido import PUBLICACIONES, HISTORIAS_FECHAS  # noqa: E402

TINTA, DORADO, CREMA, OSCURO = "#080C15", "#B8955A", "#F5F0E6", "#141821"
# Color por autor, tomado de sus medallas: Lorena azul (LY), José verde (JW).
FONDO = {"lorena": "#0C1A30", "jose": "#10291D", "ambos": TINTA}
AUTORES = {
    "lorena": ("Esc. Lorena Yasinsky", "Notarial", "WhatsApp 098 376 873"),
    "jose": ("Cr. José Wasiluk", "Contable y fiscal", "WhatsApp 095 218 191"),
    "ambos": ("Lorena Yasinsky & José Wasiluk", "Notarial · Contable", "098 376 873 · 095 218 191"),
}

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{{W}}px;height:{{H}}px;overflow:hidden;font-family:Inter,sans-serif}}
.f{{position:absolute;inset:0;display:flex;flex-direction:column;padding:{{P}}}}
.osc{{background:{TINTA};color:#fff}} .cla{{background:{CREMA};color:{OSCURO}}}
.marca{{font:600 26px Inter;letter-spacing:6px;color:{DORADO};text-transform:uppercase}}
.marca b{{font-family:Caladea,serif;font-size:30px;letter-spacing:4px}}
.regla{{width:120px;height:4px;background:{DORADO};margin:28px 0}}
.tit{{font-family:Caladea,serif;font-weight:700;line-height:1.05}}
.sub{{font-family:Caladea,serif;font-style:italic;color:{DORADO};line-height:1.15}}
.num{{font-family:Caladea,serif;font-weight:700;color:{DORADO};line-height:1}}
.cuerpo{{font-weight:400;line-height:1.4}}
.pie{{display:flex;justify-content:space-between;align-items:flex-end;font-size:26px;letter-spacing:1px}}
.pill{{border:2px solid {DORADO};border-radius:999px;padding:14px 28px;font-weight:600;font-size:28px}}
.cla .pie{{color:#6b6458}} .osc .pie{{color:#c9c3b6}}
.esq{{position:absolute;right:0;top:0;width:260px;height:260px;border-left:3px solid {DORADO};border-bottom:3px solid {DORADO};opacity:.35;transform:translate(130px,-130px) rotate(45deg)}}
"""


def esc(t):
    return html.escape(t)


def pagina(w, h, pad, cuerpo):
    css = CSS.replace("{W}", str(w)).replace("{H}", str(h)).replace("{P}", pad)
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{cuerpo}</body></html>"


def marca():
    return "<div class='marca'>Wasiluk Yasinsky <b>&amp;</b> Asociados</div>"


# ---------------------------------------------------------------- formatos
def portada(pub, w, h, vertical):
    nombre, area, _ = AUTORES[pub["autor"]]
    t, s = pub["portada"]
    tt = 116 if vertical else 96
    pad = "220px 90px 300px" if vertical else "90px 90px"
    pista = "" if vertical else "<span>Deslizá →</span>"
    return pagina(w, h, pad, f"""
<div class='f osc' style='padding:{pad};background:{FONDO[pub["autor"]]}'><div class='esq'></div>
 {marca()}<div class='regla'></div>
 <div style='flex:1;display:flex;flex-direction:column;justify-content:center'>
  <div class='tit' style='font-size:{tt}px'>{esc(t)}</div>
  <div class='sub' style='font-size:{int(tt*0.52)}px;margin-top:36px'>{esc(s)}</div>
 </div>
 <div class='pie'><span class='pill'>{esc(nombre)} · {esc(area)}</span>{pista}</div>
</div>""")


def placa(pub, i, total, titulo, texto, w, h, vertical):
    pad = "220px 90px 320px" if vertical else "90px 90px"
    return pagina(w, h, pad, f"""
<div class='f cla' style='padding:{pad};border-left:18px solid {FONDO[pub["autor"]]}'>
 {marca()}<div class='regla'></div>
 <div style='flex:1;display:flex;flex-direction:column;justify-content:center'>
  <div class='num' style='font-size:150px'>{i:02d}</div>
  <div class='tit' style='font-size:{88 if vertical else 70}px;margin:26px 0 34px'>{esc(titulo)}</div>
  <div class='cuerpo' style='font-size:{52 if vertical else 40}px'>{esc(texto)}</div>
 </div>
 <div class='pie'><span>wayauy.com</span><span>{i}/{total}</span></div>
</div>""")


def cierre(pub, w, h, vertical):
    nombre, area, tel = AUTORES[pub["autor"]]
    pad = "220px 90px 320px" if vertical else "90px 90px"
    return pagina(w, h, pad, f"""
<div class='f osc' style='padding:{pad};background:{FONDO[pub["autor"]]}'><div class='esq'></div>
 {marca()}<div class='regla'></div>
 <div style='flex:1;display:flex;flex-direction:column;justify-content:center'>
  <div class='tit' style='font-size:92px'>¿Te ayudamos?</div>
  <div class='sub' style='font-size:50px;margin:30px 0 60px'>Escribinos y lo vemos en tu caso.</div>
  <div style='font:700 46px Inter'>{esc(nombre)}</div>
  <div style='font:400 36px Inter;color:#c9c3b6;margin-top:10px'>{esc(area)}</div>
  <div style='font:600 46px Inter;color:{DORADO};margin-top:40px'>{esc(tel)}</div>
 </div>
 <div class='pie'><span>Punta del Este · Maldonado</span><span>wayauy.com</span></div>
</div>""")


def historia(autor, n, titulo, texto, oscura):
    nombre, area, _ = AUTORES[autor]
    clase = "osc" if oscura else "cla"
    fondo = f"background:{FONDO[autor]}" if oscura else f"border-left:18px solid {FONDO[autor]}"
    pad = "240px 90px 360px"
    return pagina(1080, 1920, pad, f"""
<div class='f {clase}' style='padding:{pad};{fondo}'>{"<div class='esq'></div>" if oscura else ""}
 {marca()}<div class='regla'></div>
 <div style='flex:1;display:flex;flex-direction:column;justify-content:center'>
  <div class='tit' style='font-size:{96 if len(titulo) < 26 else 84}px'>{esc(titulo)}</div>
  <div class='cuerpo' style='font-size:58px;margin-top:44px;{"color:#e8e2d6" if oscura else ""}'>{esc(texto)}</div>
 </div>
 <div class='pie'><span class='pill'>{esc(nombre)}</span><span>{n}</span></div>
</div>""")


def main():
    salida = RAIZ / "_html"
    salida.mkdir(exist_ok=True)
    lista = []

    def guardar(nombre, contenido, w, h):
        (salida / f"{nombre}.html").write_text(contenido, encoding="utf-8")
        lista.append({"html": f"{nombre}.html", "png": f"{nombre}.png", "w": w, "h": h})

    for pub in PUBLICACIONES:
        pid, vertical = pub["id"], pub["formato"] == "reel"
        w, h = (1080, 1920) if vertical else (1080, 1350)
        total = len(pub["placas"])
        guardar(f"{pid}-00", portada(pub, w, h, vertical), w, h)
        for i, (t, b) in enumerate(pub["placas"], 1):
            guardar(f"{pid}-{i:02d}", placa(pub, i, total, t, b, w, h, vertical), w, h)
        guardar(f"{pid}-{total + 1:02d}", cierre(pub, w, h, vertical), w, h)
        for j, (t, b) in enumerate(pub["historias"], 1):
            guardar(f"{pid}-h{j}", historia(pub["autor"], f"{j}/3", t, b, j != 2), 1080, 1920)

    for fecha, autor, frames in HISTORIAS_FECHAS:
        for j, (t, b) in enumerate(frames, 1):
            guardar(f"fecha-{fecha}-h{j}", historia(autor, "", t, b, j == 1), 1080, 1920)

    (salida / "lista.json").write_text(json.dumps(lista, indent=1), encoding="utf-8")
    print(len(lista), "placas")


if __name__ == "__main__":
    main()
