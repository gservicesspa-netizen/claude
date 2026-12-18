<#
.SYNOPSIS
  Genera los 20 reels de Wolf Patrol en tu PC, 100% local (sin API, sin tokens).

.DESCRIPTION
  Lee reels.json y, por cada reel:
    1. Dibuja cada escena como tarjeta 1080x1920 (System.Drawing, viene con Windows).
    2. Locuta el guion con la voz en espanol de Windows (System.Speech, sin internet).
    3. Anima y une todo con ffmpeg (zoom, paneo, golpe de zoom, sonidos, musica opcional).
  Si en assets\NN\ existen las fotos/clips de la hoja del reel, los usa de fondo.
  Si no existen, usa tarjetas de texto: el video igual sale completo.

  Archivo SOLO ASCII a proposito (Windows PowerShell 5.1 lee mal los acentos sin BOM).

.EXAMPLE
  .\generar-videos.ps1                      # los 20 reels
  .\generar-videos.ps1 -Reel 1,4,9          # solo esos
  .\generar-videos.ps1 -Reel 1 -SoloTarjetas  # solo dibuja las tarjetas (prueba rapida, sin ffmpeg)
  .\generar-videos.ps1 -Reel 1 -SinVoz      # video mudo
  .\generar-videos.ps1 -ListarVoces         # ver las voces instaladas
  (Si existe assets\voz\NN\NN-SS.wav -voz clonada, ver herramientas\voces-lote.py- se usa ese audio; -UsarVozWindows lo ignora)
  .\generar-videos.ps1 -Reel 1 -Voz Sabina  # usar una voz concreta
  .\generar-videos.ps1 -Musica C:\musica\fondo.mp3
#>
[CmdletBinding()]
param(
    [int[]]$Reel,
    [string]$Salida,
    [string]$Musica,
    [string]$Voz,
    [int]$Velocidad = 1,
    [switch]$SinVoz,
    [switch]$ListarVoces,
    [switch]$UsarVozWindows,
    [switch]$SoloTarjetas,
    [switch]$Rehacer
)

$ErrorActionPreference = 'Stop'
$raiz = $PSScriptRoot
if (-not $raiz) { $raiz = Split-Path -Parent $MyInvocation.MyCommand.Path }
if (-not $Salida) { $Salida = Join-Path $raiz 'salida' }
$inv = [System.Globalization.CultureInfo]::InvariantCulture
$nb = [string][char]0x00A0
$mid = [string][char]0x00B7

Add-Type -AssemblyName System.Drawing

if ($ListarVoces) {
    Add-Type -AssemblyName System.Speech
    $tmp = New-Object System.Speech.Synthesis.SpeechSynthesizer
    Write-Host 'Voces instaladas (usa el nombre con -Voz, por ejemplo -Voz Sabina):'
    foreach ($v in $tmp.GetInstalledVoices()) {
        $i = $v.VoiceInfo
        Write-Host ('  {0}   [{1}, {2}]' -f $i.Name, $i.Culture.Name, $i.Gender)
    }
    $tmp.Dispose()
    exit 0
}

# ---------------------------------------------------------------- requisitos
if (-not $SoloTarjetas) {
    $script:ffmpeg = (Get-Command ffmpeg -ErrorAction SilentlyContinue).Source
    $script:ffprobe = (Get-Command ffprobe -ErrorAction SilentlyContinue).Source
    if (-not $script:ffmpeg -or -not $script:ffprobe) {
        Write-Host 'No se encontro ffmpeg. Instalalo con:  winget install Gyan.FFmpeg   (y abre una consola nueva)' -ForegroundColor Red
        exit 1
    }
}

$jsonRuta = Join-Path $raiz 'reels.json'
if (-not (Test-Path $jsonRuta)) { throw "No encuentro reels.json en $raiz" }
$datos = Get-Content -Raw -Encoding UTF8 $jsonRuta | ConvertFrom-Json
$marca = $datos.marca

