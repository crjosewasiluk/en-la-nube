"""Plantilla de carrusel con la marca del estudio (papel marfil, Instrument Serif, medallas).

Medidas y colores tomados de los carruseles publicados en Instagram (17/11 al 14/12/2026).
Uso:  python3 redes/marca.py && node redes/capturar.js m-
En los títulos, lo que va entre *asteriscos* sale en itálica dorada.
"""
import html
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
from enero import PIEZAS  # noqa: E402
TINTA, ORO, SUAVE = "#121319", "#765722", "#6A6457"
TEL = {"jose": [("Contaduría", "095 218 191")], "lorena": [("Escribanía", "098 376 873")]}
TEL["ambos"] = TEL["lorena"] + TEL["jose"]

CARRUSELES = [{
    "id": "05-cierre-ejercicio", "autor": "jose",
    "rotulo": "Cierre de ejercicio · Maldonado",
    "titulo": "Cierre al 31/12.\n*La lista antes de brindar.*",
    "bajada": "Cinco cosas para dejar listas esta semana si tu empresa cierra el 31 de diciembre.",
    "placas": [
        ("Inventario", "Contá la mercadería al 31/12.", "Es la base del costo de ventas del año."),
        ("Bancos y tarjetas", "Conciliá cada cuenta con el extracto al 31/12.", "Todas las cuentas y todas las tarjetas de la empresa."),
        ("Comprobantes", "Que no falte ninguna factura electrónica.", "Las emitidas y las recibidas de todo el año."),
        ("Cuentas por cobrar", "Identificá las deudas incobrables.", "Y documentá las gestiones de cobro que hiciste."),
        ("Socios y bienes", "Retiros, préstamos y activos fijos, con respaldo.", "Lo que retiraron o prestaron los socios, y lo que la empresa compró o vendió."),
    ],
    "cierre": ("Contador en Maldonado", "¿Lo revisamos *juntos?*", "Escribinos esta semana y lo vemos antes del 31."),
}] + [p for p in PIEZAS if p["formato"] == "carrusel"]

CSS = f"""
@font-face{{font-family:IS;src:url(../fuentes/instrument-serif-latin-400-normal.woff2)}}
@font-face{{font-family:IS;font-style:italic;src:url(../fuentes/instrument-serif-latin-400-italic.woff2)}}
@font-face{{font-family:G;font-weight:100 900;src:url(../fuentes/geist-latin-wght-normal.woff2)}}
@font-face{{font-family:CP;src:url(../fuentes/courier-prime-latin-400-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;position:relative;background:#F1EAE0;color:{TINTA};font-family:G}}
body.tapa{{background:#EEEADF}}
.filo{{position:absolute;left:70px;top:0;bottom:0;width:2px;background:#C9B693;opacity:.75}}
.rot{{position:absolute;left:131px;top:98px;font:500 27px/1 G;letter-spacing:2.6px;text-transform:uppercase;color:{ORO}}}
.folio{{position:absolute;right:100px;top:96px;font:24px/1 CP;letter-spacing:3.5px;color:{ORO};opacity:.85}}
.caja{{position:absolute;left:131px;right:120px}}
.medio{{top:170px;bottom:230px;display:flex;flex-direction:column;justify-content:center}}
h1{{white-space:pre-line;font:400 132px/.94 IS;letter-spacing:-4px}} h1 i{{color:{ORO}}}
p{{font:400 40px/1.4 G;color:{SUAVE}}}
q,p{{text-wrap:balance}}
q{{quotes:none;display:block;border-left:6px solid {ORO};padding:8px 0 12px 50px;font:italic 88px/1.03 IS;letter-spacing:-1.8px;margin-bottom:46px}}
.tel{{margin-top:56px;background:#F8F4EB;border:2px solid #CDB98F;border-radius:10px;padding:36px 40px 30px}}
.tel small{{display:block;font:500 23px/1 G;letter-spacing:2.4px;text-transform:uppercase;color:{SUAVE}}}
.tel b{{display:block;font:400 88px/1 IS;letter-spacing:-2.5px;color:{ORO};margin-top:10px}}
.tel+.tel{{margin-top:20px}}
ol{{list-style:none;border-top:2px solid #DDD5C6}}
li{{display:flex;justify-content:space-between;border-bottom:2px solid #DDD5C6;padding:27px 0 23px;font:39px/1.2 CP}} li b{{font-weight:400;color:{ORO}}}
.pie{{position:absolute;left:131px;right:120px;bottom:62px;height:124px;border-top:2px solid #DDD5C6;display:flex;align-items:center;font:37px/1 IS;letter-spacing:-.6px}}
.pie img{{width:62px;border-radius:50%}} .pie img+img{{margin-left:-20px;margin-right:22px}}
.pie em{{font-style:normal;color:{ORO}}} .pie span{{margin-left:auto;font:500 24px/1 G;letter-spacing:.6px;color:{SUAVE}}}
.med{{position:absolute;right:180px;bottom:196px;width:330px;border-radius:50%;box-shadow:0 34px 60px -8px rgba(40,30,10,.42),0 8px 18px rgba(40,30,10,.25)}}
"""


