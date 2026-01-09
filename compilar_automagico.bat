@echo off
REM ========================================================
REM   COMPILADOR AUTOMÁTICO C++ ADAPTER
REM ========================================================
echo.
echo Procurando Visual Studio...

REM Tentar caminhos comuns do VsDevCmd.bat
set "VS_DEV_CMD="

if exist "C:\Program Files\Microsoft Visual Studio\2022\Community\Common7\Tools\VsDevCmd.bat" (
    set "VS_DEV_CMD=C:\Program Files\Microsoft Visual Studio\2022\Community\Common7\Tools\VsDevCmd.bat"
) else if exist "C:\Program Files (x86)\Microsoft Visual Studio\2022\Community\Common7\Tools\VsDevCmd.bat" (
    set "VS_DEV_CMD=C:\Program Files (x86)\Microsoft Visual Studio\2022\Community\Common7\Tools\VsDevCmd.bat"
) else if exist "C:\Program Files\Microsoft Visual Studio\2019\Community\Common7\Tools\VsDevCmd.bat" (
    set "VS_DEV_CMD=C:\Program Files\Microsoft Visual Studio\2019\Community\Common7\Tools\VsDevCmd.bat"
)

if "%VS_DEV_CMD%"=="" (
    echo [ERRO] Nao encontrei o Visual Studio automaticamente.
    echo Por favor, siga o guia GUIA_COMPILAR_CPP.md para compilar manualmente.
    pause
    exit /b 1
)

echo Encontrado: "%VS_DEV_CMD%"
echo Configurando ambiente...
call "%VS_DEV_CMD%" -arch=x64 -host_arch=x64

echo.
echo ========================================================
echo   INICIANDO COMPILACAO
echo ========================================================
echo.

cd cpp_adapter
if not exist "build" mkdir build
cd build

echo Gerando projeto CMake...
cmake .. -G "Visual Studio 17 2022" -A x64
if errorlevel 1 (
    echo [TENTATIVA 2] Tentando com Visual Studio 2019...
    cmake .. -G "Visual Studio 16 2019" -A x64
)

echo.
echo Compilando...
cmake --build . --config Release

echo.
if exist "bin\Release\opener_adapter.exe" (
    echo ========================================================
    echo   SUCESSO! COMPILADO CORRETAMENTE!
    echo ========================================================
    echo Executavel criado em: cpp_adapter\build\bin\Release\opener_adapter.exe
) else (
    echo [ERRO] Falha na compilacao.
    echo Verifique as mensagens de erro acima.
)

pause