$familias = (New-Object System.Drawing.Text.InstalledFontCollection).Families | ForEach-Object { $_.Name }
$fuente = 'Arial'
foreach ($f in @($marca.fuente, 'Impact', 'Arial Black', 'Arial')) { if ($familias -contains $f) { $fuente = $f; break } }
Write-Host "Fuente de titulos: $fuente"

# ---------------------------------------------------------------- dibujo
$script:medBmp = New-Object System.Drawing.Bitmap(8, 8)
$script:medG = [System.Drawing.Graphics]::FromImage($script:medBmp)
$script:medG.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit

function Get-Color([string]$hex, [int]$alfa = 255) {
    $c = [System.Drawing.ColorTranslator]::FromHtml($hex)
    return [System.Drawing.Color]::FromArgb($alfa, $c.R, $c.G, $c.B)
}

function New-Fuente([string]$familia, [double]$px, [bool]$negrita) {
    $estilo = [System.Drawing.FontStyle]::Regular
    if ($negrita) { $estilo = [System.Drawing.FontStyle]::Bold }
    return New-Object System.Drawing.Font($familia, [single]$px, $estilo, [System.Drawing.GraphicsUnit]::Pixel)
}

function Draw-Icono($g, [string]$nombre, [double]$cx, [double]$cy, [double]$s, $color) {
    $w = [Math]::Max(10, $s * 0.09)
    $r = $s / 2
    $pen = New-Object System.Drawing.Pen($color, [single]$w)
    $pen.StartCap = [System.Drawing.Drawing2D.LineCap]::Round
    $pen.EndCap = [System.Drawing.Drawing2D.LineCap]::Round
    $pen.LineJoin = [System.Drawing.Drawing2D.LineJoin]::Round
    $br = New-Object System.Drawing.SolidBrush($color)
    function P([double]$x, [double]$y) { return New-Object System.Drawing.PointF([single]$x, [single]$y) }
    switch ($nombre) {
        'alerta' {
            $pts = [System.Drawing.PointF[]]@((P $cx ($cy - $r)), (P ($cx + $r * 0.95) ($cy + $r * 0.8)), (P ($cx - $r * 0.95) ($cy + $r * 0.8)))
            $g.DrawPolygon($pen, $pts)
            $g.DrawLine($pen, (P $cx ($cy - $r * 0.25)), (P $cx ($cy + $r * 0.28)))
            $g.FillEllipse($br, [single]($cx - $w * 0.6), [single]($cy + $r * 0.45 - $w * 0.6), [single]($w * 1.2), [single]($w * 1.2))
        }
        'check' {
            $pen.Width = [single]($w + 6)
            $pts = [System.Drawing.PointF[]]@((P ($cx - $r * 0.7) $cy), (P ($cx - $r * 0.2) ($cy + $r * 0.55)), (P ($cx + $r * 0.75) ($cy - $r * 0.55)))
            $g.DrawLines($pen, $pts)
        }
        'cruz' {
            $pen.Width = [single]($w + 6)
            $g.DrawLine($pen, (P ($cx - $r * 0.6) ($cy - $r * 0.6)), (P ($cx + $r * 0.6) ($cy + $r * 0.6)))
            $g.DrawLine($pen, (P ($cx + $r * 0.6) ($cy - $r * 0.6)), (P ($cx - $r * 0.6) ($cy + $r * 0.6)))
        }
        'sol' {
            $g.FillEllipse($br, [single]($cx - $r * 0.38), [single]($cy - $r * 0.38), [single]($r * 0.76), [single]($r * 0.76))
            for ($k = 0; $k -lt 8; $k++) {
                $a = $k * [Math]::PI / 4
                $g.DrawLine($pen, (P ($cx + [Math]::Cos($a) * $r * 0.58) ($cy + [Math]::Sin($a) * $r * 0.58)), (P ($cx + [Math]::Cos($a) * $r * 0.95) ($cy + [Math]::Sin($a) * $r * 0.95)))
            }
        }
        'reloj' {
            $g.DrawEllipse($pen, [single]($cx - $r * 0.85), [single]($cy - $r * 0.85), [single]($r * 1.7), [single]($r * 1.7))
            $g.DrawLine($pen, (P $cx $cy), (P $cx ($cy - $r * 0.55)))
            $g.DrawLine($pen, (P $cx $cy), (P ($cx + $r * 0.38) ($cy + $r * 0.2)))
        }
        'gota' {
            $g.FillEllipse($br, [single]($cx - $r * 0.5), [single]($cy - $r * 0.05), [single]($r * 1.0), [single]($r * 1.0))
            $pts = [System.Drawing.PointF[]]@((P $cx ($cy - $r * 0.95)), (P ($cx - $r * 0.47) ($cy + $r * 0.3)), (P ($cx + $r * 0.47) ($cy + $r * 0.3)))
            $g.FillPolygon($br, $pts)
        }
    }
    $pen.Dispose(); $br.Dispose()
}

