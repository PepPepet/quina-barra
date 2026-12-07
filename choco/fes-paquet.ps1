# Fa el paquet de Chocolatey de Quina Barra! per a una versió.
# Ús:  .\choco\fes-paquet.ps1 -Versio 1.2 [-Exe <QuinaBarra.exe local>] [-Sortida <carpeta>]
# Sense -Exe, baixa l'exe de la Release vX.Y de GitHub (és el que fa el robot de GitHub).
# No puja res: només deixa el .nupkg a la carpeta de sortida.
param(
  [Parameter(Mandatory = $true)][string]$Versio,
  [string]$Exe,
  [string]$Sortida,
  [int]$Intents = 1
)
$ErrorActionPreference = 'Stop'
if (-not $Sortida) { $Sortida = Join-Path $PSScriptRoot 'sortida' }
$Versio = $Versio.TrimStart('v', 'V')
if ($Versio -notmatch '^\d+(\.\d+){1,3}$') { throw "Versió no vàlida: $Versio" }
$etiqueta = "v$Versio"
$url = "https://github.com/PepPepet/quina-barra/releases/download/$etiqueta/QuinaBarra.exe"

$arrel = Split-Path -Parent $PSScriptRoot
$feina = Join-Path ([IO.Path]::GetTempPath()) ("quina-barra-choco-" + [guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path (Join-Path $feina 'tools') -Force | Out-Null
try {
  Copy-Item (Join-Path $PSScriptRoot 'tools\*.ps1') (Join-Path $feina 'tools')
  $exeDesti = Join-Path $feina 'tools\QuinaBarra.exe'

  if ($Exe) {
    Copy-Item $Exe $exeDesti
  } else {
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    for ($i = 1; $i -le $Intents; $i++) {
      try { Invoke-WebRequest -Uri $url -OutFile $exeDesti -UseBasicParsing; break }
      catch {
        if ($i -eq $Intents) { throw "No s'ha pogut baixar $url ($($_.Exception.Message))" }
        Write-Host "L'exe encara no és a la Release (intent $i de $Intents). Torno a provar d'aquí a 60 s..."
        Start-Sleep -Seconds 60
      }
    }
  }

  # Que la consola no es quedi esperant el giny (és una aplicació de finestra).
  New-Item -ItemType File -Path (Join-Path $feina 'tools\QuinaBarra.exe.gui') -Force | Out-Null

  $sha = (Get-FileHash $exeDesti -Algorithm SHA256).Hash
  $mida = (Get-Item $exeDesti).Length

  Copy-Item (Join-Path $arrel 'LICENSE') (Join-Path $feina 'tools\LICENSE.txt')
  $verificacio = @"
VERIFICATION
Verification is intended to assist the Chocolatey moderators and community
in verifying that this package's contents are trustworthy.

The embedded QuinaBarra.exe is the file attached to the official GitHub release of
Quina Barra! $Versio, published by its author (the package maintainer):

  $url

To verify it, download that file and compare its SHA-256 checksum:

  Get-FileHash .\QuinaBarra.exe -Algorithm SHA256

  SHA256: $sha
  Size:   $mida bytes

The source code is at https://github.com/PepPepet/quina-barra (tag $etiqueta).
LICENSE.txt is the project's license (MIT), copied from the repository.
"@
  Set-Content -Path (Join-Path $feina 'tools\VERIFICATION.txt') -Value $verificacio -Encoding UTF8

  $nuspec = Get-Content (Join-Path $PSScriptRoot 'quina-barra.nuspec') -Raw -Encoding UTF8
  $nuspec = $nuspec -replace '<version>[^<]*</version>', "<version>$Versio</version>"
  $nuspec = $nuspec -replace '<releaseNotes>[^<]*</releaseNotes>', "<releaseNotes>https://github.com/PepPepet/quina-barra/releases/tag/$etiqueta</releaseNotes>"
  [IO.File]::WriteAllText((Join-Path $feina 'quina-barra.nuspec'), $nuspec, (New-Object Text.UTF8Encoding $false))

  New-Item -ItemType Directory -Path $Sortida -Force | Out-Null
  & choco pack (Join-Path $feina 'quina-barra.nuspec') --output-directory $Sortida --limit-output
  if ($LASTEXITCODE -ne 0) { throw "choco pack ha fallat ($LASTEXITCODE)" }
  Write-Host "Fet: paquet $Versio a $Sortida (SHA-256 de l'exe: $sha)"
}
finally {
  Remove-Item $feina -Recurse -Force -ErrorAction SilentlyContinue
}
