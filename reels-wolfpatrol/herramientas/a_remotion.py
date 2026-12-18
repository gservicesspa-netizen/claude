# -*- coding: utf-8 -*-
"""Convierte los 20 reels (reels.json) al formato de guiones de wolfpatrol-video (Remotion, formato "personajes").
Salida: remotion/guiones/NN-slug.json   Uso: python3 herramientas/a_remotion.py"""
import json, re, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
datos = json.load(open(RAIZ / "reels.json", encoding="utf-8"))

# ---- valores que acepta tu proyecto (leidos de Characters.tsx / Fondos.tsx / guiones existentes)
EMOCIONES = {"neutral", "feliz", "sorpresa", "preocupado", "serio"}
GESTOS = {"idle", "explica", "senala", "sorpresa", "pulgar", "manos"}
FONDOS = {"obra", "taller", "calor", "incendio"}
FX = {"chispas", "impacto"}
ICONOS = {"reloj", "ojo", "chispa", "escudo", "check", "despeja", "fuego", "careta", "extintor", ""}

# ---- fondo por reel
FONDO_REEL = {1: "calor", 2: "calor", 3: "calor", 15: "calor", 16: "incendio",
              7: "taller", 8: "taller", 10: "taller", 19: "taller", 20: "taller"}

# ---- iconos: de los nuestros a los que ya existen en tu proyecto
ICONO = {"alerta": "escudo", "check": "check", "cruz": "ojo", "reloj": "reloj", "sol": "", "gota": "", "": ""}
ICONO_ESCENA = {  # (reel, escena) -> icono
    (16, 1): "chispa", (16, 2): "despeja", (16, 3): "extintor", (16, 4): "ojo", (16, 5): "reloj",
    (11, 1): "ojo", (11, 2): "chispa", (11, 4): "careta", (11, 5): "careta",
    (7, 3): "ojo", (8, 3): "check", (10, 1): "escudo", (3, 2): "check", (1, 7): "",
    (4, 2): "ojo", (4, 4): "escudo", (5, 6): "reloj", (14, 2): "escudo", (17, 3): "ojo",
}
FX_ESCENA = {(16, 1): "chispas", (4, 2): "impacto", (4, 4): "impacto", (4, 5): "impacto"}

# ---- titulos que quedan largos: version corta para el rotulo
TITULO = {
    (1, 4): "2 · CONFUSIÓN Y PULSO", (1, 7): "2 · SOMBRA + AGUA", (1, 8): "3 · NO LO DEJES SOLO",
    (2, 6): "4 · AGUA, SOMBRA, PAUSAS", (2, 7): "MULTA 3–60 UTM",
    (4, 5): "¿CON GRIETAS?", (5, 5): "4 · GOLPE FUERTE",
    (6, 5): "ZAPATOS TALLA 40", (6, 6): "TU EPP, TUYO Y BUENO", (7, 5): "ESE RATITO SE PAGA",
    (7, 6): "PAUSA Y ALÉJATE", (9, 1): "¿CUÁNTOS ERRORES?", (10, 4): "«LENTES DE SOL»",
    (10, 6): "«SE VE BIEN»", (12, 1): "TALLA 40", (12, 3): "TE HACE CAER", (12, 4): "EPP PARA MUJER",
    (13, 5): "FACTURA Y DESPACHO", (14, 4): "4 · EL POLVO DAÑA", (14, 5): "5 · QUE CALCE",
    (15, 3): "AMARILLO · UV 3–5", (16, 4): "3 · ALGUIEN VIGILA", (17, 3): "SIN HIELO", (17, 6): "NO REEMPLAZA AL MÉDICO", (17, 5): "SI ES GRANDE: 131",
    (18, 2): "DOLOR Y LICENCIA", (18, 3): "UN PAR DE ZAPATOS", (19, 1): "IGUALES POR FUERA",
    (20, 2): "1 · SEGÚN EL RIESGO", (20, 5): "4 · DESPACHO",
}

