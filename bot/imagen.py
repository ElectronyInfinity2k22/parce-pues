"""Dibuja las imágenes de Parce Pues (1080x1350, formato vertical de Instagram)."""
import re
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
ESCALA = 2  # se dibuja al doble y se reduce, para bordes suaves
ANCHO, ALTO = 1080, 1350

ETIQUETAS = {
    "clima": "EL CLIMA HOY",
    "noticia": "PASÓ EN MEDELLÍN",
    "curiosidad": "¿SABÍA QUE...?",
    "leyenda": "LEYENDAS DE ANTIOQUIA",
    "barrio": "HISTORIAS DE BARRIO",
    "pueblo": "PUEBLOS DE ANTIOQUIA",
}

_EMOJI = re.compile("[\U0001F000-\U0001FFFF☀-➿️‍]")


def _hex(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def _limpiar(t):
    return _EMOJI.sub("", t).strip()


def _fuente(ruta, tam):
    return ImageFont.truetype(str(RAIZ / ruta), tam * ESCALA)


def _envolver(draw, texto, fuente, ancho_max):
    lineas = []
    for parrafo in texto.split("\n"):
        actual = ""
        for palabra in parrafo.split():
            prueba = (actual + " " + palabra).strip()
            if draw.textlength(prueba, font=fuente) <= ancho_max:
                actual = prueba
            else:
                if actual:
                    lineas.append(actual)
                actual = palabra
        lineas.append(actual)
    return lineas


def _ajustar(draw, texto, ruta_fuente, ancho_max, alto_max, tam_max, tam_min, interlineado=1.22):
    """Busca el tamaño de letra más grande que quepa en la caja."""
    for tam in range(tam_max, tam_min - 1, -2):
        f = _fuente(ruta_fuente, tam)
        lineas = _envolver(draw, texto, f, ancho_max)
        alto_linea = int(tam * ESCALA * interlineado)
        if alto_linea * len(lineas) <= alto_max and all(
            draw.textlength(l, font=f) <= ancho_max for l in lineas
        ):
            return f, lineas, alto_linea
    f = _fuente(ruta_fuente, tam_min)
    return f, _envolver(draw, texto, f, ancho_max), int(tam_min * ESCALA * interlineado)


def _bloque(draw, lineas, fuente, alto_linea, y, color, centro_x):
    for l in lineas:
        w = draw.textlength(l, font=fuente)
        draw.text((centro_x - w / 2, y), l, font=fuente, fill=color)
        y += alto_linea
    return y


def _fondo(img, d):
    """Degradé verde con montañas al fondo (la firma visual de la página)."""
    W, H = img.size
    c1, c2 = _hex(d["fondo"]), _hex(d["fondo_2"])
    draw = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        draw.line([(0, y), (W, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * t) for i in range(3)))
    oscuro = tuple(max(0, v - 14) for v in c2)
    mas_oscuro = tuple(max(0, v - 24) for v in c2)
    s = ESCALA
    draw.polygon([(0, H - 230 * s), (180 * s, H - 330 * s), (360 * s, H - 250 * s), (560 * s, H - 380 * s),
                  (760 * s, H - 260 * s), (920 * s, H - 340 * s), (W, H - 270 * s), (W, H), (0, H)], fill=oscuro)
    draw.polygon([(0, H - 150 * s), (240 * s, H - 230 * s), (470 * s, H - 160 * s), (700 * s, H - 250 * s),
                  (900 * s, H - 170 * s), (W, H - 210 * s), (W, H), (0, H)], fill=mas_oscuro)


def _sombrero(draw, cx, cy, ancho, color, banda):
    """Sombrero aguadeño sencillo: ala ancha, copa y cinta."""
    a = ancho
    draw.ellipse([cx - a / 2, cy - a * 0.09, cx + a / 2, cy + a * 0.13], fill=color)
    draw.rounded_rectangle([cx - a * 0.24, cy - a * 0.42, cx + a * 0.24, cy + a * 0.02],
                           radius=a * 0.12, fill=color)
    draw.rectangle([cx - a * 0.24, cy - a * 0.13, cx + a * 0.24, cy - a * 0.04], fill=banda)


def _pie(draw, d, usuario, W, H):
    s = ESCALA
    f = _fuente(d["fuente"], 34)
    w_txt = draw.textlength(usuario, font=f)
    ancho_icono = 64 * s
    total = ancho_icono + 18 * s + w_txt
    x0 = (W - total) / 2
    y = H - 110 * s
    _sombrero(draw, x0 + ancho_icono / 2, y + 26 * s, ancho_icono, _hex(d["acento"]), _hex(d["fondo"]))
    draw.text((x0 + ancho_icono + 18 * s, y), usuario, font=f, fill=_hex(d["texto"]))


def _etiqueta(draw, d, texto, W, y):
    s = ESCALA
    f = _fuente(d["fuente"], 34)
    w = draw.textlength(texto, font=f)
    pad_x, alto = 34 * s, 70 * s
    x0 = (W - w) / 2 - pad_x
    draw.rounded_rectangle([x0, y, x0 + w + 2 * pad_x, y + alto], radius=alto / 2, fill=_hex(d["acento"]))
    draw.text(((W - w) / 2, y + 13 * s), texto, font=f, fill=_hex(d["fondo_2"]))
    return y + alto


def crear_imagen(publicacion, config, ruta_salida):
    """publicacion: dict con tipo, texto y opcionalmente titulo / subtitulo."""
    d = config["diseno"]
    W, H = ANCHO * ESCALA, ALTO * ESCALA
    s = ESCALA
    img = Image.new("RGB", (W, H))
    _fondo(img, d)
    draw = ImageDraw.Draw(img)

    tipo = publicacion["tipo"]
    texto = _limpiar(publicacion["texto"])
    titulo = _limpiar(publicacion.get("titulo", ""))
    subtitulo = _limpiar(publicacion.get("subtitulo", ""))
    crema, acento = _hex(d["texto"]), _hex(d["acento"])
    ancho_caja = 880 * s
    zona_arriba, zona_abajo = 150 * s, H - 400 * s  # espacio útil para el texto

    if tipo == "frase":
        f, lineas, al = _ajustar(draw, texto, d["fuente"], ancho_caja, zona_abajo - zona_arriba, 96, 46)
        alto = al * len(lineas)
        y = zona_arriba + (zona_abajo - zona_arriba - alto) / 2
        # comillas decorativas
        fc = _fuente(d["fuente"], 200)
        draw.text((W / 2 - draw.textlength("“", font=fc) / 2, y - 190 * s), "“", font=fc, fill=acento)
        _bloque(draw, lineas, f, al, y, crema, W / 2)
    else:
        y = _etiqueta(draw, d, ETIQUETAS.get(tipo, tipo.upper()), W, 120 * s) + 50 * s
        if titulo:
            ft, lt, alt = _ajustar(draw, titulo, d["fuente"], ancho_caja, 220 * s, 84, 50, 1.12)
            y = _bloque(draw, lt, ft, alt, y, acento, W / 2) + 30 * s
        if subtitulo and tipo == "noticia":
            fs, ls, als = _ajustar(draw, subtitulo, d["fuente"], ancho_caja, 200 * s, 36, 26, 1.25)
            tenue = tuple(int(crema[i] * 0.75 + _hex(d["fondo"])[i] * 0.25) for i in range(3))
            y = _bloque(draw, ls, fs, als, y, tenue, W / 2) + 40 * s
        tam_max = 70 if tipo in ("clima", "noticia") else 58
        f, lineas, al = _ajustar(draw, texto, d["fuente"], ancho_caja, zona_abajo - y, tam_max, 34)
        alto = al * len(lineas)
        y = y + max(0, (zona_abajo - y - alto) / 2)
        y = _bloque(draw, lineas, f, al, y, crema, W / 2)
        if subtitulo and tipo == "clima":
            fs = _fuente(d["fuente"], 36)
            w = draw.textlength(subtitulo, font=fs)
            draw.text(((W - w) / 2, y + 40 * s), subtitulo, font=fs, fill=acento)

    _pie(draw, d, config["usuario"], W, H)
    img = img.resize((ANCHO, ALTO), Image.LANCZOS)
    ruta_salida = Path(ruta_salida)
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)
    img.save(ruta_salida, "JPEG", quality=93)  # Instagram solo acepta JPEG
    return ruta_salida