# Dibuja una tarjeta. transparente=$true -> solo texto/icono (con oscurecido) para ponerla sobre foto o clip.
function New-Tarjeta($e, [int]$ancho, [bool]$transparente, [string]$ruta) {
    $esc = $ancho / 1080.0
    $alto = [int][Math]::Round(1920 * $esc)
    $bmp = New-Object System.Drawing.Bitmap($ancho, $alto, [System.Drawing.Imaging.PixelFormat]::Format32bppArgb)
    $g = [System.Drawing.Graphics]::FromImage($bmp)
    $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
    $g.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
    $g.ScaleTransform([single]$esc, [single]$esc)

    $colC = Get-Color $marca.colores.c
    $colA = Get-Color $marca.colores.a
    $colN = Get-Color $marca.colores.n
    $colBlanco = [System.Drawing.Color]::White
    $fondo = [string]$e.fondo

    if ($transparente) {
        $g.Clear([System.Drawing.Color]::Transparent)
        $g.FillRectangle((New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(140, 0, 0, 0))), 0, 0, 1080, 1920)
        $tinta = $colBlanco; $acento = $colA
    } else {
        $g.Clear((Get-Color $marca.colores.$fondo))
        if ($fondo -eq 'a') { $tinta = $colC; $acento = $colC }
        elseif ($fondo -eq 'n') { $tinta = $colBlanco; $acento = $colBlanco }
        else { $tinta = $colBlanco; $acento = $colA }
    }
    $franja = $colN
    if ($fondo -eq 'n' -and -not $transparente) { $franja = $colC }
    $g.FillRectangle((New-Object System.Drawing.SolidBrush($franja)), 0, 0, 1080, 28)

    $sf = New-Object System.Drawing.StringFormat
    $sf.Alignment = [System.Drawing.StringAlignment]::Center
    $sf.LineAlignment = [System.Drawing.StringAlignment]::Center
    $tintaBr = New-Object System.Drawing.SolidBrush($tinta)
    $acentoBr = New-Object System.Drawing.SolidBrush($acento)
    $sombraBr = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(110, 0, 0, 0))

    # marca arriba
    $fm = New-Fuente 'Arial' 44 $true
    $g.DrawString(($marca.nombre + ' ' + $mid + ' ' + $marca.web), $fm, $tintaBr, (New-Object System.Drawing.RectangleF(0, 90, 1080, 80)), $sf)

    # icono
    $top = 640
    if ($e.icono) { Draw-Icono $g ([string]$e.icono) 540 430 280 $acento } else { $top = 470 }

    # texto principal (se achica hasta que quepa)
    $cajaW = 840; $cajaH = 1330 - $top
    $texto = ([string]$e.texto).Replace(" $mid ", "$nb$mid$nb").ToUpperInvariant()
    $px = 170
    while ($true) {
        $f = New-Fuente $fuente $px $false
        $h = $script:medG.MeasureString($texto, $f, [int]$cajaW, $sf).Height
        if ($h -le $cajaH -or $px -le 56) { break }
        $f.Dispose(); $px -= 6
    }
    $rect = New-Object System.Drawing.RectangleF(120, $top, $cajaW, $cajaH)
    $rectSombra = New-Object System.Drawing.RectangleF(125, ($top + 5), $cajaW, $cajaH)
    $g.DrawString($texto, $f, $sombraBr, $rectSombra, $sf)
    $g.DrawString($texto, $f, $tintaBr, $rect, $sf)
    $f.Dispose()

    # subtexto
    if ($e.sub) {
        $fs = New-Fuente 'Arial' 54 $false
        $g.DrawString(([string]$e.sub), $fs, $acentoBr, (New-Object System.Drawing.RectangleF(120, 1350, 840, 190)), $sf)
        $fs.Dispose()
    }

    $bmp.Save($ruta, [System.Drawing.Imaging.ImageFormat]::Png)
    $g.Dispose(); $bmp.Dispose(); $fm.Dispose()
}