PORTADA = {
    1: ("DEJÓ DE SUDAR", "Y ESTÁ ROJO", "131", "LLAMA AL SAMU", "ES GOLPE DE CALOR"),
    2: ("SI TU JEFE NO TE DIO ESTO", "NO TE ESTÁ CUMPLIENDO", "4 COSAS", "OBLIGATORIAS CON CALOR", "REVISA TU PEGA"),
    3: ("ANTES DE PARTIR", "CON CALOR", "4", "CHEQUEOS DE 1 MINUTO", "JEFE DE CUADRILLA"),
    4: ("SANDI SIN CASCO", "CONTRA UN PERNO", "2 FINALES", "SANDI LO PROBÓ POR TI", "MIRA EL FINAL"),
    5: ("¿TU CASCO AGUANTA", "UN GOLPE MÁS?", "4", "SEÑALES PARA CAMBIARLO", "REVÍSALO HOY"),
    6: ("POV: TU PRIMER DÍA", "EPP PRESTADO", "TALLA 40", "«ES LO QUE HAY»", "¿CUÁL TE TOCÓ?"),
    7: ("EL QUE SE SACA TODO", "«UN RATITO»", "UN RATITO", "SE PAGA CARO", "MÁNDASELO"),
    8: ("5 EPP", "MAL PUESTOS", "5", "ERRORES COMUNES", "REVISA EL TUYO"),
    9: ("ENCUENTRA", "LOS 3 ERRORES", "3", "EN ESTA FAENA", "TIENES 5 SEGUNDOS"),
    10: ("MITO O VERDAD", "EPP EN FAENA", "3 MITOS", "QUE AÚN SE CREEN", "¿CUÁNTOS CREÍAS?"),
    11: ("EL POLVO", "QUE NO VES", "SÍLICE", "LA SILICOSIS NO TIENE CURA", "NO TE LA BAJES"),
    12: ("SU PRIMER DÍA", "EN FAENA", "TALLA 40", "EL EPP TIENE QUE CALZAR", "HISTORIA ILUSTRATIVA"),
    13: ("¿QUÉ LE REGALAS", "A TU EQUIPO?", "NAVIDAD", "CON LOGO Y CON SU NOMBRE", "REGALO ÚTIL"),
    14: ("5 REGLAS QUE", "NO SE NEGOCIAN", "2027", "SEGURIDAD EN FAENA", "GUÁRDALAS"),
    15: ("EL SEMÁFORO", "DEL SOL", "UV", "QUÉ HACER EN CADA COLOR", "GUÁRDALO"),
    16: ("UNA CHISPA", "BASTA", "4 PASOS", "ANTES DE SOLDAR", "TRABAJO EN CALIENTE"),
    17: ("PRIMEROS", "20 SEGUNDOS", "20 SEG", "QUEMADURA Y CORTE", "SAMU 131"),
    18: ("¿CUÁNTO CUESTA", "NO USAR EPP?", "UN CLAVO", "CONTRA UN PAR DE ZAPATOS", "NO ES UN GASTO"),
    19: ("¿FRÍO Y LLUVIA", "O TALLER Y ACEITE?", "A o B", "ELIGE TU ZAPATO", "COMENTA TU LETRA"),
    20: ("ASÍ ARMAMOS", "EL KIT DE UNA CUADRILLA", "4 PASOS", "DE LA ORDEN AL DESPACHO", "DETRÁS DE CÁMARA"),
}

# ---------------------------------------------------------------- voz en palabras
U = ["cero", "uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once", "doce", "trece",
     "catorce", "quince", "dieciséis", "diecisiete", "dieciocho", "diecinueve", "veinte", "veintiuno", "veintidós",
     "veintitrés", "veinticuatro", "veinticinco", "veintiséis", "veintisiete", "veintiocho", "veintinueve"]
D = {3: "treinta", 4: "cuarenta", 5: "cincuenta", 6: "sesenta", 7: "setenta", 8: "ochenta", 9: "noventa"}
C = {1: "ciento", 2: "doscientos", 3: "trescientos", 4: "cuatrocientos", 5: "quinientos", 6: "seiscientos",
     7: "setecientos", 8: "ochocientos", 9: "novecientos"}


def palabras(n: int) -> str:
    if n < 30:
        return U[n]
    if n < 100:
        d, u = divmod(n, 10)
        return D[d] + (f" y {U[u]}" if u else "")
    if n == 100:
        return "cien"
    if n < 1000:
        c, r = divmod(n, 100)
        return C[c] + (f" {palabras(r)}" if r else "")
    m, r = divmod(n, 1000)
    base = "mil" if m == 1 else f"{palabras(m)} mil"
    return base + (f" {palabras(r)}" if r else "")


SIGLAS = [(r"\b131\b", "uno, tres, uno"), (r"\bEPP\b", "e pe pe"), (r"\bUV\b", "u ve"), (r"\bFPS\b", "efe pe ese"),
          (r"\bUTM\b", "u te eme"), (r"\bPOV\b", "pi o vi"), (r"\bISL\b", "i ese ele"), (r"\bSAMU\b", "samu")]


