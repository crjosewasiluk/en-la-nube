"""Reels con la marca del estudio: video en una ventana arriba y papel marfil con el texto abajo.

Uso:  python3 redes/reels_marca.py [id]   (clips de Pexels en redes/_broll/, ver CLIPS en reels.py)
Genera redes/media/<id>-marca.mp4 y <id>-marca-tapa.jpg. Salen sin música.
"""
import html
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
from enero import PIEZAS  # noqa: E402
from marca import CSS, ORO, SUAVE, rico, telefonos  # noqa: E402
from reels import BROLL, CLIPS, OUT, TMP, capturar, duracion  # noqa: E402

W, H, VENTANA = 1080, 1920, 800
D_HOOK, D_PLACA, D_CIERRE, FADE = 2.8, 3.3, 3.2, 0.3
EXTRA = f"""
html,body{{background:transparent!important}} body{{width:1080px;height:1920px}}
.papel{{position:absolute;left:0;right:0;top:{VENTANA}px;bottom:0;background:#F1EAE0;border-top:3px solid #C9B693}}
.lleno{{position:absolute;inset:0;background:#EEEADF}}
.r{{position:absolute;left:131px;right:150px}}
.rr{{font:500 28px/1 G;letter-spacing:2.6px;text-transform:uppercase;color:{ORO}}}
h1{{font-size:146px}} q{{font-size:100px}} p{{font-size:46px}}
.pie{{bottom:auto;top:1500px;right:150px}}
.m{{position:absolute;border-radius:50%;box-shadow:0 26px 50px -8px rgba(40,30,10,.5)}}
"""


def doc(cuerpo):
    css = CSS.replace("../fuentes", f"file://{RAIZ}/fuentes") + EXTRA
    return (f"<!doctype html><html lang='es'><head><meta charset='utf-8'><style>{css}</style></head><body>{cuerpo}</body></html>")


def pie():
    return (f"<div class='pie'><img src='file://{RAIZ}/medalla-lorena.png'><img src='file://{RAIZ}/medalla-jose.png'>"
            "<div>Wasiluk Yasinsky <em>&amp; Asociados</em></div><span>wayauy.com</span></div>")


def medallas(autor, y, d):
    """Medalla del autor (las dos si la pieza es de ambos), centrada en la altura y."""
    quienes = ["lorena", "jose"] if autor == "ambos" else [autor]
    return "".join(f"<img class='m' style='width:{d}px;top:{y - d // 2}px;right:{110 + (len(quienes) - 1 - k) * int(d * .8)}px' "
                   f"src='file://{RAIZ}/medalla-{q}.png'>" for k, q in enumerate(quienes))


def capas(p):
    """Devuelve (fondos, textos): el papel queda fijo y solo se anima el texto."""
    e = html.escape
    base = "<div class='papel'></div><div class='filo' style='top:%dpx'></div>" % VENTANA
    textos = [f"<div class='r rr' style='top:880px'>{e(p['rotulo'])}</div><div class='r' style='top:950px'>"
              f"<h1>{rico(p['titulo'])}</h1><p style='margin-top:40px'>{e(p['bajada'])}</p></div>"]
    n = len(p["placas"])
    for i, (rot, frase, texto) in enumerate(p["placas"], 1):
        textos.append(f"<div class='r rr' style='top:880px'>{i} · {e(rot)}</div><div class='folio' style='top:878px;right:150px'>FOLIO {i}/{n}</div>"
                      f"<div class='r' style='top:985px'><q>{e(frase)}</q><p>{e(texto)}</p></div>")
    rot, tit, texto = p["cierre"]
    doble = p["autor"] == "ambos"
    textos.append(f"<div class='r rr' style='top:330px'>{e(rot)}</div><div class='r' style='top:410px'><h1>{rico(tit)}</h1>"
                  f"<p style='margin-top:44px'>{e(texto)}</p>{telefonos(p['autor'])}</div>{medallas(p['autor'], 1330 if doble else 1315, 300)}")
    fondos = [base + pie() + medallas(p["autor"], VENTANA - 60, 230)] + [base + pie()] * n + ["<div class='lleno'></div><div class='filo'></div>" + pie()]
    return fondos, textos


