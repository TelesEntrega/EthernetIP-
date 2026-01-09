@echo off
echo ========================================================
echo   LIBERANDO PORTA 44818 (EtherNet/IP) NO FIREWALL
echo ========================================================
echo.
echo Este script precisa ser executado como ADMINISTRADOR.
echo.

netSession >nul 2>&1
if %errorLevel% == 0 (
    echo Privilegios de Administrador confirmados.
) else (
    echo ERRO: Execute este script como Administrador (clique direito -> Executar como Administrador)
    pause
    exit
)

echo.
echo Criando regra TCP entrada...
netsh advfirewall firewall add rule name="EtherNet-IP OpENer TCP" dir=in action=allow protocol=TCP localport=44818
echo.
echo Criando regra UDP entrada...
netsh advfirewall firewall add rule name="EtherNet-IP OpENer UDP" dir=in action=allow protocol=UDP localport=44818

echo.
echo ========================================================
echo   REGRAS CRIADAS COM SUCESSO!
echo ========================================================
echo.
pause
