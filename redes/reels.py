"""Reels con video de fondo (stock de Pexels) y texto animado.

Uso:  python3 redes/reels.py        (requiere los clips en redes/_broll/, ver CLIPS)
Genera redes/media/<id>-reel.mp4 y <id>-reel-tapa.jpg.

Paleta por autor (grilla en damero):
  Lorena -> azul (medalla LY) + dorado
  José   -> verde (medalla JW) + dorado
  Ambos  -> alterna los dos por placa
"""
import html
import json
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
from contenido import PUBLICACIONES  # noqa: E402

# Reels del plan anterior (11/12 y 15/12), rehechos con este formato.
EXTRA = [
    {"id": "r1-poderes", "autor": "lorena", "formato": "reel",
     "portada": ("2 poderes: general o especial", "Y el general no alcanza para vender"),
     "placas": [
         ("Poder especial", "Para uno o más negocios concretos. (Código Civil, art. 2054)"),
         ("Poder general", "Para todos tus negocios, pero solo cubre actos de administración. (art. 2056)"),
         ("Aunque diga \"libre administración\"", "Igual no alcanza para vender, hipotecar ni transigir."),
         ("Poder expreso", "Para vender, el poder tiene que decirlo con todas las letras."),
         ("Antes de firmar", "Decile a la escribana para qué lo necesitás."),
     ]},
    {"id": "r2-residencia", "autor": "jose", "formato": "reel",
     "portada": ("Más de 183 días en Uruguay", "y pasás a ser residente fiscal"),
     "placas": [
         ("Cómo se cuentan", "Cada día que estás en el país, sin importar la hora en que entrás o salís."),
         ("Ojo con los viajes", "Salidas de hasta 30 días corridos también suman, salvo certificado de residencia de otro país."),
         ("No es la única forma", "Si tu cónyuge e hijos menores viven acá, o ganás más acá que en otro país."),
         ("Por qué importa", "El residente paga IRPF; el no residente, IRNR."),
         ("Antes del 31/12", "Si vivís entre dos países, hacé la cuenta."),
     ]},
]

BROLL, OUT, TMP = RAIZ / "_broll", RAIZ / "media", RAIZ / "_html" / "reels"
DORADO = "#C59E58"
COLOR = {"lorena": (12, 26, 48), "jose": (16, 41, 29)}
AUTOR = {
    "jose": ("Cr. José Wasiluk", "Contador · Punta del Este", "WhatsApp 095 218 191"),
    "lorena": ("Esc. Lorena Yasinsky", "Escribana · Punta del Este", "WhatsApp 098 376 873"),
    "ambos": ("Lorena Yasinsky & José Wasiluk", "Escribanía · Contaduría", "098 376 873 · 095 218 191"),
}
# clip, segundo de inicio por placa (hook, 5 placas, cierre) -> cortes cada ~2 s
CLIPS = {
    "02-alquiler-plataformas": ["8556285-hd_1080_1920_30fps", "16252763_1080_1920_60fps"],
    "06-antes-de-senar": ["7817154-hd_1080_1920_25fps", "7646762-hd_1080_1920_25fps"],
    "07-rentas-exterior": ["8480284-hd_1080_1920_25fps"],
    "10-auto-usado": ["7154239-hd_1066_1920_25fps"],
    "13-emprendimiento-temporada": ["12922342_1080_1920_30fps"],
    "17-liquidacion-fin-temporada": ["16232965_1080_1920_60fps"],
    "18-preguntas-verano": ["15308557_1080_1920_24fps", "12922342_1080_1920_30fps"],
    "r1-poderes": ["8814707-hd_1080_1920_25fps", "7579664-hd_1080_2048_25fps"],
    "r2-residencia": ["7010560-hd_1080_1920_25fps", "13652990_1080_1920_60fps"],
}
CREDITOS = {
    "8556285-hd_1080_1920_30fps": "Peggy Anke",
    "16252763_1080_1920_60fps": "muhammet ali",
    "7817154-hd_1080_1920_25fps": "Pavel Danilyuk",
    "7646762-hd_1080_1920_25fps": "Alena Darmel",
    "8480284-hd_1080_1920_25fps": "ArtHouse Studio",
    "7154239-hd_1066_1920_25fps": "Antoni Shkraba",
    "12922342_1080_1920_30fps": "Gaby Lopez",
    "16232965_1080_1920_60fps": "Seda Tunadağı",
    "15308557_1080_1920_24fps": "manu gvzman",
    "8814707-hd_1080_1920_25fps": "Kampus Production",
    "7579664-hd_1080_2048_25fps": "Tima Miroshnichenko",
    "7010560-hd_1080_1920_25fps": "Tima Miroshnichenko",
    "13652990_1080_1920_60fps": "Da Na",
}
D_HOOK, D_PLACA, D_CIERRE, FADE = 2.4, 2.3, 2.6, 0.25
W, H = 1080, 1920


