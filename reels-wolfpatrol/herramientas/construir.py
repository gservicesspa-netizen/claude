# -*- coding: utf-8 -*-
"""Genera reels.json, guiones (.md), hojas de recursos (.png) y sonidos sinteticos (.wav) a partir de datos.py.
Uso:  python3 herramientas/construir.py
Solo usa Pillow y la libreria estandar. No llama a ninguna API."""
import json, math, os, random, struct, wave, sys
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from datos import MARCA, REELS, DESCARGO_SALUD  # noqa: E402

ANIM = {
    "punch": "golpe de zoom (entra grande y se asienta)", "zi": "zoom lento hacia adentro",
    "zo": "zoom lento hacia afuera", "pl": "paneo a la izquierda", "pr": "paneo a la derecha", "fix": "plano fijo",
}
EXT = {"foto": "jpg", "clip": "mp4"}
SFX = {
    "whoosh": "paso rapido / transicion", "golpe": "golpe grave (impacto de texto)", "ding": "campanita (punto cumplido)",
    "impacto": "impacto seco (objeto contra objeto)", "sirena": "sirena corta (alerta)", "tictac": "tic-tac de reloj",
}


def preparar():
    reels = []
    for r in REELS:
        r = json.loads(json.dumps(r))
        t = 0.0
        for i, e in enumerate(r["escenas"], 1):
            # duracion realista: lo que dura la voz (~2,9 palabras/s con voz de Windows) + respiro
            e["dur"] = round(max(e["dur"], len(e["voz"].split()) / 2.9 + 0.3), 1)
            archivos = []
            for k, a in enumerate(e["assets"], 1):
                tipo, desc = a.split(":", 1)
                archivos.append({"tipo": tipo, "desc": desc.strip(), "archivo": f"{r['num']:02d}-{i:02d}-{k}-{tipo}"})
            e["assets"] = archivos
            e["n"] = i
            e["t0"] = round(t, 1)
            t += e["dur"]
            e["t1"] = round(t, 1)
        r["duracion"] = round(t, 1)
        palabras = sum(len(e["voz"].split()) for e in r["escenas"])
        r["palabras"] = palabras
        r["ritmo"] = round(palabras / t, 2)
        reels.append(r)
    return reels


# ------------------------------------------------------------------ JSON
def escribir_json(reels):
    with open(os.path.join(RAIZ, "reels.json"), "w", encoding="utf-8") as f:
        json.dump({"marca": MARCA, "descargo_salud": DESCARGO_SALUD, "reels": reels}, f, ensure_ascii=False, indent=1)


# ------------------------------------------------------------------ MD
def md_guion(r):
    L = []
    L.append(f"# Reel {r['num']:02d} · {r['tema']}\n")
    L.append(f"- **Serie:** {r['serie']}  \n- **Objetivo:** {r['objetivo']}  \n- **Duración:** ~{r['duracion']:.0f} s (la voz puede alargarla un poco)  \n"
             f"- **CTA único:** {r['cta']}  \n- **Cuándo publicar:** {r['urgencia']}  \n- **Plataforma:** Instagram Reels / TikTok / Shorts, 9:16, español neutro latino\n")
    L.append("## 5 hooks (el ★ es el que usa el guion)\n")
    L.append("| # | Tipo | Hook verbal (<12 palabras) | Texto en pantalla | Hook visual |\n|---|---|---|---|---|")
    for i, h in enumerate(r["hooks"], 1):
        L.append(f"| {i}{' ★' if i == 1 else ''} | {h['tipo']} | {h['verbal']} | {h['pantalla']} | {h['visual']} |")
    L.append("\n## Guion\n")
    L.append("| Tiempo | Lo que se dice | Lo que se ve (toma / B-roll) | Texto en pantalla |\n|---|---|---|---|")
    for e in r["escenas"]:
        vis = []
        for a in e["assets"]:
            vis.append(f"[{a['tipo'].upper()}] {a['desc']} (`{a['archivo']}`)")
        if not vis:
            vis.append("Tarjeta de texto sobre fondo de color (sin material externo)")
        vis.append(f"Animación: {ANIM[e['anim']]}")
        if e["icono"]:
            vis.append(f"Icono: {e['icono']}")
        if e["sfx"]:
            vis.append(f"Sonido: {e['sfx']}")
        texto = e["texto"] + (f" / _{e['sub']}_" if e["sub"] else "")
        L.append(f"| {e['t0']:.1f}–{e['t1']:.1f} s | {e['voz']} | {'<br>'.join(vis)} | {texto} |")
    L.append(f"\nPalabras habladas: {r['palabras']} · ritmo {r['ritmo']} palabras/s (estimado con voz de Windows; al renderizar, cada escena dura lo que dura su voz).\n")
    L.append("## Caption\n")
    L.append(r["caption"].replace("\n", "  \n") + "\n")
    L.append(f"**Hashtags (5):** {r['hashtags']}\n")
    L.append(f"**Portada:** «{r['portada']}»\n")
    L.append(f"**Variante con otro ángulo:** {r['variante']}\n")
    if r["verificar"]:
        L.append("## [VERIFICAR] antes de publicar\n")
        for v in r["verificar"]:
            L.append(f"- {v}")
        L.append("")
    L.append("## Revisión final\n")
    L.append("- [ ] El hook funciona sin sonido (texto en pantalla grande en el segundo 0)\n- [ ] Cambio visual cada 2–3 s\n"
             "- [ ] El final cumple lo que prometió el hook\n- [ ] Un solo CTA\n- [ ] Texto dentro de la zona segura (no tapar abajo ni a la derecha)\n"
             "- [ ] Música/audio de tendencia añadido DENTRO de la app de Instagram (derechos)\n")
    return "\n".join(L)


