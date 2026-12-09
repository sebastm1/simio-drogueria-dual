param([Parameter(Mandatory=$true)][ValidateSet('backend','frontend')][string]$Rol)
$ErrorActionPreference = 'Stop'
Set-Location (Split-Path $PSScriptRoot -Parent)
git pull --rebase
$estado = Get-Content ESTADO.md -Raw -Encoding UTF8
if ($estado -match 'Turno actual:\s*(\S+)') { $t = $Matches[1] } else { throw 'ESTADO.md sin linea de turno' }
if ($t -ne 'libre' -and $t -ne $Rol) { Write-Host "El turno lo tiene '$t'. No abras el .spfx." -ForegroundColor Red; exit 1 }
$ahora = Get-Date -Format 'yyyy-MM-dd HH:mm'
$estado = $estado -replace 'Turno actual:.*', "Turno actual: $Rol" -replace 'Desde:.*', "Desde: $ahora"
Set-Content ESTADO.md $estado -Encoding UTF8 -NoNewline
git add ESTADO.md; git commit -m "$Rol`: toma turno"
git push
if ($LASTEXITCODE -ne 0) { git reset --hard HEAD~1; git pull --rebase; Write-Host 'El otro rol tomo el turno primero.' -ForegroundColor Red; exit 1 }
Write-Host "Turno tomado por $Rol. Ya puedes abrir simio/drogueria/ (archivos compartidos)" -ForegroundColor Green
