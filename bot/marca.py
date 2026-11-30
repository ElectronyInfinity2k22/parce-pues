"""Genera el logo (foto de perfil) y la portada de Facebook de Parce Pues.
Uso: python bot/marca.py   -> crea marca/logo.png y marca/portada_facebook.png
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw

from imagen import ESCALA, RAIZ, _fuente, _hex, _sombrero


def _degrade(W, H, d):
    img = Image.new("RGB", (W, H))
    draw = ImageDraw.Draw(img)
    c1, c2 = _hex(d["fondo"]), _hex(d["fondo_2"])
    for y in range(H):
        t = y / H
        draw.line([(0, y), (W, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    return img, draw


def _montanas(draw, W, H, d, alto):
    c2 = _hex(d["fondo_2"])
    o1 = tuple(max(0, v - 14) for v in c2)
    o2 = tuple(max(0, v - 24) for v in c2)
    pts1 = [(0, H - alto * 0.75), (W * 0.17, H - alto), (W * 0.33, H - alto * 0.72), (W * 0.52, H - alto * 1.1),
            (W * 0.7, H - alto * 0.78), (W * 0.85, H - alto * 0.98), (W, H - alto * 0.8), (W, H), (0, H)]
    pts2 = [(0, H - alto * 0.45), (W * 0.22, H - alto * 0.68), (W * 0.44, H - alto * 0.48), (W * 0.65, H - alto * 0.74),
            (W * 0.83, H - alto * 0.5), (W, H - alto * 0.62), (W, H), (0, H)]
    draw.polygon(pts1, fill=o1)
    draw.polygon(pts2, fill=o2)


def _centrado(draw, texto, fuente, y, W, color, x_centro=None):
    w = draw.textlength(texto, font=fuente)
    cx = W / 2 if x_centro is None else x_centro
    draw.text((cx - w / 2, y), texto, font=fuente, fill=color)


def logo(config, salida):
    d = config["diseno"]
    s = ESCALA
    W = H = 1080 * s
    img, draw = _degrade(W, H, d)
    _montanas(draw, W, H, d, 260 * s)
    crema, acento = _hex(d["texto"]), _hex(d["acento"])
    # todo cabe dentro del círculo central (las redes recortan la foto en círculo)
    _sombrero(draw, W / 2, 330 * s, 430 * s, acento, _hex(d["fondo"]))
    f = _fuente(d["fuente"], 200)
    _centrado(draw, "Parce", f, 420 * s, W, crema)
    _centrado(draw, "Pues", f, 640 * s, W, crema)
    img.resize((1080, 1080), Image.LANCZOS).save(salida, "PNG")


def portada(config, salida):
    d = config["diseno"]
    s = ESCALA
    W, H = 1640 * s, 624 * s
    img, draw = _degrade(W, H, d)
    _montanas(draw, W, H, d, 190 * s)
    crema, acento = _hex(d["texto"]), _hex(d["acento"])
    # contenido en la franja central: en celular Facebook recorta los lados
    f = _fuente(d["fuente"], 150)
    texto = "Parce Pues"
    w = draw.textlength(texto, font=f)
    icono = 190 * s
    total = icono + 40 * s + w
    x0 = (W - total) / 2
    _sombrero(draw, x0 + icono / 2, 250 * s, icono, acento, _hex(d["fondo"]))
    draw.text((x0 + icono + 40 * s, 150 * s), texto, font=f, fill=crema)
    _centrado(draw, "Frases, historias y humor paisa", _fuente(d["fuente"], 48), 345 * s, W, acento)
    img.resize((1640, 624), Image.LANCZOS).save(salida, "PNG")


if __name__ == "__main__":
    cfg = json.loads((RAIZ / "config.json").read_text(encoding="utf-8"))
    carpeta = RAIZ / "marca"
    carpeta.mkdir(exist_ok=True)
    logo(cfg, carpeta / "logo.png")
    portada(cfg, carpeta / "portada_facebook.png")
    print("Listo:", carpeta)
