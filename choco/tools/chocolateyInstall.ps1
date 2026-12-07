$ErrorActionPreference = 'Stop'
# Quina Barra! és un sol exe portable, que ja va dins del paquet (vegeu VERIFICATION.txt).
$carpeta = Split-Path -Parent $MyInvocation.MyCommand.Definition
$exe     = Join-Path $carpeta 'QuinaBarra.exe'

# Drecera al menú Inici (per a tots els usuaris).
$drecera = Join-Path ([Environment]::GetFolderPath('CommonPrograms')) 'Quina Barra!.lnk'
Install-ChocolateyShortcut -ShortcutFilePath $drecera -TargetPath $exe -WorkingDirectory $carpeta -Description 'El temps del teu poble a la barra de tasques'

# Si l'actualització ha tancat el giny (chocolateyBeforeModify.ps1), el tornem a obrir.
# Es llança a través de l'Explorador perquè no s'obri amb permisos d'administrador.
$marca = Join-Path $env:TEMP 'quina-barra-choco-reobre'
if (Test-Path $marca) {
  Remove-Item $marca -Force -ErrorAction SilentlyContinue
  try { Start-Process -FilePath "$env:WINDIR\explorer.exe" -ArgumentList "`"$exe`"" } catch { }
}