def crear_historia(ruta_publicacion, config, ruta_salida):
    """Versión vertical 1080x1920 para historias: la publicación en el centro sobre el fondo de montañas."""
    d = config["diseno"]
    s = ESCALA
    W, H = ANCHO * s, 1920 * s
    img = Image.new("RGB", (W, H))
    _fondo(img, d)
    draw = ImageDraw.Draw(img)
    y = _etiqueta(draw, d, "NUEVO EN PARCE PUES", W, 150 * s)
    post = Image.open(ruta_publicacion).convert("RGB")
    ancho = 900 * s
    post = post.resize((ancho, int(post.height * ancho / post.width)), Image.LANCZOS)
    x0, y0 = (W - ancho) // 2, y + 70 * s
    sombra = Image.new("RGB", (ancho + 24 * s, post.height + 24 * s), _hex(d["fondo_2"]))
    img.paste(sombra, (x0 - 12 * s, y0 - 12 * s))
    img.paste(post, (x0, y0))
    f = _fuente(d["fuente"], 40)
    texto = "Toque el perfil y siga la página"
    w = draw.textlength(texto, font=f)
    draw.text(((W - w) / 2, y0 + post.height + 60 * s), texto, font=f, fill=_hex(d["texto"]))
    img = img.resize((ANCHO, 1920), Image.LANCZOS)
    ruta_salida = Path(ruta_salida)
    ruta_salida.parent.mkdir(parents=True, exist_ok=True)
    img.save(ruta_salida, "JPEG", quality=93)
    return ruta_salida
