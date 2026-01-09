@echo off
chcp 65001 >nul
echo ==================================================
echo TESTE SISTEMA REAL (OpENer C++ + Python)
echo ==================================================
echo.
echo Este script inicia o adaptador C++ REAL (com OpENer) e a interface Web.
echo Certifique-se de que o cabo de rede está conectado ao CLP.
echo.
echo 1. Verificando executável...
if not exist "cpp_adapter\build\bin\Release\opener_adapter.exe" (
    echo [ERRO] O adaptador C++ não foi encontrado (ou não compilou).
    echo Execute recompile.bat primeiro.
    pause
    exit /b
)

echo 2. Iniciando C++ Adapter (opener_adapter.exe)...
echo    [NOTA] Uma janela minimizada abrirá. NÃO FECHE ELA.
start "CPP_ADAPTER_REAL" /min "cpp_adapter\build\bin\Release\opener_adapter.exe"

echo Aguardando 3 segundos...
timeout /t 3 >nul

echo 3. Iniciando Web Server...
start "WEB_SERVER" /min python web_app.py

echo.
echo Sistema iniciado!
echo ==================================================
echo Acesse: http://localhost:5000
echo ==================================================
echo.
echo Para encerrar, feche as janelas minimizadas.
pause
