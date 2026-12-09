param([Parameter(Mandatory=$true)][ValidateSet('backend','frontend')][string]$Rol, [string]$Nota = 'sin nota')
$ErrorActionPreference = 'Continue'
Set-Location (Split-Path $PSScriptRoot -Parent)
if (Get-Process -Name Simio -ErrorAction SilentlyContinue) { Write-Host 'Guarda y cierra Simio antes de subir.' -ForegroundColor Red; exit 1 }
$idx = 'simio/drogueria/drogueria.simproj'
$hoy = Get-Date -Format 'yyyy-MM-dd HH:mm'
Add-Content ESTADO.md "| $hoy | $Rol | $Nota |" -Encoding UTF8
git add -A
git commit -m "$Rol`: $Nota"
git pull --rebase
$conf = git diff --name-only --diff-filter=U
if ($conf) {
  $otros = $conf | Where-Object { $_ -ne $idx -and $_ -ne 'ESTADO.md' }
  if ($otros) { Write-Host "Conflicto en archivos de otro dueño: $otros . Avisa a Claude (coordinador) y no fuerces nada." -ForegroundColor Red; git rebase --abort; exit 1 }
  if ($conf -contains $idx) { git checkout --theirs -- $idx; git add $idx }   # en rebase, 'theirs' = tu versión
  if ($conf -contains 'ESTADO.md') { git checkout --theirs -- ESTADO.md; Add-Content ESTADO.md "| $hoy | $Rol | $Nota |" -Encoding UTF8; git add ESTADO.md }
  $env:GIT_EDITOR = 'true'; git rebase --continue
}
git push
Write-Host 'Cambios subidos.' -ForegroundColor Green
