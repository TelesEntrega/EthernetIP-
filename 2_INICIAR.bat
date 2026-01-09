@echo off
REM ========================================
REM   INICIAR SISTEMA - EtherNet/IP AX-3
REM ========================================
REM Script de inicializacao rapida
REM Use este script depois de tudo instalado
REM ========================================

title Sistema EtherNet/IP - AX-3
color 0B

echo.
echo ========================================================================
echo                   INICIANDO SISTEMA ETHERNET/IP
echo                        Delta AX-3 - PC Industrial
echo ========================================================================
echo.

REM ========================================
REM VERIFICACOES RAPIDAS
REM ========================================

REM Verificar se C++ Adapter existe
if not exist "cpp_adapter\build\bin\Release\opener_adapter.exe" (
    color 0E
    echo [AVISO] C++ Adapter nao encontrado!
    echo.
    echo SOLUCAO:
    echo   Execute: 1_INSTALACAO_COMPLETA.bat
    echo   OU compile manualmente: cpp_adapter\README_BUILD.md
    echo.
    echo ========================================================================
    echo.
    choice /C SN /M "Deseja continuar apenas com Python (sem C++ Adapter)?"
    if errorlevel 2 exit /b 1
    echo.
    set NO_CPP=1
)

REM Verificar se venv existe
if not exist "venv\Scripts\activate.bat" (
    color 0C
    echo [ERRO] Ambiente virtual nao encontrado!
    echo.
    echo SOLUCAO:
    echo   Execute: 1_INSTALACAO_COMPLETA.bat
    echo.
    pause
    exit /b 1
)

REM Verificar se .env existe
if not exist ".env" (
    color 0E
    echo [AVISO] Arquivo .env nao encontrado!
    echo.
    echo O sistema usara valores padrao.
    echo Para configurar IPs, execute: configurar_ips.bat
    echo.
    timeout /t 3
)

echo Verificacoes: OK
echo.

REM ========================================
REM INICIAR C++ ADAPTER
REM ========================================

if defined NO_CPP goto :SKIP_CPP_START

echo ========================================================================
echo [1/2] Iniciando C++ Adapter (EtherNet/IP)
echo ========================================================================
echo.
echo Abrindo nova janela para o C++ Adapter...
echo.

start "C++ Adapter - EtherNet/IP" cmd /k "cd cpp_adapter\build\bin\Release && echo Iniciando C++ Adapter... && echo. && opener_adapter.exe"

echo Aguardando C++ Adapter inicializar (3 segundos)...
timeout /t 3 /nobreak >nul
echo.

:SKIP_CPP_START

REM ========================================
REM INICIAR PYTHON + WEB
REM ========================================

echo ========================================================================
echo [2/2] Iniciando Aplicacao Python + Interface Web
echo ========================================================================
echo.

call venv\Scripts\activate.bat

REM Mostrar configuracao
echo Carregando configuracoes...
python -c "from config import network; print(f'C++ Adapter: {network.ADAPTER_HOST}:{network.ADAPTER_PORT}'); print(f'Servidor Web: {network.WEB_HOST}:{network.WEB_PORT}'); print(f'PLC IP: {network.PLC_IP}')" 2>nul

if errorlevel 1 (
    echo Usando configuracoes padrao.
)

echo.
echo ========================================================================
echo.
echo   Sistema Iniciando...
echo.
echo   Acesse: http://localhost:5000
echo          (ou a porta configurada no .env)
echo.
echo   Pressione Ctrl+C para parar o sistema
echo.
echo ========================================================================
echo.

REM Iniciar servidor web
python web_app.py

REM Se chegou aqui, o servidor parou
echo.
echo ========================================================================
echo Sistema encerrado.
echo ========================================================================
pause
