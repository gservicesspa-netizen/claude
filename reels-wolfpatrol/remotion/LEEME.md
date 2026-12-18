# Reels en tu proyecto Remotion (wolfpatrol-video)

`guiones/NN-slug.json` = los 20 reels en formato `"personajes"` (Camila y Pedro se alternan; Camila abre).

## Usar
```powershell
cd "C:\Users\Gustavo\Desktop\reels duet\claude\reels-wolfpatrol"
git pull
.\remotion\renderizar-reels.ps1 -Reel 1 -SinVoz     # prueba rapida sin voz
.\remotion\renderizar-reels.ps1 -Reel 1             # con voz clonada (VoxCPM2)
.\remotion\renderizar-reels.ps1 -Todos              # los 20
```
Los videos quedan en `...\wolfpatrol-video\out\NN-slug.mp4`.

## Decisiones de la conversion
- `voz`: sin digitos ni simbolos (numeros en palabras, 131 = "uno, tres, uno", EPP = "e pe pe").
- `texto`: la misma frase con digitos, para el subtitulo.
- Fondos: calor (1,2,3,15), incendio (16), taller (7,8,10,19,20), el resto obra.
- Solo se usan iconos y fx que ya existen en tu proyecto (reloj, ojo, chispa, escudo, check, despeja, fuego, careta, extintor; fx chispas/impacto).
- Los reels 9 y 20 pensaban usar fotos/clips propios; en este formato quedan solo con personajes.

## Si algo falla
Pega el error de `build.ps1`. Para mas iconos, pega la salida de:
`Select-String "name ===|case '" src\pieces.tsx`