# ---------------------------------------------------------------- voz (SAPI local)
$script:sp = $null
if (-not $SoloTarjetas -and -not $SinVoz) {
    Add-Type -AssemblyName System.Speech
    $script:sp = New-Object System.Speech.Synthesis.SpeechSynthesizer
    $instaladas = @($script:sp.GetInstalledVoices() | Where-Object { $_.Enabled } | ForEach-Object { $_.VoiceInfo })
    $elegida = $null
    if ($Voz) { $elegida = $instaladas | Where-Object { $_.Name -like "*$Voz*" } | Select-Object -First 1 }
    if (-not $elegida) {
        foreach ($cultura in @('es-CL', 'es-MX', 'es-US', 'es-AR', 'es-CO', 'es-419', 'es-ES')) {
            $elegida = $instaladas | Where-Object { $_.Culture.Name -eq $cultura } | Select-Object -First 1
            if ($elegida) { break }
        }
    }
    if (-not $elegida) { $elegida = $instaladas | Where-Object { $_.Culture.Name -like 'es*' } | Select-Object -First 1 }
    if (-not $elegida) {
        Write-Host 'Aviso: no hay voz de Windows en espanol. Solo se usaran las voces clonadas (assets\voz); las escenas sin audio quedaran mudas.' -ForegroundColor Yellow
        $script:sp.Dispose(); $script:sp = $null
    } else {
        $script:sp.SelectVoice($elegida.Name)
        $script:sp.Rate = [Math]::Max(-10, [Math]::Min(10, $Velocidad))
        $script:sp.Volume = 100
        Write-Host ("Voz de Windows: " + $elegida.Name + " (" + $elegida.Culture.Name + ")")
    }
}

$pronuncia = [ordered]@{
    '\b131\b' = 'uno, tres, uno'; '\bEPP\b' = 'e pe pe'; '\bUV\b' = 'u ve'; '\bFPS\b' = 'efe pe ese'
    '\bUTM\b' = 'u te eme'; '\bPOV\b' = 'pi o vi'; '\bSAMU\b' = 'samu'; '\bISL\b' = 'i ese ele'
}
function Get-TextoVoz([string]$t) {
    $t = $t.Replace([string][char]0x00AB, '').Replace([string][char]0x00BB, '')
    $t = [regex]::Replace($t, '\[VERIFICAR[^\]]*\]', '')
    foreach ($k in $pronuncia.Keys) { $t = [regex]::Replace($t, $k, $pronuncia[$k]) }
    return $t
}

function Get-Duracion([string]$archivo) {
    $o = & $script:ffprobe -v error -show_entries format=duration -of csv=p=0 $archivo
    return [double]::Parse(([string]$o).Trim(), $inv)
}

# ---------------------------------------------------------------- ffmpeg
function Q([string]$s) { return '"' + $s + '"' }

