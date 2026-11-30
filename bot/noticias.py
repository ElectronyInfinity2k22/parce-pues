"""Noticias recientes y ligeras de Medellín (Google Noticias RSS).
Solo se usan noticias alegres o cotidianas; nada de tragedias, violencia ni política."""
import random
import xml.etree.ElementTree as ET

import requests

from historial import normalizar

BUSQUEDAS = [
    "Medellín alumbrados", "Medellín feria", "Medellín metro", "Medellín clima",
    "Medellín festival", "Medellín turismo", "Atlético Nacional", "Independiente Medellín",
    "Medellín concierto", "Antioquia navidad", "Medellín gastronomía", "Medellín parque",
]

PROHIBIDAS = [
    "muert", "muri", "fallec", "asesin", "homicid", "victima", "herid", "accident", "tragedi",
    "masacr", "violen", "rob", "hurt", "captur", "droga", "narco", "abus", "sexual", "violac",
    "desaparec", "ataque", "atentado", "bomba", "explosi", "incendi", "emergencia", "desliz",
    "inundac", "damnific", "crimen", "sicari", "extorsi", "carcel", "preso", "policia", "ejercito",
    "guerrill", "disidenc", "armad", "disparo", "bala", "cuchill", "suicid", "secuestr", "fraude",
    "corrupc", "denuncia", "polemic", "petro", "uribe", "alcald", "gobernad", "concejo", "senad",
    "congres", "eleccion", "candidat", "presidente", "ministr", "politic", "religi", "migrant",
    "venezolan", "pelea", "rina", "golpe", "lesion", "enferm", "hospital", "dengue", "virus",
]


def es_ligera(titulo):
    t = normalizar(titulo)
    return not any(p in t for p in PROHIBIDAS)


def buscar(maximo=15):
    busqueda = random.choice(BUSQUEDAS)
    r = requests.get(
        "https://news.google.com/rss/search",
        params={"q": busqueda + " when:2d", "hl": "es-419", "gl": "CO", "ceid": "CO:es-419"},
        timeout=20,
        headers={"User-Agent": "Mozilla/5.0"},
    )
    r.raise_for_status()
    raiz = ET.fromstring(r.content)
    noticias = []
    for item in raiz.iter("item"):
        titulo = (item.findtext("title") or "").strip()
        fuente = (item.findtext("source") or "").strip()
        if " - " in titulo and fuente and titulo.endswith(fuente):
            titulo = titulo[: -len(fuente)].rstrip(" -")
        if titulo and es_ligera(titulo):
            noticias.append({"titulo": titulo, "fuente": fuente, "enlace": item.findtext("link") or ""})
        if len(noticias) >= maximo:
            break
    return noticias
