param([Parameter(Mandatory=$true)][ValidateSet('backend','frontend')][string]$Rol, [string]$Nota = 'sin nota')
$ErrorActionPreference = 'Stop'
Set-Location (Split-Path $PSScriptRoot -Parent)
if (Get-Process -Name Simio -ErrorAction SilentlyContinue) { Write-Host 'Cierra Simio antes de liberar el turno.' -ForegroundColor Red; exit 1 }
$estado = Get-Content ESTADO.md -Raw -Encoding UTF8
if ($estado -notmatch "Turno actual:\s*$Rol") { Write-Host "El turno no es de $Rol." -ForegroundColor Red; exit 1 }
$hoy = Get-Date -Format 'yyyy-MM-dd'
$estado = $estado -replace 'Turno actual:.*', 'Turno actual: libre' -replace 'Desde:.*', 'Desde: -'
$estado = $estado.TrimEnd() + "`n| $hoy | $Rol | $Nota |`n"
Set-Content ESTADO.md $estado -Encoding UTF8 -NoNewline
git add -A; git commit -m "$Rol`: $Nota"
git push
Write-Host 'Turno liberado y cambios subidos.' -ForegroundColor Green