# ------------------------------------------------------------------ dibujo (mismo diseno que el .ps1)
def fnt(px, bold=True):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, int(px))
    return ImageFont.load_default()


def hexrgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def limpiar(t):
    """Quita emojis (la fuente de la hoja no los dibuja)."""
    return "".join(ch for ch in t if ord(ch) < 0x2300 or ch in "«»–—·…☐").replace("  ", " ")


def envolver(d, texto, font, ancho):
    texto = limpiar(texto).replace("\n", " ").replace(" · ", "\u00a0·\u00a0")
    palabras, lineas, cur = texto.split(" "), [], ""
    for p in palabras:
        prueba = (cur + " " + p).strip()
        if d.textlength(prueba, font=font) <= ancho or not cur:
            cur = prueba
        else:
            lineas.append(cur)
            cur = p
    if cur:
        lineas.append(cur)
    return lineas


def icono(d, nombre, cx, cy, s, col):
    w = max(10, int(s * 0.09))
    r = s / 2
    if nombre == "alerta":
        pts = [(cx, cy - r), (cx + r * 0.95, cy + r * 0.8), (cx - r * 0.95, cy + r * 0.8)]
        d.line(pts + [pts[0]], fill=col, width=w, joint="curve")
        d.line([(cx, cy - r * 0.25), (cx, cy + r * 0.28)], fill=col, width=w)
        d.ellipse([cx - w * 0.6, cy + r * 0.45 - w * 0.6, cx + w * 0.6, cy + r * 0.45 + w * 0.6], fill=col)
    elif nombre == "check":
        d.line([(cx - r * 0.7, cy), (cx - r * 0.2, cy + r * 0.55), (cx + r * 0.75, cy - r * 0.55)], fill=col, width=w + 6, joint="curve")
    elif nombre == "cruz":
        d.line([(cx - r * 0.6, cy - r * 0.6), (cx + r * 0.6, cy + r * 0.6)], fill=col, width=w + 6)
        d.line([(cx + r * 0.6, cy - r * 0.6), (cx - r * 0.6, cy + r * 0.6)], fill=col, width=w + 6)
    elif nombre == "sol":
        d.ellipse([cx - r * 0.38, cy - r * 0.38, cx + r * 0.38, cy + r * 0.38], fill=col)
        for k in range(8):
            a = k * math.pi / 4
            d.line([(cx + math.cos(a) * r * 0.58, cy + math.sin(a) * r * 0.58), (cx + math.cos(a) * r * 0.95, cy + math.sin(a) * r * 0.95)], fill=col, width=w)
    elif nombre == "reloj":
        d.ellipse([cx - r * 0.85, cy - r * 0.85, cx + r * 0.85, cy + r * 0.85], outline=col, width=w)
        d.line([(cx, cy), (cx, cy - r * 0.55)], fill=col, width=w)
        d.line([(cx, cy), (cx + r * 0.38, cy + r * 0.2)], fill=col, width=w)
    elif nombre == "gota":
        d.ellipse([cx - r * 0.5, cy - r * 0.05, cx + r * 0.5, cy + r * 0.95], fill=col)
        d.polygon([(cx, cy - r * 0.95), (cx - r * 0.47, cy + r * 0.3), (cx + r * 0.47, cy + r * 0.3)], fill=col)


