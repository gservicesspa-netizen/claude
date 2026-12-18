# Copia los guiones de los 20 reels a tu proyecto wolfpatrol-video y los renderiza con build.ps1
# Uso:  .\remotion\renderizar-reels.ps1 -Reel 1            (un reel)
#       .\remotion\renderizar-reels.ps1 -Reel 1,2,3        (varios)
#       .\remotion\renderizar-reels.ps1 -Todos             (los 20)
#       .\remotion\renderizar-reels.ps1 -SoloCopiar        (solo copia los json)
#       agregar -SinVoz para probar rapido sin generar la voz
param(
  [int[]]$Reel,
  [switch]$Todos,
  [switch]$SoloCopiar,
  [switch]$SinVoz,
  [string]$Proyecto = "$env:USERPROFILE\Desktop\videos instagram\wolfpatrol-video"
)
$ErrorActionPreference = 'Stop'
$aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
$orig = Join-Path $aqui 'guiones'
if (-not (Test-Path $Proyecto)) { Write-Host "No encuentro el proyecto: $Proyecto" -ForegroundColor Red; exit 1 }
$dest = Join-Path $Proyecto 'guiones'
if (-not (Test-Path $dest)) { New-Item -ItemType Directory -Path $dest | Out-Null }

$archivos = Get-ChildItem -Path (Join-Path $orig '*.json') | Sort-Object Name
if (-not $Todos -and -not $Reel -and -not $SoloCopiar) { Write-Host "Indica -Reel N, -Todos o -SoloCopiar" -ForegroundColor Yellow; exit 1 }
if ($Reel) { $archivos = $archivos | Where-Object { $n = [int]($_.Name.Substring(0,2)); $Reel -contains $n } }

foreach ($a in $archivos) { Copy-Item $a.FullName (Join-Path $dest $a.Name) -Force }
Write-Host ("Copiados {0} guion(es) a {1}" -f $archivos.Count, $dest) -ForegroundColor Green
if ($SoloCopiar) { exit 0 }

Push-Location $Proyecto
try {
  foreach ($a in $archivos) {
    Write-Host ("`n=== Renderizando {0} ===" -f $a.BaseName) -ForegroundColor Cyan
    if ($SinVoz) { & .\build.ps1 -Guion ("guiones\" + $a.Name) -SinVoz }
    else { & .\build.ps1 -Guion ("guiones\" + $a.Name) }
    if (Test-Path ("out\" + $a.BaseName + ".mp4")) { Write-Host ("OK -> out\" + $a.BaseName + ".mp4") -ForegroundColor Green }
    else { Write-Host ("No se genero out\" + $a.BaseName + ".mp4") -ForegroundColor Red }
  }
} finally { Pop-Location }