function Invoke-Ffmpeg([string]$argumentos, [string]$log) {
    $p = Start-Process -FilePath $script:ffmpeg -ArgumentList $argumentos -NoNewWindow -Wait -PassThru -RedirectStandardError $log -RedirectStandardOutput ($log + '.out')
    if ($p.ExitCode -ne 0) { throw "ffmpeg fallo. Revisa: $log" }
}

function Find-Asset([int]$num, [string]$archivo, [string]$tipo) {
    $dir = Join-Path $raiz ('assets\' + $num.ToString('00'))
    if ($tipo -eq 'clip') { $exts = @('mp4', 'mov', 'm4v') } else { $exts = @('jpg', 'jpeg', 'png') }
    foreach ($x in $exts) {
        $p = Join-Path $dir ($archivo + '.' + $x)
        if (Test-Path $p) { return $p }
    }
    return $null
}

function Find-Sfx([string]$nombre) {
    if (-not $nombre) { return $null }
    foreach ($x in @('wav', 'mp3')) {
        $p = Join-Path $raiz ('assets\sfx\' + $nombre + '.' + $x)
        if (Test-Path $p) { return $p }
    }
    return $null
}

function Get-Zoom([string]$anim, [int]$F) {
    switch ($anim) {
        'zi'    { return "z='1+0.20*on/${F}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'" }
        'zo'    { return "z='1.20-0.20*on/${F}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'" }
        'pl'    { return "z='1.18':x='(iw-iw/zoom)*(1-on/${F})':y='ih/2-(ih/zoom/2)'" }
        'pr'    { return "z='1.18':x='(iw-iw/zoom)*on/${F}':y='ih/2-(ih/zoom/2)'" }
        'punch' { return "z='1+0.30*max(0,1-on/9)+0.06*on/${F}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'" }
        default { return "z='1':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'" }
    }
}

# Renderiza una escena a mp4 (video + audio ya mezclado)
function Build-Escena($r, $e, [string]$dir, [string]$ruta) {
    $n = '{0:00}' -f [int]$e.n
    $png = Join-Path $dir "esc$n.png"
    $wav = Join-Path $dir "esc$n.wav"
    $log = Join-Path $dir "esc$n.log"

    # material de fondo (clip > foto)
    $clip = $null; $foto = $null
    foreach ($a in $e.assets) {
        if ($a.tipo -eq 'clip' -and -not $clip) { $clip = Find-Asset $r.num $a.archivo 'clip' }
        if ($a.tipo -eq 'foto' -and -not $foto) { $foto = Find-Asset $r.num $a.archivo 'foto' }
    }
    $media = $null; $modo = 'tarjeta'
    if ($clip) { $media = $clip; $modo = 'clip' } elseif ($foto) { $media = $foto; $modo = 'foto' }

    # voz
    $durVoz = 0.0
    $hayVoz = $false
    $clonada = Join-Path $raiz ('assets\voz\' + ('{0:00}' -f [int]$r.num) + '\' + ('{0:00}-{1:00}.wav' -f [int]$r.num, [int]$e.n))
    if ((-not $SinVoz) -and (-not $UsarVozWindows) -and (Test-Path $clonada)) {
        Copy-Item $clonada $wav -Force
        $durVoz = Get-Duracion $wav
        $hayVoz = $true
        $voces.clonada++
    } elseif ($script:sp -and $e.voz) {
        $script:sp.SetOutputToWaveFile($wav)
        $script:sp.Speak((Get-TextoVoz ([string]$e.voz)))
        $script:sp.SetOutputToNull()
        $durVoz = Get-Duracion $wav
        $hayVoz = $true
        $voces.windows++
    }
    $D = [Math]::Max([double]$e.dur, $durVoz + 0.35)
    $Ds = $D.ToString('0.###', $inv)
    $F = [int][Math]::Ceiling($D * 30) + 2

    # tarjeta
    if ($modo -eq 'tarjeta') { New-Tarjeta $e 2160 $false $png } else { New-Tarjeta $e 1080 $true $png }

    $sfx = Find-Sfx ([string]$e.sfx)
    $zoom = Get-Zoom ([string]$e.anim) $F

    # entradas
    $in = ''
    if ($modo -eq 'tarjeta') {
        $in += '-i ' + (Q $png) + ' '
        $iv = 1
    } else {
        if ($modo -eq 'clip') { $in += '-stream_loop -1 -i ' + (Q $media) + ' ' } else { $in += '-i ' + (Q $media) + ' ' }
        $in += '-loop 1 -framerate 30 -t ' + $Ds + ' -i ' + (Q $png) + ' '
        $iv = 2
    }
    if ($hayVoz -and (Test-Path $wav)) { $in += '-i ' + (Q $wav) + ' ' } else { $in += '-f lavfi -t ' + $Ds + ' -i anullsrc=r=44100:cl=stereo ' }
    if ($sfx) { $in += '-i ' + (Q $sfx) + ' ' }

    # filtros
    if ($modo -eq 'tarjeta') {
        $fv = "[0:v]zoompan=${zoom}:d=${F}:s=1080x1920:fps=30,setsar=1,format=yuv420p[v]"
    } elseif ($modo -eq 'foto') {
        $fv = "[0:v]scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=${zoom}:d=${F}:s=1080x1920:fps=30,setsar=1[b];" +
              "[1:v]format=rgba,fade=t=in:st=0:d=0.12:alpha=1[o];[b][o]overlay=0:0:shortest=1,format=yuv420p[v]"
    } else {
        $fv = "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1[b];" +
              "[1:v]format=rgba,fade=t=in:st=0:d=0.12:alpha=1[o];[b][o]overlay=0:0:shortest=1,format=yuv420p[v]"
    }
    $ia = $iv
    $fa = "[${ia}:a]aresample=44100,aformat=channel_layouts=stereo,apad[a0]"
    if ($sfx) {
        $isx = $iv + 1
        $fa += ";[${isx}:a]aresample=44100,aformat=channel_layouts=stereo,volume=0.6[s];[a0][s]amix=inputs=2:duration=first:dropout_transition=0,volume=2,alimiter=limit=0.9:level=disabled[a]"
    } else {
        $fa += ";[a0]anull[a]"
    }

    $cmd = "-y -hide_banner -loglevel error ${in}-filter_complex " + (Q ($fv + ';' + $fa)) +
            " -map [v] -map [a] -t $Ds -r 30 -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -ar 44100 -ac 2 " + (Q $ruta)
    Invoke-Ffmpeg $cmd $log
    return @{ modo = $modo; dur = $D }
}

# ---------------------------------------------------------------- principal
$lista = @($datos.reels | Where-Object { (-not $Reel) -or ($Reel -contains [int]$_.num) })
if ($lista.Count -eq 0) { throw 'Ningun reel coincide con -Reel.' }
New-Item -ItemType Directory -Force -Path $Salida | Out-Null

$musicaRuta = $null
if ($Musica) { $musicaRuta = $Musica } else {
    $m = Get-ChildItem -Path (Join-Path $raiz 'assets\musica\*') -Include *.mp3, *.wav, *.m4a -File -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($m) { $musicaRuta = $m.FullName }
}
if ($musicaRuta -and -not (Test-Path $musicaRuta)) { throw "No existe la musica: $musicaRuta" }
if ($musicaRuta) { Write-Host "Musica de fondo: $musicaRuta" }

$resumen = @()
$voces = @{ clonada = 0; windows = 0 }
foreach ($r in $lista) {
    $base = ('{0:00}-{1}' -f [int]$r.num, $r.slug)
    $dir = Join-Path $Salida $base
    $final = Join-Path $dir ($base + '.mp4')
    New-Item -ItemType Directory -Force -Path $dir | Out-Null
    Write-Host ''
    Write-Host ("=== Reel {0:00}: {1}" -f [int]$r.num, $r.tema) -ForegroundColor Cyan

    # portada
    $portada = @{ texto = $r.portada; sub = ''; icono = ''; fondo = 'a' }
    New-Tarjeta $portada 1080 $false (Join-Path $dir 'portada.png')

    if ($SoloTarjetas) {
        foreach ($e in $r.escenas) {
            New-Tarjeta $e 1080 $false (Join-Path $dir ('tarjeta{0:00}.png' -f [int]$e.n))
        }
        Write-Host "  tarjetas en $dir"
        continue
    }
    if ((Test-Path $final) -and -not $Rehacer) { Write-Host '  ya existe (usa -Rehacer para volver a generarlo)'; continue }

    $clips = @(); $conMaterial = 0; $faltan = 0; $total = 0.0
    foreach ($e in $r.escenas) {
        $cl = Join-Path $dir ('esc{0:00}.mp4' -f [int]$e.n)
        $res = Build-Escena $r $e $dir $cl
        $clips += $cl; $total += $res.dur
        if ($res.modo -ne 'tarjeta') { $conMaterial++ } elseif (@($e.assets).Count -gt 0) { $faltan++ }
        Write-Host ("  escena {0}: {1} ({2:0.0} s)" -f $e.n, $res.modo, $res.dur)
    }

    # unir escenas
    $lst = Join-Path $dir 'lista.txt'
    $lineas = @($clips | ForEach-Object { "file '" + ($_.Replace('\', '/')) + "'" })
    [System.IO.File]::WriteAllLines($lst, $lineas, (New-Object System.Text.UTF8Encoding($false)))
    $sinMusica = Join-Path $dir 'unido.mp4'
    Invoke-Ffmpeg ('-y -hide_banner -loglevel error -f concat -safe 0 -i ' + (Q $lst) + ' -c copy ' + (Q $sinMusica)) (Join-Path $dir 'unir.log')

    if ($musicaRuta) {
        $fm = '[1:a]volume=0.10[m];[0:a][m]amix=inputs=2:duration=first:dropout_transition=0,volume=2,alimiter=limit=0.9:level=disabled[a]'
        Invoke-Ffmpeg ('-y -hide_banner -loglevel error -i ' + (Q $sinMusica) + ' -stream_loop -1 -i ' + (Q $musicaRuta) + ' -filter_complex ' + (Q $fm) + ' -map 0:v -map [a] -c:v copy -c:a aac -b:a 160k -shortest ' + (Q $final)) (Join-Path $dir 'musica.log')
        Remove-Item $sinMusica -Force
    } else {
        Move-Item -Force $sinMusica $final
    }
    Write-Host ("  LISTO: {0}  (~{1:0} s)" -f $final, $total) -ForegroundColor Green
    if ($faltan -gt 0) { Write-Host ("  Aviso: {0} escena(s) usaron tarjeta de texto porque falta su foto/clip en assets\{1:00}\ (ver hoja del reel)." -f $faltan, [int]$r.num) -ForegroundColor Yellow }
    $resumen += [pscustomobject]@{ Reel = $base; Segundos = [Math]::Round($total); ConMaterial = $conMaterial; SoloTarjeta = ($r.escenas.Count - $conMaterial) }
}

if ($script:sp) { $script:sp.Dispose() }
if ($resumen.Count -gt 0) {
    Write-Host ''
    Write-Host 'Resumen:' -ForegroundColor Cyan
    foreach ($x in $resumen) { Write-Host ('  {0,-48} {1,4} s   con material: {2,2}   solo tarjeta: {3,2}' -f $x.Reel, $x.Segundos, $x.ConMaterial, $x.SoloTarjeta) }
    Write-Host ("Voces usadas: {0} escena(s) con voz clonada, {1} con voz de Windows." -f $voces.clonada, $voces.windows)
    Write-Host "Videos en: $Salida"
    Write-Host 'Al publicar, agrega el audio de tendencia DENTRO de Instagram (derechos de musica).'
}
