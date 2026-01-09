@echo off
REM ========================================
REM   CONFIGURADOR VISUAL DE IPs
REM ========================================
echo.
echo ========================================
echo   CONFIGURADOR DE REDE - ETHERNET/IP
echo ========================================
echo.

REM Verificar se .env existe
if exist ".env" (
    echo Arquivo .env encontrado.
    echo.
    choice /C SN /M "Deseja sobrescrever as configuracoes existentes?"
    if errorlevel 2 goto :END
    echo.
) else (
    echo Arquivo .env nao encontrado. Criando novo...
    echo.
)

REM Criar arquivo .env
echo # Arquivo de configuracao gerado automaticamente > .env
echo # Data: %date% %time% >> .env
echo. >> .env

REM ========================================
REM CONFIGURAR IPs
REM ========================================
echo [CONFIGURACAO DE REDE]
echo.

set /p PLC_IP="Digite o IP do PLC Delta AX-3 [192.168.0.100]: "
if "%PLC_IP%"=="" set PLC_IP=192.168.0.100

set /p ADAPTER_IP="Digite o IP deste PC na rede industrial [192.168.0.13]: "
if "%ADAPTER_IP%"=="" set ADAPTER_IP=192.168.0.13

echo.
echo [PORTAS DE COMUNICACAO]
echo.

set /p WEB_PORT="Digite a porta do servidor web [5000]: "
if "%WEB_PORT%"=="" set WEB_PORT=5000

set /p ADAPTER_PORT="Digite a porta do socket bridge [9000]: "
if "%ADAPTER_PORT%"=="" set ADAPTER_PORT=9000

echo.
echo [CONFIGURACOES DE TIMING]
echo.

set /p POLLING="Digite o intervalo de polling em ms [100]: "
if "%POLLING%"=="" set POLLING=100

set /p WATCHDOG="Digite o intervalo do watchdog em ms [500]: "
if "%WATCHDOG%"=="" set WATCHDOG=500

REM ========================================
REM ESCREVER ARQUIVO .ENV
REM ========================================

echo. >> .env
echo # ============================================================================= >> .env
echo # CONFIGURACOES DE REDE >> .env
echo # ============================================================================= >> .env
echo. >> .env
echo # C++ Adapter (Socket Bridge Local) >> .env
echo ADAPTER_HOST=127.0.0.1 >> .env
echo ADAPTER_PORT=%ADAPTER_PORT% >> .env
echo. >> .env
echo # Servidor Web Flask >> .env
echo WEB_HOST=0.0.0.0 >> .env
echo WEB_PORT=%WEB_PORT% >> .env
echo. >> .env
echo # PLC Delta AX-3 >> .env
echo PLC_IP=%PLC_IP% >> .env
echo ADAPTER_NETWORK_IP=%ADAPTER_IP% >> .env
echo. >> .env
echo # ============================================================================= >> .env
echo # CONFIGURACOES DE COMUNICACAO >> .env
echo # ============================================================================= >> .env
echo. >> .env
echo POLLING_RATE_MS=%POLLING% >> .env
echo WATCHDOG_INTERVAL_MS=%WATCHDOG% >> .env
echo CONNECTION_TIMEOUT_SEC=5 >> .env
echo RECONNECT_DELAY_SEC=2 >> .env
echo. >> .env
echo # ============================================================================= >> .env
echo # CONFIGURACOES DO SISTEMA >> .env
echo # ============================================================================= >> .env
echo. >> .env
echo DEBUG=False >> .env
echo LOG_LEVEL=INFO >> .env
echo. >> .env
echo # ============================================================================= >> .env
echo # CONFIGURACOES DE IA (OPCIONAL) >> .env
echo # ============================================================================= >> .env
echo. >> .env
echo GEMINI_API_KEY= >> .env
echo GROQ_API_KEY= >> .env

REM ========================================
REM RESUMO
REM ========================================
echo.
echo ========================================
echo   CONFIGURACAO CONCLUIDA!
echo ========================================
echo.
echo Arquivo .env criado com sucesso:
echo.
echo   PLC IP:              %PLC_IP%
echo   PC IP (Rede):        %ADAPTER_IP%
echo   Porta Web:           %WEB_PORT%
echo   Porta Socket:        %ADAPTER_PORT%
echo   Polling:             %POLLING% ms
echo   Watchdog:            %WATCHDOG% ms
echo.
echo ========================================
echo.
echo IMPORTANTE:
echo   1. Configure o IP da placa de rede como: %ADAPTER_IP%
echo   2. Certifique-se que o PLC esta em: %PLC_IP%
echo   3. Execute 'python config.py' para validar
echo   4. Inicie o sistema: iniciar_sistema.bat
echo.
echo ========================================
echo.

:END
pause