def tarjeta(e, W=1080, H=1920):
    """Misma maquetacion que Dibujar-Tarjeta del .ps1 (la fuente real del video es Impact)."""
    col = MARCA["colores"]
    bg = hexrgb(col[e["fondo"]])
    amarillo = e["fondo"] == "a"
    im = Image.new("RGB", (W, H), bg)
    d = ImageDraw.Draw(im)
    tinta = hexrgb(col["c"]) if amarillo else (255, 255, 255)
    acento = hexrgb(col["c"]) if amarillo else hexrgb(col["a"])
    if e["fondo"] == "n":
        acento = (255, 255, 255)
    d.rectangle([0, 0, W, 28], fill=hexrgb(col["n"]) if e["fondo"] != "n" else hexrgb(col["c"]))
    f = fnt(44)
    marca = f"{MARCA['nombre']} · {MARCA['web']}"
    d.text(((W - d.textlength(marca, font=f)) / 2, 110), marca, font=f, fill=tinta + (0,) if False else tinta)
    top = 640
    if e["icono"]:
        icono(d, e["icono"], W / 2, 430, 280, acento)
    else:
        top = 470
    caja_w, caja_h = 840, 1330 - top
    texto = e["texto"].upper()
    px = 170
    while px > 56:
        font = fnt(px)
        lineas = envolver(d, texto, font, caja_w)
        if len(lineas) * px * 1.08 <= caja_h and all(d.textlength(l, font=font) <= caja_w for l in lineas):
            break
        px -= 6
    font = fnt(px)
    lineas = envolver(d, texto, font, caja_w)
    alto = len(lineas) * px * 1.08
    y = top + (caja_h - alto) / 2
    for l in lineas:
        d.text(((W - d.textlength(l, font=font)) / 2, y), l, font=font, fill=tinta)
        y += px * 1.08
    if e["sub"]:
        fs = fnt(54, bold=False)
        ys = 1360
        for l in envolver(d, e["sub"], fs, 820)[:3]:
            d.text(((W - d.textlength(l, font=fs)) / 2, ys), l, font=fs, fill=acento)
            ys += 68
    return im


