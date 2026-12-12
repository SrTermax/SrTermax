# Base compartilhada: texto em <path> (Martian Mono, OFL) e o pato da marca.
# O GitHub mostra SVG via <img>, sem fontes externas, entao o texto vira contorno.
import re, html
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

import os
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "fonts", "MartianMono.ttf")
_cache = {}

def font(wght, wdth):
    k = (wght, wdth)
    if k not in _cache:
        f = TTFont(SRC)
        _cache[k] = instantiateVariableFont(f, {"wght": wght, "wdth": wdth})
    return _cache[k]

def text(s, x, y, size, wght=400, wdth=100, track=0.0):
    """Retorna (d, largura). y = linha de base."""
    f = font(wght, wdth)
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    upm = f["head"].unitsPerEm
    sc = size / upm
    pen = SVGPathPen(gs)
    cx = 0.0
    for ch in s:
        g = cmap.get(ord(ch))
        if g is None:
            g = cmap[ord("?")]
        tp = TransformPen(pen, (sc, 0, 0, -sc, x + cx, y))
        gs[g].draw(tp)
        cx += gs[g].width * sc + track
    d = pen.getCommands()
    d = re.sub(r"(\d+\.\d{2})\d+", r"\1", d)
    return d, cx - track

def advance(size, wght, wdth):
    f = font(wght, wdth)
    gs = f.getGlyphSet(); g = f.getBestCmap()[ord("M")]
    return gs[g].width * size / f["head"].unitsPerEm

# ---------- pato (o SVG original da marca, reaproveitado) ----------
DUCK_SRC = open(os.path.join(HERE, "duck.svg"), encoding="utf-8").read()
def duck_inner(prefix):
    body = re.search(r"<svg[^>]*>(.*)</svg>", DUCK_SRC, re.S).group(1)
    body = re.sub(r"<title>.*?</title>", "", body, flags=re.S)
    # ids unicos por arquivo
    ids = set(re.findall(r'id="([^"]+)"', body))
    for i in sorted(ids, key=len, reverse=True):
        body = re.sub(r'(?<=["#(])' + re.escape(i) + r'(?=[")])', prefix + i, body)
    return body
DUCK_VB = re.search(r'viewBox="([^"]+)"', DUCK_SRC).group(1).split()  # 8 -30 1000 1000

INK = "#0b0c0e"
PAPER = "#eef0e6"
LIME = "#cdf349"
MUTED = "#8d9387"
DIM = "#1c2a1c"

