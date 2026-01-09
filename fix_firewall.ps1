if (!([Security.Principal.WindowsPrincipal][Security.Principal.WindowsIdentity]::GetCurrent()).IsInRole([Security.Principal.WindowsBuiltInRole] "Administrator")) { Start-Process powershell.exe "-NoProfile -ExecutionPolicy Bypass -File `"$PSCommandPath`"" -Verb RunAs; exit }

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "   LIBERANDO FIREWALL (44818 + 2222)" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

# Remover regras antigas
Remove-NetFirewallRule -DisplayName "EtherNet-IP OpENer TCP" -ErrorAction SilentlyContinue
Remove-NetFirewallRule -DisplayName "EtherNet-IP OpENer UDP" -ErrorAction SilentlyContinue
Remove-NetFirewallRule -DisplayName "EtherNet-IP OpENer UDP-2222" -ErrorAction SilentlyContinue

# Criar Novas Regras
Write-Host "1. Liberando TCP 44818 (Explicit/Control)..."
New-NetFirewallRule -DisplayName "EtherNet-IP OpENer TCP" -Direction Inbound -LocalPort 44818 -Protocol TCP -Action Allow

Write-Host "2. Liberando UDP 44818 (Encapsulation)..."
New-NetFirewallRule -DisplayName "EtherNet-IP OpENer UDP" -Direction Inbound -LocalPort 44818 -Protocol UDP -Action Allow

Write-Host "3. Liberando UDP 2222 (I/O Data)..."
New-NetFirewallRule -DisplayName "EtherNet-IP OpENer UDP-2222" -Direction Inbound -LocalPort 2222 -Protocol UDP -Action Allow

Write-Host " "
Write-Host "✅ TODAS AS PORTAS LIBERADAS!" -ForegroundColor Green
Write-Host "Pressione ENTER para sair..."
Read-Host