def rgba(c, a):
    return f"rgba({c[0]},{c[1]},{c[2]},{a})"


def color_de(pub, i):
    if pub["autor"] == "ambos":
        return COLOR["jose"] if i % 2 else COLOR["lorena"]
    return COLOR[pub["autor"]]


CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;background:transparent;overflow:hidden;font-family:Inter,sans-serif;color:#fff}
.velo{position:absolute;inset:0}
.f{position:absolute;inset:0;padding:190px 96px 330px 120px;display:flex;flex-direction:column}
.rule{position:absolute;left:72px;top:150px;bottom:300px;width:2px;background:%(d)s;opacity:.7}
.folio{position:absolute;right:96px;top:150px;font:600 24px Inter;letter-spacing:6px;color:%(d)s}
.tag{font:700 28px Inter;letter-spacing:7px;color:%(d)s;text-transform:uppercase}
.hook{font:700 132px/1.0 Caladea,serif;margin-top:30px;text-shadow:0 4px 30px rgba(0,0,0,.45)}
.hsub{font:italic 400 76px/1.1 Caladea,serif;color:%(d)s;margin-top:34px}
.sub-line{width:420px;height:5px;background:%(d)s;margin-top:18px;border-radius:3px}
.num{font:700 150px/1 Caladea,serif;color:%(d)s}
.tit{font:700 92px/1.04 Caladea,serif;margin-top:20px;text-shadow:0 4px 24px rgba(0,0,0,.4)}
.cuerpo{font:500 50px/1.36 Inter;margin-top:40px;color:#F3EEE4}
.pill{display:inline-block;border:2px solid %(d)s;border-radius:999px;padding:14px 30px;font:600 28px Inter;margin-top:auto;align-self:flex-start;background:rgba(0,0,0,.25)}
.cta{font:700 120px/1 Caladea,serif}
.cta i{color:%(d)s;font-weight:400}
.dato{font:500 46px/1.5 Inter;margin-top:50px}
.caja{border:2px solid %(d)s;padding:34px 40px;margin-top:60px;font:600 50px Inter}
.med{width:470px;margin-bottom:50px}
.web{font:500 34px Inter;letter-spacing:4px;color:#cfc8ba;margin-top:34px}
.marca{position:absolute;left:120px;bottom:200px;font:600 24px Inter;letter-spacing:6px;color:%(d)s;text-transform:uppercase}
""" % {"d": DORADO}


def pagina(color, cuerpo, fuerte=False, hook=False):
    # velo: tinte del autor + degradé inferior para legibilidad
    a1, a2 = (0.82, 0.94) if fuerte else (0.72, 0.9) if hook else (0.45, 0.88)
    velo = (f"<div class='velo' style='background:linear-gradient(180deg,{rgba(color,a1-0.15)} 0%,"
            f"{rgba(color,a1)} 45%,{rgba(color,a2)} 100%)'></div>")
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head>"
            f"<body>{velo}<div class='rule'></div>{cuerpo}"
            f"<div class='marca'>Wasiluk Yasinsky &amp; Asociados</div></body></html>")


def e(t):
    return html.escape(t)


def placas_html(pub):
    nombre, area, tel = AUTOR[pub["autor"]]
    t, s = pub["portada"]
    out = [pagina(color_de(pub, 0),
                  f"<div class='folio'>{e(area.upper())}</div>"
                  f"<div class='f' style='justify-content:center'><div class='tag'>Punta del Este · Temporada</div>"
                  f"<div class='hook'>{e(t)}</div><div class='hsub'>{e(s)}</div><div class='sub-line'></div>"
                  f"<div class='pill' style='margin-top:70px'>{e(nombre)}</div></div>", hook=True)]
    n = len(pub["placas"])
    for i, (tt, cu) in enumerate(pub["placas"], 1):
        out.append(pagina(color_de(pub, i),
                          f"<div class='folio'>FOLIO {i:02d}/{n:02d}</div>"
                          f"<div class='f' style='justify-content:flex-end'><div class='num'>{i:02d}</div>"
                          f"<div class='tit'>{e(tt)}</div><div class='cuerpo'>{e(cu)}</div></div>"))
    out.append(pagina(color_de(pub, n + 1),
                      f"<div class='f' style='justify-content:center'><img class='med' src='file://{RAIZ}/medallas.png'>"
                      f"<div class='tag'>{e(area)}</div>"
                      f"<div class='cta' style='margin-top:30px'>¿Te <i>ayudamos?</i></div>"
                      f"<div class='dato'>{e(nombre)}</div><div class='caja'>{e(tel)}</div>"
                      f"<div class='web'>wayauy.com</div></div>",
                      fuerte=True))
    return out


def capturar(trabajos):
    js = TMP / "cap.js"
    js.write_text("""
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const l = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1080,height:1920}});
  for (const [h, png] of l) { await p.goto('file://' + h); await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: png, omitBackground: true }); }
  await b.close();
})();""")
    lista = TMP / "lista.json"
    lista.write_text(json.dumps(trabajos))
    subprocess.run(["node", str(js), str(lista)], check=True)


def duracion(clip):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                        str(BROLL / f"{clip}.mp4")], capture_output=True, text=True, check=True)
    return float(r.stdout)


def armar(pub, pngs):
    clips = CLIPS[pub["id"]]
    durs = [D_HOOK] + [D_PLACA] * (len(pngs) - 2) + [D_CIERRE]
    largos = {c: duracion(c) for c in clips}
    args, filtros = ["ffmpeg", "-y", "-v", "error"], []
    # fondo: un segmento distinto por placa (corte duro), alternando clips
    for i, d in enumerate(durs):
        c = clips[i % len(clips)]
        libre = max(largos[c] - d - 0.1, 0.01)
        ss = (i * 2.9 + 0.3) % libre
        args += ["-ss", f"{ss:.2f}", "-t", f"{d:.2f}", "-i", str(BROLL / f"{c}.mp4")]
    for p, d in zip(pngs, durs):
        args += ["-loop", "1", "-t", f"{d:.2f}", "-i", p]
    n = len(durs)
    for i, d in enumerate(durs):
        # fondo con leve zoom (Ken Burns) para que nunca quede quieto
        filtros.append(f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps=30,"
                       f"scale=w='{W}*(1+0.04*t/{d})':h=-2:eval=frame,crop={W}:{H},setsar=1,setpts=PTS-STARTPTS[b{i}]")
        # texto: entra con fundido + sube 40 px; la tapa aparece completa desde el frame 0
        fade = "" if i == 0 else f",fade=in:st=0:d={FADE}:alpha=1"
        filtros.append(f"[{n + i}:v]format=rgba,fps=30{fade},setpts=PTS-STARTPTS[t{i}]")
        y = "0" if i == 0 else f"'if(lt(t,{FADE}),40*(1-t/{FADE}),0)'"
        filtros.append(f"[b{i}][t{i}]overlay=0:{y}:shortest=1,format=yuv420p[s{i}]")
    filtros.append("".join(f"[s{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v]")
    total = sum(durs)
    salida = OUT / f"{pub['id']}-reel.mp4"
    args += ["-f", "lavfi", "-t", f"{total:.2f}", "-i", "anullsrc=r=44100:cl=stereo",
             "-filter_complex", ";".join(filtros), "-map", "[v]", "-map", f"{2 * n}:a",
             "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30",
             "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(salida)]
    subprocess.run(args, check=True)
    tapa = OUT / f"{pub['id']}-reel-tapa.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "0.5", "-i", str(salida), "-frames:v", "1",
                    "-q:v", "3", str(tapa)], check=True)
    return salida, total


def main():
    solo = sys.argv[1] if len(sys.argv) > 1 else ""
    TMP.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(exist_ok=True)
    pubs = [p for p in PUBLICACIONES + EXTRA if p["formato"] == "reel" and p["id"].startswith(solo)]
    trabajos, por_pub = [], {}
    for p in pubs:
        por_pub[p["id"]] = []
        for k, h in enumerate(placas_html(p)):
            hp, png = TMP / f"{p['id']}-{k}.html", TMP / f"{p['id']}-{k}.png"
            hp.write_text(h)
            trabajos.append([str(hp), str(png)])
            por_pub[p["id"]].append(str(png))
    capturar(trabajos)
    for p in pubs:
        s, t = armar(p, por_pub[p["id"]])
        print(f"{s.name}  {t:.1f}s  video: {', '.join(CREDITOS[c] for c in CLIPS[p['id']])} / Pexels")


if __name__ == "__main__":
    main()
