$ErrorActionPreference = 'Continue'
$carpeta = Split-Path -Parent $MyInvocation.MyCommand.Definition
$exe     = Join-Path $carpeta 'QuinaBarra.exe'

# Treu la drecera del menú Inici.
$drecera = Join-Path ([Environment]::GetFolderPath('CommonPrograms')) 'Quina Barra!.lnk'
if (Test-Path $drecera) { Remove-Item $drecera -Force }

# No es torna a obrir després de desinstal·lar.
Remove-Item (Join-Path $env:TEMP 'quina-barra-choco-reobre') -Force -ErrorAction SilentlyContinue

# Si «Engega amb el Windows» apuntava a aquest exe, treu-ho (l'exe deixarà d'existir).
$clau = 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Run'
$valor = (Get-ItemProperty -Path $clau -Name 'QuinaBarra' -ErrorAction SilentlyContinue).QuinaBarra
if ($valor -and $valor.Trim('"') -eq $exe) {
  Remove-ItemProperty -Path $clau -Name 'QuinaBarra' -ErrorAction SilentlyContinue
}

# La configuració de l'usuari (%APPDATA%\QuinaBarra) no es toca.