def a_voz(t: str) -> str:
    t = t.replace("«", "").replace("»", "").replace("…", "...")
    t = re.sub(r"\[VERIFICAR[^\]]*\]", "", t)
    for a, b in SIGLAS:
        t = re.sub(a, b, t)
    t = re.sub(r"\d+", lambda m: palabras(int(m.group())), t)
    return re.sub(r"\s+", " ", t).strip()


# ---------------------------------------------------------------- emocion / gesto
def actuacion(i, n_total, e):
    """(emocion, gesto) segun lugar y tono de la escena."""
    if i == 1:
        return ("sorpresa", "senala") if e["fondo"] in ("r", "a") else ("sorpresa", "sorpresa")
    if i == n_total:
        return "feliz", "pulgar"
    if e["fondo"] == "r":
        return "serio", "senala"
    if e["fondo"] == "v" or e["icono"] == "check":
        return "feliz", "explica"
    if e["icono"] == "cruz":
        return "preocupado", "senala"
    if e["icono"] in ("alerta",):
        return "serio", "explica"
    return "neutral", "explica"


def convertir(r):
    n = r["num"]
    esc = r["escenas"]
    out_esc = []
    for i, e in enumerate(esc, 1):
        emo, ges = actuacion(i, len(esc), e)
        ico = ICONO_ESCENA.get((n, i), ICONO.get(e["icono"], ""))
        titulo = TITULO.get((n, i), e["texto"].upper() if len(e["texto"]) <= 26 else e["texto"].upper())
        ultima = i == len(esc)
        sc = {
            "personaje": "camila" if i % 2 == 1 else "pedro",
            "voz": a_voz(e["voz"]),
            "texto": re.sub(r"\s+", " ", e["voz"].replace("…", "...")).strip(),
            "titulo": "" if ultima else titulo,
            "icono": "" if ultima else ico,
            "emocion": emo,
            "gesto": ges,
        }
        fx = FX_ESCENA.get((n, i))
        if fx:
            sc["fx"] = fx
        out_esc.append(sc)
    l1, l2, dest, etq, tag = PORTADA[n]
    cierre = esc[-1]["texto"].upper()
    return {
        "nombre": f"{n:02d}-{r['slug']}",
        "formato": "personajes",
        "reparto": ["camila", "pedro"],
        "fondo": FONDO_REEL.get(n, "obra"),
        "portada": {"linea1": l1, "linea2": l2, "destacado": dest, "etiqueta": etq, "tag": tag},
        "cierre": {"gancho": cierre, "web": "wolfpatrol.cl", "linea": "Despacho a todo Chile · Factura · Precio por volumen"},
        "caption": r["caption"] + "\n" + r["hashtags"],
        "escenas": out_esc,
    }


def validar(g):
    errs = []
    if g["fondo"] not in FONDOS:
        errs.append(f"fondo {g['fondo']}")
    for i, e in enumerate(g["escenas"], 1):
        if e["personaje"] not in g["reparto"]:
            errs.append(f"esc {i}: personaje")
        if e["emocion"] not in EMOCIONES:
            errs.append(f"esc {i}: emocion {e['emocion']}")
        if e["gesto"] not in GESTOS:
            errs.append(f"esc {i}: gesto {e['gesto']}")
        if e["icono"] not in ICONOS:
            errs.append(f"esc {i}: icono {e['icono']}")
        if e.get("fx") and e["fx"] not in FX:
            errs.append(f"esc {i}: fx {e['fx']}")
        if not e["voz"].strip():
            errs.append(f"esc {i}: voz vacia")
        if re.search(r"[\d%·«»\[\]]", e["voz"]):
            errs.append(f"esc {i}: la voz tiene digitos o simbolos: {e['voz']}")
        if len(e["titulo"]) > 30:
            errs.append(f"esc {i}: titulo largo ({len(e['titulo'])}): {e['titulo']}")
    return errs


def main():
    dest = RAIZ / "remotion" / "guiones"
    dest.mkdir(parents=True, exist_ok=True)
    malos = 0
    for r in datos["reels"]:
        g = convertir(r)
        errs = validar(g)
        (dest / f"{g['nombre']}.json").write_text(json.dumps(g, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(("OK  " if not errs else "ERR ") + g["nombre"], f"[{g['fondo']}]", f"{len(g['escenas'])} esc", "; ".join(errs))
        malos += bool(errs)
    sys.exit(1 if malos else 0)


if __name__ == "__main__":
    main()
