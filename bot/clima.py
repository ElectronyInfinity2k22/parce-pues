"""Clima de Medellín desde Open-Meteo (gratis, sin clave)."""
import requests

CODIGOS_LLUVIA = set(range(51, 68)) | set(range(80, 83)) | set(range(95, 100))


def obtener(lat, lon, zona):
    r = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": lat, "longitude": lon, "timezone": zona,
            "current": "temperature_2m,weather_code",
            "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max,weather_code",
            "forecast_days": 1,
        },
        timeout=20,
    )
    r.raise_for_status()
    j = r.json()
    dia = j["daily"]
    datos = {
        "actual": round(j["current"]["temperature_2m"]),
        "max": round(dia["temperature_2m_max"][0]),
        "min": round(dia["temperature_2m_min"][0]),
        "prob": int(dia["precipitation_probability_max"][0] or 0),
        "codigo": int(dia["weather_code"][0]),
    }
    datos["categoria"] = categoria(datos)
    return datos


def categoria(c):
    if c["prob"] >= 70 or c["codigo"] in CODIGOS_LLUVIA and c["prob"] >= 50:
        return "lluvia"
    if c["max"] >= 29:
        return "calor"
    if c["actual"] <= 16:
        return "fresco"
    return "rico"
