# Reels @wolfpatrolchile · pack de 20 videos

20 guiones + 20 hojas de recursos + un script de PowerShell que genera los videos **en tu PC, sin internet y sin tokens**.

```
reels.json               ← los 20 reels en datos (lo lee el script)
generar-videos.ps1       ← genera los .mp4 en Windows
guiones/NN-*.md          ← guion de cada reel: 5 hooks, tabla de tiempos, caption, portada, variante
hojas/NN-*.png           ← 1 hoja por reel: cada escena con su animación, voz, sonido y archivos que usa
hojas/00-hoja-comun.png  ← paleta, iconos, sonidos y carpetas
assets/sfx/*.wav         ← 6 sonidos ya incluidos (sintetizados, sin derechos)
assets/NN/               ← aquí van tus fotos/clips de cada reel (opcional, nombres en su hoja)
calendario.md            ← orden y horarios de publicación
verificar.md             ← datos a confirmar antes de publicar
herramientas/            ← datos.py + construir.py (regeneran guiones, hojas y reels.json)
```

## Cuando actives el PC principal

Requisitos (una sola vez, todo gratis y local):
1. **Windows 10/11.** PowerShell 5.1 ya viene instalado.
2. **ffmpeg:** en PowerShell `winget install Gyan.FFmpeg` y abre una consola nueva.
3. **Una voz en español de Windows** (Helena, Sabina, Pablo o Raúl). Si no hay: Configuración → Hora e idioma → Idioma y región → añade Español. Sin voz, usa `-SinVoz`.

Pasos:
```powershell
cd ruta\a\reels-wolfpatrol
Set-ExecutionPolicy -Scope Process Bypass      # solo para esta ventana
.\generar-videos.ps1 -Reel 1 -SoloTarjetas     # prueba rápida: dibuja las tarjetas en salida\
.\generar-videos.ps1 -Reel 1                   # primer video completo
.\generar-videos.ps1                           # los 20, cada escena con su personaje
```
Resultado: `salida\NN-slug\NN-slug.mp4` (1080×1920, 30 fps) + `portada.png`.

Opciones: `-Reel 1,4,9` · `-SinVoz` · `-ListarVoces` · `-Voz Sabina` · `-Velocidad 2` (voz más rápida) · `-Musica ruta.mp3` · `-Rehacer`.

## Voz clonada (VoxCPM2, local, sin tokens)
Usa el mismo VoxCPM y `personajes.json` de `videos instagram\wolfpatrol-video`. Un audio por escena:
```powershell
& "C:\Users\Gustavo\VoxCPM\.venv\Scripts\python.exe" herramientas\voces-lote.py --reel 1          # auto: camila (voz femenina) y pedro (tu voz) segun el guion
& "C:\Users\Gustavo\VoxCPM\.venv\Scripts\python.exe" herramientas\voces-lote.py --personaje pedro  # tu voz
& "C:\Users\Gustavo\VoxCPM\.venv\Scripts\python.exe" herramientas\voces-lote.py                     # los 20, cada escena con su personaje
.\generar-videos.ps1 -Reel 1 -Rehacer     # usa assets\voz\NN\NN-SS.wav si existe; si no, la voz de Windows
```
Por defecto (`--personaje auto`) cada escena usa el personaje de `remotion\guiones\NN-slug.json`: **camila** = voz femenina, **pedro** = tu voz. Con `--personaje pedro` (o camila) fuerzas una sola voz.
Reanuda solo (salta los audios ya hechos; `--rehacer` los repite). `-UsarVozWindows` ignora los clonados.

## Mejorar la calidad
- Sin fotos ni clips los videos salen **solo con tarjetas de texto animadas** (funcionales pero simples).
- Para subir el nivel, mira la hoja del reel y guarda cada foto/clip en `assets\NN\` con el **nombre exacto** (`04-02-1-clip.mp4`, `04-03-1-foto.jpg`). Se detectan solos al volver a ejecutar con `-Rehacer`. Las fotos de tu catálogo en wolfpatrol.cl sirven.
- Reels que **necesitan grabarse**: 4 (prueba del casco con Sandi), 9 (foto montada con 3 errores), 20 (tu bodega). El resto funciona con catálogo o solo texto.
- Música: déjala **sin poner** y añade el audio de tendencia **dentro de Instagram** al publicar (derechos).

## Qué se probó y qué no
- Probado aquí: sintaxis del `.ps1`, lectura de `reels.json`, construcción de comandos, animaciones/fondos foto/clip, sonidos, unión de escenas y música con ffmpeg (corrida real con tarjetas de prueba).
- **No pudo probarse aquí (no hay Windows):** el dibujo de tarjetas con `System.Drawing` y la voz de `System.Speech`. Por eso el primer paso es `-Reel 1 -SoloTarjetas`. Si algo falla, pásame el mensaje de error.
- La voz de Windows suena robótica. Si no te convence, graba tu voz en el celular y dime: se puede añadir ese modo.

## Cómo está pensado para alcance y seguidores
Cada reel aplica lo que mostraron tus métricas: gancho con texto grande en el segundo 0, cambio visual cada ~2,5 s, 18–27 s, **un solo CTA** (mandar, guardar, comentar o seguir), series con nombre y producto solo como cierre suave. Publica **1–2 por día, nunca en ráfaga**, y responde cada comentario en la primera hora.
