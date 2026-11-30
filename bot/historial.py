"""Registro de todo lo publicado, para no repetir nunca."""
import difflib
import json
import re
import unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ARCHIVO = RAIZ / "historial.json"


def normalizar(texto):
    t = unicodedata.normalize("NFD", texto.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9ñ ]+", "", t).strip()


def cargar():
    if ARCHIVO.exists():
        return json.loads(ARCHIVO.read_text(encoding="utf-8"))
    return []


def guardar(historial):
    ARCHIVO.write_text(json.dumps(historial, ensure_ascii=False, indent=1), encoding="utf-8")


def usadas(historial):
    return {h["clave"] for h in historial}


def ya_usada(texto, historial, umbral=0.85):
    """True si el texto ya salió o se parece demasiado a algo publicado."""
    n = normalizar(texto)
    claves = usadas(historial)
    if n in claves:
        return True
    return any(difflib.SequenceMatcher(None, n, c).ratio() >= umbral for c in claves)


def turno_publicado(historial, fecha, hora):
    return any(h.get("fecha") == fecha and str(h.get("turno")) == str(hora) for h in historial)