def hoja(r):
    ANCHO, M, GAP, COLS = 2600, 60, 30, 5
    cw = (ANCHO - 2 * M - GAP * (COLS - 1)) // COLS
    th = int(cw * 16 / 9)
    f_t, f_h, f_b, f_s = fnt(66), fnt(34), fnt(26, False), fnt(23, False)
    medida = Image.new("RGB", (10, 10))
    md = ImageDraw.Draw(medida)

    bloques = []
    for e in r["escenas"]:
        lin = [("h", f"ESCENA {e['n']} · {e['t0']:.1f}–{e['t1']:.1f} s", (20, 20, 20))]
        for t in envolver(md, f"Animación: {ANIM[e['anim']]}", f_s, cw):
            lin.append(("s", t, (60, 60, 60)))
        for t in envolver(md, f"Voz: «{e['voz']}»", f_b, cw - 10):
            lin.append(("b", t, (0, 0, 0)))
        if e["sfx"]:
            lin.append(("s", f"Sonido: {e['sfx']}.wav", (60, 60, 60)))
        if e["icono"]:
            lin.append(("s", f"Icono: {e['icono']}", (60, 60, 60)))
        for a in e["assets"]:
            for j, t in enumerate(envolver(md, f"☐ {a['tipo'].upper()} {a['archivo']}: {a['desc']}", f_s, cw)):
                lin.append(("a", t, (170, 60, 0)))
        if not e["assets"]:
            lin.append(("s", "Solo tarjeta de texto", (90, 90, 90)))
        bloques.append(lin)

    def alto_lin(k):
        return {"h": 42, "s": 32, "b": 34, "a": 30}[k]

    filas = [bloques[i:i + COLS] for i in range(0, len(bloques), COLS)]
    altos = [th + 20 + max(sum(alto_lin(k) for k, _, _ in b) for b in fila) + 30 for fila in filas]

    pie = []
    pie.append(("Caption", r["caption"]))
    pie.append(("Hashtags", r["hashtags"]))
    pie.append(("Portada", "«" + r["portada"] + "»"))
    pie.append(("Variante", r["variante"]))
    if r["verificar"]:
        pie.append(("[VERIFICAR]", " · ".join(r["verificar"])))
    pie_lineas = []
    for k, v in pie:
        for i, t in enumerate(envolver(md, f"{k}: {v}", f_b, ANCHO - 2 * M)):
            pie_lineas.append(t)
        pie_lineas.append("")
    cab_h = 230
    H = cab_h + sum(altos) + 40 + len(pie_lineas) * 34 + 130
    im = Image.new("RGB", (ANCHO, H), (245, 242, 235))
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, ANCHO, cab_h - 30], fill=hexrgb(MARCA["colores"]["c"]))
    titulo = f"HOJA DE RECURSOS · REEL {r['num']:02d} · {r['tema'].upper()}"
    tpx = 66
    while tpx > 30 and d.textlength(titulo, font=fnt(tpx)) > ANCHO - 2 * M:
        tpx -= 2
    d.text((M, 28), titulo, font=fnt(tpx), fill=(255, 255, 255))
    meta = f"Serie: {r['serie']}   |   Objetivo: {r['objetivo']}   |   Duración ~{r['duracion']:.0f} s   |   CTA: {r['cta']}"
    d.text((M, 120), meta, font=f_h, fill=hexrgb(MARCA["colores"]["a"]))
    d.text((M, 168), f"Publicar: {r['urgencia']}   |   Carpeta de material: assets/{r['num']:02d}/   |   Guion: guiones/{r['num']:02d}-{r['slug']}.md", font=f_b, fill=(220, 220, 220))
    y = cab_h
    for fila, alto in zip(filas, altos):
        for c, (e, lin) in enumerate(zip(r["escenas"][filas.index(fila) * COLS:], fila)):
            x = M + c * (cw + GAP)
            mini = tarjeta(e).resize((cw, th), Image.LANCZOS)
            im.paste(mini, (x, y))
            d.rectangle([x, y, x + cw, y + th], outline=(0, 0, 0), width=2)
            yy = y + th + 14
            for k, t, colr in lin:
                fo = {"h": f_h, "s": f_s, "b": f_b, "a": f_s}[k]
                d.text((x, yy), t, font=fo, fill=colr)
                yy += alto_lin(k)
        y += alto
    y += 10
    d.line([(M, y), (ANCHO - M, y)], fill=(0, 0, 0), width=3)
    y += 20
    for t in pie_lineas:
        d.text((M, y), t, font=f_b, fill=(0, 0, 0))
        y += 34
    d.text((M, H - 80), "Archivos: ponlos en assets/" + f"{r['num']:02d}/ con ese nombre exacto (.jpg/.png para foto, .mp4 para clip). Si falta alguno, el render usa tarjeta de texto.", font=f_b, fill=(90, 90, 90))
    return im


def hoja_comun():
    W, Hh = 2600, 1500
    im = Image.new("RGB", (W, Hh), (245, 242, 235))
    d = ImageDraw.Draw(im)
    d.text((60, 40), "HOJA COMÚN · PALETA, ICONOS, SONIDOS Y CARPETAS", font=fnt(64), fill=(0, 0, 0))
    x = 60
    for k, h in MARCA["colores"].items():
        d.rectangle([x, 150, x + 200, 330], fill=hexrgb(h), outline=(0, 0, 0), width=3)
        d.text((x, 340), f"{k}  {h}", font=fnt(28), fill=(0, 0, 0))
        x += 230
    d.text((60, 410), "ICONOS (se dibujan solos, no hay que descargarlos)", font=fnt(40), fill=(0, 0, 0))
    x = 60
    for n in ("alerta", "check", "cruz", "sol", "reloj", "gota"):
        d.rectangle([x, 480, x + 360, 840], fill=hexrgb(MARCA["colores"]["c"]))
        icono(d, n, x + 180, 640, 240, hexrgb(MARCA["colores"]["a"]))
        d.text((x + 20, 850), n, font=fnt(34), fill=(0, 0, 0))
        x += 400
    d.text((60, 930), "SONIDOS (ya incluidos en assets/sfx/, sintetizados: sin derechos)", font=fnt(40), fill=(0, 0, 0))
    yy = 1000
    for k, v in SFX.items():
        d.text((60, yy), f"{k}.wav  →  {v}", font=fnt(30, False), fill=(0, 0, 0))
        yy += 44
    d.text((1300, 930), "CARPETAS", font=fnt(40), fill=(0, 0, 0))
    txt = ["assets/NN/  → fotos y clips de cada reel (nombres en su hoja)", "assets/sfx/ → sonidos (ya vienen)", "assets/musica/ → (opcional) un .mp3 tuyo con licencia",
           "salida/NN-slug/ → escenas, voz y el .mp4 final", "Música de tendencia: se agrega DENTRO de Instagram al publicar."]
    yy = 1000
    for t in txt:
        d.text((1300, yy), t, font=fnt(28, False), fill=(0, 0, 0))
        yy += 52
    return im


