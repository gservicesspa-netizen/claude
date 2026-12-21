# -*- coding: utf-8 -*-
"""
Genera con VoxCPM2 (tu voz clonada, local, sin tokens) un audio por ESCENA para los 20 reels.
Deja los archivos en  assets\\voz\\NN\\NN-SS.wav  y generar-videos.ps1 los usa solo.

Se usa con el Python del entorno de VoxCPM, igual que voz.py:
    C:\\Users\\Gustavo\\VoxCPM\\.venv\\Scripts\\python.exe herramientas\\voces-lote.py --reel 1
    C:\\Users\\Gustavo\\VoxCPM\\.venv\\Scripts\\python.exe herramientas\\voces-lote.py --personaje pedro
    C:\\Users\\Gustavo\\VoxCPM\\.venv\\Scripts\\python.exe herramientas\\voces-lote.py   (los 20, voz de camila)

Reanuda solo: si un audio ya existe, lo salta (usa --rehacer para volver a generarlo).
Misma configuracion de voz que wolfpatrol-video\\voz.py (CFG, pasos, semilla, personajes.json).
"""
import argparse, json, re, sys
from pathlib import Path

import numpy as np
import soundfile as sf

RAIZ = Path(__file__).resolve().parent.parent
DESKTOP = Path.home() / "Desktop"
PERSONAJES_POR_DEFECTO = DESKTOP / "videos instagram" / "wolfpatrol-video" / "personajes.json"
AUDIO_BASE = Path.home() / "VoxCPM" / "mis_voces" / "mi-voz.wav"
CFG, PASOS, SEMILLA = 2.0, 10, 42          # igual que voz.py

PRONUNCIA = [  # lo que VoxCPM debe leer tal cual se pronuncia
    (r"\b131\b", "uno, tres, uno"), (r"\bEPP\b", "e pe pe"), (r"\bUV\b", "u ve"), (r"\bFPS\b", "efe pe ese"),
    (r"\bUTM\b", "u te eme"), (r"\bPOV\b", "pi o vi"), (r"\bISL\b", "i ese ele"), (r"\bSAMU\b", "samu"),
]


