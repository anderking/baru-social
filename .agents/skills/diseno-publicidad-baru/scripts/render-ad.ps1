param(
    [Parameter(Mandatory = $true)]
    [string]$HtmlPath,

    [Parameter(Mandatory = $true)]
    [string]$OutputJpgPath,

    [int]$Width = 1080,
    [int]$Height = 1440
)

$ErrorActionPreference = "Stop"

$chromePaths = @(
    "C:\Program Files\Google\Chrome\Application\chrome.exe",
    "C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    "C:\Program Files\Microsoft\Edge\Application\msedge.exe"
)

$browser = $chromePaths | Where-Object { Test-Path $_ } | Select-Object -First 1
if (-not $browser) {
    throw "No se encontro Chrome ni Edge para renderizar la pieza."
}

$resolvedHtml = (Resolve-Path -LiteralPath $HtmlPath).Path -replace '\\', '/'
$fileUri = "file:///$resolvedHtml"
$tempRoot = Join-Path $env:TEMP ("baru_render_" + [guid]::NewGuid().ToString("N"))
$profileDir = Join-Path $tempRoot "profile"
$tempPng = Join-Path $tempRoot "preview.png"
New-Item -ItemType Directory -Path $profileDir -Force | Out-Null

try {
    $args = @(
        "--headless=new",
        "--user-data-dir=`"$profileDir`"",
        "--disable-gpu",
        "--hide-scrollbars",
        "--force-device-scale-factor=1",
        "--window-size=$Width,$Height",
        "--screenshot=`"$tempPng`"",
        "`"$fileUri`""
    )

    Start-Process -FilePath $browser -ArgumentList $args -Wait -NoNewWindow
    if (-not (Test-Path -LiteralPath $tempPng)) {
        throw "No se genero la captura PNG intermedia."
    }

    $outDir = Split-Path -Parent $OutputJpgPath
    if ($outDir -and -not (Test-Path -LiteralPath $outDir)) {
        New-Item -ItemType Directory -Path $outDir -Force | Out-Null
    }

    $prevPref = $ErrorActionPreference
    $ErrorActionPreference = "Continue"
    & ffmpeg -y -loglevel error -i $tempPng -q:v 2 $OutputJpgPath
    $ffmpegExit = $LASTEXITCODE
    $ErrorActionPreference = $prevPref
    if ($ffmpegExit -ne 0 -or -not (Test-Path -LiteralPath $OutputJpgPath)) {
        throw "Fallo la conversion a JPG con ffmpeg."
    }

    Get-Item -LiteralPath $OutputJpgPath | Select-Object FullName, Length
}
finally {
    if (Test-Path -LiteralPath $tempRoot) {
        Remove-Item -LiteralPath $tempRoot -Recurse -Force -ErrorAction SilentlyContinue
    }
}
