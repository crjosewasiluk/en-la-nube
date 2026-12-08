"""Arma los reels (mp4) y pasa las placas a JPG en redes/media/.

Uso: python3 redes/videos.py  (después de generar.py y capturar.js)
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parent
sys.path.insert(0, str(RAIZ))
from contenido import PUBLICACIONES  # noqa: E402

HTML, MEDIA = RAIZ / "_html", RAIZ / "media"
FUNDIDO = 0.5


def reel(pub):
    pid, n = pub["id"], len(pub["placas"]) + 2
    durs = [3.5] + [4.5] * (n - 2) + [3.5]
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for i, d in enumerate(durs):
        cmd += ["-loop", "1", "-t", str(d), "-i", str(HTML / f"{pid}-{i:02d}.png")]
    cmd += ["-f", "lavfi", "-t", str(sum(durs) - FUNDIDO * (n - 1)), "-i", "anullsrc=r=44100:cl=stereo"]
    filtros, prev, t = [], "0:v", 0.0
    for i in range(1, n):
        t += durs[i - 1] - FUNDIDO
        filtros.append(f"[{prev}][{i}:v]xfade=transition=fade:duration={FUNDIDO}:offset={t:.2f}[v{i}]")
        prev = f"v{i}"
    filtros.append(f"[{prev}]format=yuv420p,fps=30[vout]")
    cmd += ["-filter_complex", ";".join(filtros), "-map", "[vout]", "-map", f"{n}:a",
            "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-c:a", "aac", "-shortest",
            "-movflags", "+faststart", str(MEDIA / f"{pid}.mp4")]
    subprocess.run(cmd, check=True)


def main():
    MEDIA.mkdir(exist_ok=True)
    for png in sorted(HTML.glob("*.png")):
        Image.open(png).convert("RGB").save(MEDIA / (png.stem + ".jpg"), quality=90)
    for pub in PUBLICACIONES:
        if pub["formato"] == "reel":
            reel(pub)
            print("reel", pub["id"])


if __name__ == "__main__":
    main()
