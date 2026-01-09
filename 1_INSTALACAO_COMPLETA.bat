@echo off
REM ========================================
REM   INSTALACAO COMPLETA DO ZERO
REM   Sistema EtherNet/IP - Delta AX-3
REM ========================================
REM Este script faz TUDO do zero:
REM   1. Verifica requisitos
REM   2. Configura IPs
REM   3. Compila C++ (se tiver VS)
REM   4. Instala Python
REM   5. Testa o sistema
REM ========================================

title INSTALACAO COMPLETA - EtherNet/IP AX-3
color 0A

echo.
echo ========================================================================
echo                    INSTALACAO COMPLETA DO ZERO
echo                   Sistema EtherNet/IP - Delta AX-3
echo ========================================================================
echo.
echo Este script fara:
echo   [1] Verificar Python e Visual Studio
echo   [2] Configurar IPs do sistema
echo   [3] Compilar C++ Adapter (se possivel)
echo   [4] Instalar dependencias Python
echo   [5] Validar configuracao
echo   [6] Testar conexao
echo.
echo ========================================================================
pause
echo.

REM ========================================
REM PASSO 1: VERIFICAR PYTHON
REM ========================================
echo [PASSO 1/6] Verificando Python...
echo ----------------------------------------

python --version >nul 2>&1
if errorlevel 1 (
    color 0C
    echo.
    echo [ERRO] Python nao encontrado!
    echo.
    echo SOLUCAO:
    echo   1. Baixe Python 3.10+ em: https://www.python.org/downloads/
    echo   2. Durante instalacao, marque "Add Python to PATH"
    echo   3. Execute este script novamente
    echo.
    pause
    exit /b 1
)

python --version
echo Python: OK
echo.

REM ========================================
REM PASSO 2: CONFIGURAR IPs
REM ========================================
echo [PASSO 2/6] Configuracao de IPs
echo ----------------------------------------
echo.

if exist ".env" (
    echo Arquivo .env ja existe.
    echo.
    choice /C SN /M "Deseja reconfigurar os IPs?"
    if errorlevel 2 (
        echo Mantendo configuracao existente.
        goto :SKIP_CONFIG
    )
)

echo.
echo Iniciando configurador interativo...
echo.
call configurar_ips.bat
if errorlevel 1 (
    echo ERRO ao configurar IPs.
    pause
    exit /b 1
)

:SKIP_CONFIG
echo Configuracao de IPs: OK
echo.

REM ========================================
REM PASSO 3: COMPILAR C++ (OPCIONAL)
REM ========================================
echo [PASSO 3/6] Compilacao C++ Adapter
echo ----------------------------------------
echo.

REM Verificar se ja foi compilado
if exist "cpp_adapter\build\bin\Release\opener_adapter.exe" (
    echo C++ Adapter ja compilado: OK
    echo.
    goto :SKIP_CPP
)

echo O C++ Adapter ainda nao foi compilado.
echo.
echo Para compilar, voce precisa:
echo   - Visual Studio 2019 ou superior
echo   - CMake
echo.
choice /C SN /M "Deseja tentar compilar agora?"
if errorlevel 2 goto :SKIP_CPP

echo.
echo Tentando compilar...
echo.

REM Verificar se cmake esta disponivel
cmake --version >nul 2>&1
if errorlevel 1 (
    echo [AVISO] CMake nao encontrado no PATH.
    echo.
    echo OPCOES:
    echo   1. Abra "Developer Command Prompt for VS"
    echo   2. Execute este script novamente
    echo   OU
    echo   Compile manualmente seguindo: cpp_adapter\README_BUILD.md
    echo.
    goto :SKIP_CPP
)

cd cpp_adapter
if not exist "build" mkdir build
cd build

echo Gerando arquivos de build com CMake...
cmake .. -G "Visual Studio 16 2019" -A x64
if errorlevel 1 (
    echo.
    echo [ERRO] Falha ao gerar projeto.
    echo Compile manualmente seguindo: cpp_adapter\README_BUILD.md
    cd ..\..
    goto :SKIP_CPP
)

echo.
echo Compilando (isso pode demorar alguns minutos)...
cmake --build . --config Release
if errorlevel 1 (
    echo.
    echo [ERRO] Falha na compilacao.
    echo Compile manualmente seguindo: cpp_adapter\README_BUILD.md
    cd ..\..
    goto :SKIP_CPP
)

cd ..\..
echo.
echo Compilacao concluida com sucesso!
echo Executavel: cpp_adapter\build\bin\Release\opener_adapter.exe
echo.

:SKIP_CPP
echo.

REM ========================================
REM PASSO 4: CRIAR AMBIENTE VIRTUAL
REM ========================================
echo [PASSO 4/6] Ambiente Virtual Python
echo ----------------------------------------
echo.

if exist "venv\Scripts\activate.bat" (
    echo Ambiente virtual ja existe.
) else (
    echo Criando ambiente virtual...
    python -m venv venv
    if errorlevel 1 (
        color 0C
        echo [ERRO] Falha ao criar ambiente virtual.
        pause
        exit /b 1
    )
    echo Ambiente virtual criado.
)
echo.

REM ========================================
REM PASSO 5: INSTALAR DEPENDENCIAS
REM ========================================
echo [PASSO 5/6] Instalando dependencias Python
echo ----------------------------------------
echo.

call venv\Scripts\activate.bat

echo Atualizando pip...
python -m pip install --upgrade pip --quiet

echo Instalando dependencias do requirements.txt...
pip install -r requirements.txt --quiet

if errorlevel 1 (
    color 0C
    echo [ERRO] Falha ao instalar dependencias.
    pause
    exit /b 1
)

echo Dependencias instaladas com sucesso.
echo.

REM ========================================
REM PASSO 6: VALIDAR CONFIGURACAO
REM ========================================
echo [PASSO 6/6] Validando configuracao
echo ----------------------------------------
echo.

python config.py

if errorlevel 1 (
    color 0E
    echo [AVISO] Corrija os erros de configuracao acima.
)

echo.
echo ========================================
echo           INSTALACAO CONCLUIDA!
echo ========================================
echo.

if exist "cpp_adapter\build\bin\Release\opener_adapter.exe" (
    echo [STATUS] Sistema COMPLETO e pronto para uso!
    echo.
    echo PROXIMOS PASSOS:
    echo   1. Execute: 2_INICIAR.bat
    echo   2. Acesse: http://localhost:5000
    echo.
) else (
    color 0E
    echo [STATUS] Python instalado e configurado.
    echo.
    echo IMPORTANTE:
    echo   O C++ Adapter ainda precisa ser compilado.
    echo   Siga as instrucoes em: cpp_adapter\README_BUILD.md
    echo.
    echo Apos compilar, execute: 2_INICIAR.bat
    echo.
)

echo ========================================
pause