# ------------------------------------------------------------------ sonidos sinteticos
def wav(nombre, muestras, sr=44100):
    ruta = os.path.join(RAIZ, "assets", "sfx", nombre + ".wav")
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with wave.open(ruta, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(b"".join(struct.pack("<h", max(-32767, min(32767, int(s * 32767)))) for s in muestras))


def sonidos():
    sr = 44100
    random.seed(7)

    def n(sec):
        return int(sr * sec)
    # whoosh: ruido filtrado con barrido
    m, prev = [], 0.0
    N = n(0.45)
    for i in range(N):
        t = i / N
        a = 0.5 * math.sin(math.pi * t) ** 2
        alpha = 0.05 + 0.6 * t
        prev = prev + alpha * ((random.random() * 2 - 1) - prev)
        m.append(prev * a * 1.8)
    wav("whoosh", m)
    # golpe grave
    wav("golpe", [math.sin(2 * math.pi * (110 - 70 * (i / n(0.4))) * i / sr) * math.exp(-i / sr * 9) * 0.95 for i in range(n(0.4))])
    # ding
    wav("ding", [(math.sin(2 * math.pi * 1320 * i / sr) + 0.4 * math.sin(2 * math.pi * 1980 * i / sr)) * math.exp(-i / sr * 7) * 0.4 for i in range(n(0.6))])
    # impacto seco
    wav("impacto", [((random.random() * 2 - 1) * math.exp(-i / sr * 40) * 0.7 + math.sin(2 * math.pi * 90 * i / sr) * math.exp(-i / sr * 12) * 0.7) for i in range(n(0.35))])
    # sirena corta
    m = []
    for i in range(n(1.4)):
        t = i / sr
        f = 700 + 350 * (1 if int(t * 3.5) % 2 == 0 else 0)
        m.append(math.sin(2 * math.pi * f * t) * 0.35 * min(1, t * 20) * min(1, (1.4 - t) * 20))
    wav("sirena", m)
    # tic-tac (5 s, un click por segundo)
    m = [0.0] * n(5.0)
    for s in range(5):
        for i in range(n(0.04)):
            m[n(s) + i] += (random.random() * 2 - 1) * math.exp(-i / sr * 120) * 0.6
    wav("tictac", m)


def verificar_md(reels):
    L = ["# Pendientes [VERIFICAR] antes de publicar\n", "Revisa cada punto con una fuente oficial o con tu prevencionista. Nada de esto se inventó, pero algunos datos vienen de tus reels anteriores y pueden haber cambiado.\n"]
    for r in reels:
        if r["verificar"]:
            L.append(f"## Reel {r['num']:02d} · {r['tema']}")
            for v in r["verificar"]:
                L.append(f"- [ ] {v}")
            L.append("")
    L.append("## Para todos los reels de salud (1, 3, 11, 17)\n- [ ] " + DESCARGO_SALUD + " debe verse en pantalla o en el caption.\n")
    return "\n".join(L)


def main():
    reels = preparar()
    escribir_json(reels)
    os.makedirs(os.path.join(RAIZ, "guiones"), exist_ok=True)
    os.makedirs(os.path.join(RAIZ, "hojas"), exist_ok=True)
    for r in reels:
        base = f"{r['num']:02d}-{r['slug']}"
        with open(os.path.join(RAIZ, "guiones", base + ".md"), "w", encoding="utf-8") as f:
            f.write(md_guion(r))
        hoja(r).save(os.path.join(RAIZ, "hojas", base + ".png"), optimize=True)
        print("ok", base, f"{r['duracion']}s", f"ritmo {r['ritmo']}")
    with open(os.path.join(RAIZ, "verificar.md"), "w", encoding="utf-8") as f:
        f.write(verificar_md(reels))
    hoja_comun().save(os.path.join(RAIZ, "hojas", "00-hoja-comun.png"), optimize=True)
    sonidos()
    print("listo")


if __name__ == "__main__":
    main()
