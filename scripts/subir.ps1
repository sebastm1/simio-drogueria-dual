param([Parameter(Mandatory=$true)][ValidateSet('backend','frontend')][string]$Rol, [string]$Nota = 'sin nota')
$ErrorActionPreference = 'Stop'
Set-Location (Split-Path $PSScriptRoot -Parent)
if (Get-Process -Name Simio -ErrorAction SilentlyContinue) { Write-Host 'Guarda y cierra Simio antes de subir.' -ForegroundColor Red; exit 1 }
$ajeno = if ($Rol -eq 'backend') { 'simio/frontend' } else { 'simio/backend' }
git restore --staged . 2>$null
git add -A; git reset -q -- $ajeno
$hoy = Get-Date -Format 'yyyy-MM-dd HH:mm'
Add-Content ESTADO.md "| $hoy | $Rol | $Nota |" -Encoding UTF8
git add ESTADO.md; git commit -m "$Rol`: $Nota"
git pull --rebase; git push
Write-Host 'Cambios subidos.' -ForegroundColor Green