def rico(t):
    return re.sub(r"\*(.+?)\*", r"<i>\1</i>", html.escape(t))


def medio(frase, texto):
    if isinstance(frase, list):  # tabla "dato: valor"
        return "<ol>" + "".join("<li><span>{}</span><b>{}</b></li>".format(*map(html.escape, f.split(": "))) for f in frase) + "</ol>"
    return f"<q>{html.escape(frase)}</q><p>{html.escape(texto)}</p>"


def telefonos(autor):
    return "".join(f"<div class='tel'><small>WhatsApp · {a}</small><b>{t}</b></div>" for a, t in TEL[autor])


def pagina(rotulo, n, total, cuerpo, clase=""):
    return f"""<!doctype html><html lang='es'><head><meta charset='utf-8'><style>{CSS}</style></head><body class='{clase}'>
<div class='filo'></div><div class='rot'>{html.escape(rotulo)}</div><div class='folio'>FOLIO {n}/{total}</div>
{cuerpo}
<div class='pie'><img src='../medalla-lorena.png'><img src='../medalla-jose.png'><div>Wasiluk Yasinsky <em>&amp; Asociados</em></div><span>wayauy.com</span></div>
</body></html>"""


def carrusel(c):
    total = len(c["placas"]) + 2
    yield pagina(c["rotulo"], 1, total, f"""<div class='caja' style='top:166px'><h1>{rico(c['titulo'])}</h1>
<p style='margin-top:44px'>{html.escape(c['bajada'])}</p></div><img class='med' src='../medalla-{c['autor']}.png'>""", "tapa")
    for i, (rot, frase, texto) in enumerate(c["placas"], 1):
        yield pagina(f"{i} · {rot}", i + 1, total, f"<div class='caja medio'>{medio(frase, texto)}</div>")
    rot, tit, texto = c["cierre"]
    yield pagina(rot, total, total, f"""<div class='caja medio'><h1>{rico(tit)}</h1><p style='margin-top:44px'>{html.escape(texto)}</p>{telefonos(c["autor"])}</div>""")


if __name__ == "__main__":
    salida = RAIZ / "_html"
    salida.mkdir(exist_ok=True)
    lista = []
    for c in CARRUSELES:
        for k, doc in enumerate(carrusel(c)):
            n = f"m-{c['id']}-{k:02d}"
            (salida / f"{n}.html").write_text(doc, encoding="utf-8")
            lista.append({"html": f"{n}.html", "png": f"{n}.png", "w": 1080, "h": 1350})
    (salida / "lista.json").write_text(json.dumps(lista, indent=1), encoding="utf-8")
    print(len(lista), "placas")
