"""Publica en Instagram y en la página de Facebook con la API oficial de Meta (Graph API)."""
import os
import time

import requests


def _url(config, ruta):
    return f"https://graph.facebook.com/{config.get('graph_version', 'v23.0')}/{ruta}"


def _post(config, ruta, datos):
    r = requests.post(_url(config, ruta), data=datos, timeout=60)
    j = r.json()
    if r.status_code != 200 or "error" in j:
        raise RuntimeError(f"Meta respondió con error en {ruta}: {j}")
    return j


def credenciales():
    return {
        "token": os.environ.get("META_TOKEN", ""),
        "pagina": os.environ.get("FB_PAGE_ID", ""),
        "instagram": os.environ.get("IG_USER_ID", ""),
    }


def configurado():
    c = credenciales()
    return bool(c["token"] and (c["pagina"] or c["instagram"]))


def instagram(config, url_imagen, texto):
    c = credenciales()
    contenedor = _post(config, f"{c['instagram']}/media",
                       {"image_url": url_imagen, "caption": texto, "access_token": c["token"]})["id"]
    for _ in range(20):  # esperar a que Instagram termine de procesar la imagen
        estado = requests.get(_url(config, contenedor),
                              params={"fields": "status_code", "access_token": c["token"]}, timeout=30).json()
        if estado.get("status_code") == "FINISHED":
            break
        if estado.get("status_code") == "ERROR":
            raise RuntimeError(f"Instagram no pudo procesar la imagen: {estado}")
        time.sleep(5)
    return _post(config, f"{c['instagram']}/media_publish",
                 {"creation_id": contenedor, "access_token": c["token"]})["id"]


def facebook(config, url_imagen, texto):
    c = credenciales()
    return _post(config, f"{c['pagina']}/photos",
                 {"url": url_imagen, "message": texto, "access_token": c["token"]})["id"]