def tapa(p):
    # Todo entre y=240 y y=1680: es lo que se ve en la grilla del perfil (3:4).
    return doc(f"<div class='lleno'></div><div class='filo'></div><div class='r rr' style='top:350px'>{html.escape(p['rotulo'])}</div>"
               f"<div class='r' style='top:425px'><h1>{rico(p['titulo'])}</h1><p style='margin-top:44px'>{html.escape(p['bajada'])}</p></div>"
               f"{medallas(p['autor'], 1270, 370)}{pie()}")


def armar(p, fondos, textos):
    clips = CLIPS[p["id"]]
    largos = {c: duracion(c) for c in clips}
    n = len(textos)
    durs = [D_HOOK] + [D_PLACA] * (n - 2) + [D_CIERRE]
    args, f = ["ffmpeg", "-y", "-v", "error"], []
    for i, d in enumerate(durs):
        c = clips[i % len(clips)]
        ss = (i * 2.9 + 0.3) % max(largos[c] - d - 0.1, 0.01)
        args += ["-ss", f"{ss:.2f}", "-t", f"{d:.2f}", "-i", str(BROLL / f"{c}.mp4")]
    for png in fondos + textos:
        args += ["-loop", "1", "-framerate", "30", "-t", f"{max(durs):.2f}", "-i", png]
    for i, d in enumerate(durs):
        f.append(f"[{i}:v]scale={W}:{VENTANA + 4}:force_original_aspect_ratio=increase,crop={W}:{VENTANA + 4},fps=30,setsar=1,"
                 f"tpad=stop_mode=clone:stop_duration=1,trim=duration={d},setpts=PTS-STARTPTS,pad={W}:{H}:0:0:0xF1EAE0[v{i}]")
        # La primera placa aparece completa desde el cuadro 0; el resto entra con fundido y sube 30 px.
        fade, y = ("", "0") if i == 0 else (f",fade=in:st=0:d={FADE}:alpha=1", f"'if(lt(t,{FADE}),30*(1-t/{FADE}),0)'")
        f.append(f"[{n + i}:v]format=rgba[p{i}];[{2 * n + i}:v]format=rgba{fade}[t{i}]")
        f.append(f"[v{i}][p{i}]overlay=0:0:shortest=1[a{i}];[a{i}][t{i}]overlay=0:{y}:shortest=1,format=yuv420p[s{i}]")
    f.append("".join(f"[s{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v]")
    total, salida = sum(durs), OUT / f"{p['id']}-marca.mp4"
    args += ["-f", "lavfi", "-t", f"{total:.2f}", "-i", "anullsrc=r=44100:cl=stereo", "-filter_complex", ";".join(f),
             "-map", "[v]", "-map", f"{3 * n}:a", "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p",
             "-r", "30", "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", str(salida)]
    subprocess.run(args, check=True)
    print(salida.name, f"{total:.1f}s")


def main():
    solo = sys.argv[1] if len(sys.argv) > 1 else ""
    TMP.mkdir(parents=True, exist_ok=True)
    trabajos, por = [], {}

    def cola(nombre, contenido):
        h, png = TMP / f"{nombre}.html", TMP / f"{nombre}.png"
        h.write_text(contenido, encoding="utf-8")
        trabajos.append([str(h), str(png)])
        return str(png)

    piezas = [p for p in PIEZAS if p["formato"] == "reel" and p["id"].startswith(solo)]
    for p in piezas:
        fo, te = capas(p)
        por[p["id"]] = ([cola(f"mf-{p['id']}-{k}", doc(x)) for k, x in enumerate(fo)],
                        [cola(f"mt-{p['id']}-{k}", doc(x)) for k, x in enumerate(te)], cola(f"mc-{p['id']}", tapa(p)))
    capturar(trabajos)
    for p in piezas:
        fo, te, ta = por[p["id"]]
        armar(p, fo, te)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", ta, "-q:v", "2", str(OUT / f"{p['id']}-marca-tapa.jpg")], check=True)


if __name__ == "__main__":
    main()