def para_voz(t: str) -> str:
    t = t.replace("«", "").replace("»", "")
    t = re.sub(r"\[VERIFICAR[^\]]*\]", "", t)
    for a, b in PRONUNCIA:
        t = re.sub(a, b, t)
    return t.strip()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--reel", type=int, nargs="*", help="numeros de reel (por defecto todos)")
    ap.add_argument("--personaje", default="auto", help="'auto' (por defecto): cada escena usa el personaje de remotion\\guiones (camila = voz femenina, pedro = tu voz). O una clave fija de personajes.json (pedro, camila, joaquin)")
    ap.add_argument("--personajes", default=str(PERSONAJES_POR_DEFECTO), help="ruta a personajes.json")
    ap.add_argument("--rehacer", action="store_true")
    a = ap.parse_args()

    datos = json.load(open(RAIZ / "reels.json", encoding="utf-8-sig"))
    voces = {}
    pj = Path(a.personajes)
    if pj.is_file():
        voces = json.load(open(pj, encoding="utf-8-sig"))
    else:
        print(f"AVISO: no encuentro {pj}. Se usara la voz base {AUDIO_BASE}")
    def cfg_voz(clave):
        """(v, ref_v, hay_ref) para un personaje; avisa una sola vez si falta algo."""
        v = voces.get(clave)
        if clave not in voces:
            print(f"AVISO: '{clave}' no esta en personajes.json; se usa la voz base.")
        ref_v = ((v or {}).get("ref") or "").strip()
        hay_ref = bool(ref_v) and Path(ref_v).is_file()
        if not v and not AUDIO_BASE.is_file():
            print(f"No encuentro la voz base: {AUDIO_BASE}"); sys.exit(1)
        if v and ref_v and not hay_ref:
            print(f"AVISO: no existe la referencia de {clave}: {ref_v} (solo se usara la descripcion; puede salir inestable)")
        return v, ref_v, hay_ref

    def personajes_de(r):
        """Lista de personaje por escena (indice = posicion de la escena en reels.json)."""
        n = len(r["escenas"])
        if a.personaje != "auto":
            return [a.personaje] * n
        g = RAIZ / "remotion" / "guiones" / f"{r['num']:02d}-{r['slug']}.json"
        if g.is_file():
            esc = json.load(open(g, encoding="utf-8-sig")).get("escenas", [])
            if len(esc) == n:
                return [(x.get("personaje") or "camila") for x in esc]
            print(f"AVISO: reel {r['num']:02d}: el guion de remotion tiene {len(esc)} escenas y reels.json {n}; se alternan camila/pedro.")
        else:
            print(f"AVISO: no existe {g}; se alternan camila (impares) y pedro (pares).")
        return ["camila" if i % 2 == 0 else "pedro" for i in range(n)]

    _cache = {}
    def voz_de(clave):
        if clave not in _cache:
            _cache[clave] = cfg_voz(clave)
        return _cache[clave]

    reels = [r for r in datos["reels"] if not a.reel or r["num"] in a.reel]
    pendientes = 0
    for r in reels:
        for e in r["escenas"]:
            if (e.get("voz") or "").strip():
                if a.rehacer or not (RAIZ / "assets" / "voz" / f"{r['num']:02d}" / f"{r['num']:02d}-{e['n']:02d}.wav").exists():
                    pendientes += 1
    if not pendientes:
        print("Nada que generar (todo existe). Usa --rehacer para volver a hacerlo."); return

    from voxcpm import VoxCPM
    print("Cargando VoxCPM2...")
    model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
    sr = model.tts_model.sample_rate

    for r in reels:
        carpeta = RAIZ / "assets" / "voz" / f"{r['num']:02d}"
        carpeta.mkdir(parents=True, exist_ok=True)
        pers = personajes_de(r)
        print(f"\n=== Reel {r['num']:02d}: {r['tema']}  (voces: {a.personaje if a.personaje != 'auto' else ' '.join(sorted(set(pers)))})")
        trozos = {}
        for i, e in enumerate(r["escenas"]):
            frase = para_voz(e.get("voz") or "")
            if not frase:
                continue
            destino = carpeta / f"{r['num']:02d}-{e['n']:02d}.wav"
            if destino.exists() and not a.rehacer:
                print(f"  [{e['n']}] ya existe, se salta")
                continue
            print(f"  [{e['n']}] ({pers[i]}) {frase}")
            v, ref_v, hay_ref = voz_de(pers[i])
            if v:
                texto = frase if hay_ref else f"{v.get('estilo', '')}{frase}"
                kw = dict(text=texto, cfg_value=CFG, inference_timesteps=PASOS, seed=int(v.get("semilla", SEMILLA)))
                if hay_ref:
                    kw["reference_wav_path"] = ref_v
                    if (v.get("transcripcion") or "").strip():
                        kw["prompt_wav_path"] = ref_v
                        kw["prompt_text"] = v["transcripcion"].strip()
            else:
                kw = dict(text=frase, reference_wav_path=str(AUDIO_BASE), cfg_value=CFG, inference_timesteps=PASOS, seed=SEMILLA)
            w = np.asarray(model.generate(**kw), dtype=np.float32).flatten()
            nz = np.nonzero(w)[0]
            if len(nz):
                w = w[nz[0]: nz[-1] + 1]
            trozos[destino] = w
        if trozos:
            # mismo volumen en todas las escenas del reel (pico comun)
            pico = max(float(np.max(np.abs(w))) for w in trozos.values()) or 1.0
            for destino, w in trozos.items():
                sf.write(str(destino), w * (0.89 / pico), sr, subtype="PCM_16")
            print(f"  -> {len(trozos)} audio(s) en {carpeta}")
    print("\nListo. Ahora: .\\generar-videos.ps1 -Reel N  (usa estos audios automaticamente)")


if __name__ == "__main__":
    main()
