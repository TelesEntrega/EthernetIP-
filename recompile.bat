@echo off
echo ========================================================
echo   RECOMPILANDO C++ ADAPTER (AUTOMATICO v3)
echo ========================================================

set "VS_DEV_CMD="

REM Tentar caminhos comuns (copiado de compilar_automagico.bat)
if exist "C:\Program Files\Microsoft Visual Studio\18\Community\Common7\Tools\VsDevCmd.bat" (
    set "VS_DEV_CMD=C:\Program Files\Microsoft Visual Studio\18\Community\Common7\Tools\VsDevCmd.bat"
) else if exist "C:\Program Files\Microsoft Visual Studio\2022\Community\Common7\Tools\VsDevCmd.bat" (
    set "VS_DEV_CMD=C:\Program Files\Microsoft Visual Studio\2022\Community\Common7\Tools\VsDevCmd.bat"
) else if exist "C:\Program Files (x86)\Microsoft Visual Studio\2022\Community\Common7\Tools\VsDevCmd.bat" (
    set "VS_DEV_CMD=C:\Program Files (x86)\Microsoft Visual Studio\2022\Community\Common7\Tools\VsDevCmd.bat"
) else if exist "C:\Program Files\Microsoft Visual Studio\2019\Community\Common7\Tools\VsDevCmd.bat" (
    set "VS_DEV_CMD=C:\Program Files\Microsoft Visual Studio\2019\Community\Common7\Tools\VsDevCmd.bat"
) else if exist "C:\Program Files (x86)\Microsoft Visual Studio\2019\Community\Common7\Tools\VsDevCmd.bat" (
    set "VS_DEV_CMD=C:\Program Files (x86)\Microsoft Visual Studio\2019\Community\Common7\Tools\VsDevCmd.bat"
)

if "%VS_DEV_CMD%"=="" (
    echo [ERRO] Visual Studio nao encontrado.
    exit /b 1
)

echo Encontrado: "%VS_DEV_CMD%"
call "%VS_DEV_CMD%" -arch=x64 -host_arch=x64 > nul

cd cpp_adapter

REM Limpar build anterior
if exist "build" (
    rmdir /s /q build
)
mkdir build
cd build

echo Gerando CMake (Auto-detect)...
cmake ..
if errorlevel 1 (
    echo [ERRO] CMake falhou.
    exit /b 1
)

echo Compilando...
cmake --build . --config Release

if exist "bin\Release\opener_adapter.exe" (
    echo [SUCESSO] Executavel gerado.
) else (
    echo [ERRO] Falha na compilacao.
    exit /b 1
)
