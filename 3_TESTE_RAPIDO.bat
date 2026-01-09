@echo off
REM ========================================
REM   TESTE RAPIDO - Com Simulador Python
REM ========================================
REM Use este script para testar SEM compilar C++
REM ========================================

title TESTE EtherNet/IP - Simulador
color 0B

echo.
echo ========================================================================
echo              TESTE RAPIDO - Sistema EtherNet/IP
echo                    (Usando Simulador Python)
echo ========================================================================
echo.
echo Este script inicia:
echo   [1] Simulador Python (substitui C++ Adapter)
echo   [2] Aplicacao Web Python
echo.
echo Voce podera testar a comunicacao EtherNet/IP IMEDIATAMENTE!
echo ========================================================================
echo.
pause

REM Verificar venv
if not exist "venv\Scripts\activate.bat" (
    color 0C
    echo [ERRO] Execute primeiro: 1_INSTALACAO_COMPLETA.bat
    pause
    exit /b 1
)

echo.
echo ========================================================================
echo [1/2] Iniciando SIMULADOR (substitui C++ Adapter)
echo ========================================================================
echo.

start "Simulador C++ Adapter" cmd /k "cd /d "%~dp0" && venv\Scripts\activate && python simulador_cpp_adapter.py"

echo Aguardando simulador inicializar (3 segundos)...
timeout /t 3 /nobreak >nul

echo.
echo ========================================================================
echo [2/2] Iniciando Aplicacao Web
echo ========================================================================
echo.

call venv\Scripts\activate.bat

echo Sistema iniciando...
echo.
echo ========================================================================
echo.
echo   Acesse: http://localhost:5000
echo.
echo   O simulador esta enviando dados!
echo   Veja os valores atualizando em tempo real!
echo.
echo   Pressione Ctrl+C para parar
echo.
echo ========================================================================
echo.

python web_app.py

echo.
echo ========================================================================
echo Sistema encerrado.
echo ========================================================================
pause
