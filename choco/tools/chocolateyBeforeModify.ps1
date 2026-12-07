$ErrorActionPreference = 'Continue'
# Abans d'actualitzar o desinstal·lar: tanca el giny, perquè l'exe en marxa no es pot substituir.
$carpeta = Split-Path -Parent $MyInvocation.MyCommand.Definition
$exe     = Join-Path $carpeta 'QuinaBarra.exe'

$enMarxa = @(Get-Process -Name 'QuinaBarra' -ErrorAction SilentlyContinue | Where-Object {
  try { $_.Path -eq $exe } catch { $false }
})
if ($enMarxa.Count -gt 0) {
  $enMarxa | Stop-Process -Force -ErrorAction SilentlyContinue
  Start-Sleep -Seconds 1
  # Marca perquè chocolateyInstall.ps1 el torni a obrir després d'actualitzar.
  Set-Content -Path (Join-Path $env:TEMP 'quina-barra-choco-reobre') -Value '1' -ErrorAction SilentlyContinue
}
