"""Pone música a las piezas de marca. Correr después de marca.py/capturar.js y reels_marca.py.

Uso:  python3 redes/musica.py [id]
Pistas instrumentales generadas: musica/<id>.mp3, una por pieza. Si no hay, usa las genéricas
musica/calma.mp3 (Lorena) y musica/ritmo.mp3 (José y ambos).
Reel      -> <id>-marca.mp4 con música (Instagram y Facebook).
Carrusel  -> <id>-marca-00.mp4: portada animada con música, primera placa en Instagram.
             <id>-marca-fb.mp4: todas las placas en video con música, para Facebook.
Todos     -> <id>-marca-historia.mp4: portada vertical con música, 8 s.
"""
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
from enero import PIEZAS  # noqa: E402
from reels import TMP, capturar  # noqa: E402
from reels_marca import OUT, tapa  # noqa: E402

VIDEO = ["-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30"]
AUDIO = ["-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-movflags", "+faststart"]


def correr(*a):
    subprocess.run(["ffmpeg", "-y", "-v", "error", *map(str, a)], check=True)


def pista(autor, id_=""):
    """La pista de la pieza a volumen parejo; si no tiene, la genérica encadenada consigo misma (38 s)."""
    propia = RAIZ / "musica" / f"{id_}.mp3"
    if id_ and propia.exists():
        o = TMP / f"pista-{id_}.wav"
        correr("-i", propia, "-af", "loudnorm=I=-16:TP=-1.5", "-ar", 44100, o)
        return o
    n = "calma" if autor == "lorena" else "ritmo"
    f, o = RAIZ / "musica" / f"{n}.mp3", TMP / f"{n}.wav"
    if not o.exists():
        corte = "atrim=0:29" if n == "ritmo" else "anull"
        correr("-i", f, "-i", f, "-filter_complex", f"[0]{corte}[a];[1]{corte}[b];[a][b]acrossfade=d=1.2,loudnorm=I=-16:TP=-1.5", "-ar", 44100, o)
    return o


def sonido(d):
    return f"atrim=0:{d},afade=t=out:st={d - 1.2}:d=1.2"


def animada(imagen, musica, d, w, h, salida):
    """Acercamiento lento sobre una imagen fija; el primer cuadro es la portada completa."""
    z = f"scale={w * 3}:{h * 3},zoompan=z='1+0.035*on/{d * 30}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d={d * 30}:s={w}x{h}:fps=30,format=yuv420p"
    correr("-i", imagen, "-i", musica, "-filter_complex", f"[0]{z}[v];[1]{sonido(d)}[a]", "-map", "[v]", "-map", "[a]", "-t", d, *VIDEO, *AUDIO, salida)


def main():
    solo = sys.argv[1] if len(sys.argv) > 1 else ""
    TMP.mkdir(parents=True, exist_ok=True)
    piezas = [p for p in PIEZAS if p["id"].startswith(solo)]
    trabajos = []
    for p in piezas:
        h = TMP / f"h-{p['id']}.html"
        h.write_text(tapa(p), encoding="utf-8")
        trabajos.append([str(h), str(h.with_suffix(".png"))])
    capturar(trabajos)
    for p in piezas:
        i = p["id"]
        a = pista(p["autor"], i)
        animada(TMP / f"h-{i}.png", a, 8, 1080, 1920, OUT / f"{i}-marca-historia.mp4")
        if p["formato"] == "reel":
            v = OUT / f"{i}-marca.mp4"
            d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(v)]))
            tmp = TMP / v.name
            correr("-i", v, "-i", a, "-filter_complex", f"[1]{sonido(d)}[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy", *AUDIO, tmp)
            tmp.replace(v)
        else:
            placas = sorted(OUT.glob(f"{i}-marca-0?.jpg"))
            animada(placas[0], a, 7, 1080, 1350, OUT / f"{i}-marca-00.mp4")
            seg, n = 3.4, len(placas)
            ent = [x for q in placas for x in ("-loop", 1, "-framerate", 30, "-t", seg + .4, "-i", q)]
            f = [f"[{k}]format=yuv420p,setsar=1[p{k}]" for k in range(n)]
            prev = "p0"
            for k in range(1, n):
                f.append(f"[{prev}][p{k}]xfade=transition=slideleft:duration=0.4:offset={seg * k:.2f}[x{k}]")
                prev = f"x{k}"
            d = seg * n
            f.append(f"[{n}]{sonido(d)}[a]")
            correr(*ent, "-i", a, "-filter_complex", ";".join(f), "-map", f"[{prev}]", "-map", "[a]", "-t", d, *VIDEO, *AUDIO, OUT / f"{i}-marca-fb.mp4")
        print(i)


if __name__ == "__main__":
    main()
