# 🎯 GUIA COMPLETO: Visual Studio 2022 Community + Compilar C++

## ⏱️ Tempo Total: ~30-40 minutos
- Download: ~5-10 min
- Instalação: ~20-30 min
- Compilação: ~2 min

---

# PARTE 1: BAIXAR E INSTALAR

## Passo 1: Baixar o Instalador

1. **Abra seu navegador**

2. **Acesse:**
   ```
   https://visualstudio.microsoft.com/downloads/
   ```

3. **Localize** a seção **"Visual Studio 2022"**

4. **Clique** no botão azul **"Free download"** abaixo de **"Community 2022"**

5. **Salve** o arquivo `VisualStudioSetup.exe` (ou similar, ~3-4 MB)

---

## Passo 2: Executar o Instalador

1. **Localize** o arquivo baixado (geralmente em `Downloads`)

2. **Clique duplo** para executar

3. **Autorize** a execução (UAC/Windows pode pedir permissão)

4. **Aguarde** o Visual Studio Installer abrir (~30 segundos)

---

## Passo 3: Selecionar Componentes (IMPORTANTE!)

**Você verá uma tela com várias caixas (Workloads)**

### ✅ MARQUE APENAS ISTO:

1. Clique na aba **"Workloads"** (se não estiver selecionada)

2. **Marque SOMENTE:**
   - ✅ **Desktop development with C++**
   
   **Visual:** É uma caixa grande com ícone de C++

3. **NÃO marque** nada mais! (para economizar espaço)

### Detalhes da seleção:

No painel direito, você verá os componentes incluídos:
- ✅ MSVC v143 - VS 2022 C++ x64/x86 build tools
- ✅ Windows 10/11 SDK
- ✅ C++ CMake tools for Windows
- ✅ Testing tools core features
- (outros podem estar marcados - tudo bem!)

---

## Passo 4: Iniciar Instalação

1. **Verifique** o espaço necessário:
   - Deve mostrar algo como: **"~6-8 GB"**
   
2. **Escolha** o local de instalação (padrão: `C:\Program Files\Microsoft Visual Studio\2022\Community`)
   - Pode deixar o padrão

3. **Clique** no botão grande **"Install"** (canto inferior direito)

4. **Confirme** se pedir permissão de administrador

---

## Passo 5: Aguardar Instalação

**Você verá:**
- Barra de progresso
- "Downloading..."
- "Installing..."
- Várias mensagens de componentes sendo instalados

**Tempo esperado:** 20-30 minutos (depende da internet)

**PODE:**
- ✅ Fazer outras coisas no PC
- ✅ Minimizar a janela
- ✅ Deixar rodando

**NÃO:**
- ❌ Fechar o instalador
- ❌ Desligar o PC
- ❌ Suspender o Windows

---

## Passo 6: Finalizar Instalação

Quando terminar:

1. **Verá:** "Setup Completed!"

2. **NÃO PRECISA** clicar em "Launch" (abrir o Visual Studio IDE)

3. **Pode fechar** o instalador

**✅ Visual Studio 2022 instalado!**

---

# PARTE 2: COMPILAR O C++ ADAPTER

## Passo 7: Abrir Developer Command Prompt

**IMPORTANTE:** Use o prompt CORRETO!

### Método 1: Buscar no Menu Iniciar

1. **Pressione** a tecla **Windows**

2. **Digite:** `developer command`

3. **Clique** em:
   - **"Developer Command Prompt for VS 2022"**
   - OU **"x64 Native Tools Command Prompt for VS 2022"**

### Método 2: Via Menu

1. **Menu Iniciar** → **Visual Studio 2022**

2. **Procure** pasta **"Visual Studio Tools"**

3. **Clique** em **"Developer Command Prompt for VS 2022"**

**Uma janela preta vai abrir!**

---

## Passo 8: Navegar até a Pasta

**Na janela do Developer Command Prompt, digite:**

```cmd
cd "c:\Users\Rankine\Documents\Conexão Weintek CLP\Códigos Python\EthernetIP\cpp_adapter"
```

**Pressione Enter**

**Você verá:**
```
c:\Users\Rankine\Documents\Conexão Weintek CLP\Códigos Python\EthernetIP\cpp_adapter>
```

---

## Passo 9: Criar Pasta Build

**Digite:**

```cmd
mkdir build
```

**Pressione Enter**

**Digite:**

```cmd
cd build
```

**Pressione Enter**

---

## Passo 10: Gerar Projeto com CMake

**Digite:**

```cmd
cmake .. -G "Visual Studio 17 2022" -A x64
```

**Pressione Enter**

**Você verá:**

```
-- The C compiler identification is MSVC 19.XX.XXXXX
-- The CXX compiler identification is MSVC 19.XX.XXXXX
-- Detecting C compiler ABI info
-- Detecting C compiler ABI info - done
...
-- Configuring done
-- Generating done
-- Build files have been written to: ...
```

**✅ Se viu isso, sucesso!**

**❌ Se deu erro:**
- Verifique se está no Developer Command Prompt (não PowerShell comum)
- Certifique-se que instalou "Desktop development with C++"

---

## Passo 11: COMPILAR!

**Digite:**

```cmd
cmake --build . --config Release
```

**Pressione Enter**

**Você verá:**

```
Microsoft (R) Build Engine version ...
Building...
  main.cpp
  socket_bridge.cpp
  Generating Code...
  opener_adapter.vcxproj -> ...build\bin\Release\opener_adapter.exe
Build succeeded.
    0 Warning(s)
    0 Error(s)
```

**⏱️ Demora:** ~30 segundos a 2 minutos

**✅ SUCESSO!** Se viu "Build succeeded"

---

## Passo 12: Verificar Executável

**Digite:**

```cmd
dir bin\Release\opener_adapter.exe
```

**Você verá:**

```
...
09/01/2026  10:XX    XX.XXX opener_adapter.exe
```

**✅ COMPILADO COM SUCESSO!**

---

# PARTE 3: TESTAR O SISTEMA

## Passo 13: Voltar para Pasta Principal

**Digite:**

```cmd
cd ..\..
```

**Pressione Enter**

**Você voltará para:**
```
c:\Users\Rankine\Documents\Conexão Weintek CLP\Códigos Python\EthernetIP>
```

---

## Passo 14: Executar Teste

**Digite:**

```cmd
3_TESTE_RAPIDO.bat
```

**OU se preferir, clique duplo no arquivo 3_TESTE_RAPIDO.bat**

**Você verá:**

```
========================================================================
[1/2] Iniciando C++ Adapter (EtherNet/IP)
========================================================================

Abrindo nova janela para o C++ Adapter...
```

**Uma SEGUNDA janela abrirá** com o C++ Adapter rodando!

---

## Passo 15: Verificar Conexão

**Na janela do C++ Adapter você verá:**

```
============================================================
  SIMULADOR C++ ADAPTER - EtherNet/IP
============================================================
Listening on 127.0.0.1:9000
Aguardando conexão do Python client...

✓ Python client conectado: ('127.0.0.1', XXXXX)

============================================================
  SIMULAÇÃO ATIVA - Dados sendo enviados
============================================================

[10:XX:XX] → PLC→PC enviando: WORD[0]=1, INT[4]=-95, REAL[8]=25.15
```

**Na janela do Python/Web você verá:**

```
✅ Conectado ao C++ Adapter

 * Running on http://localhost:5000
```

**✅ FUNCIONANDO!**

---

## Passo 16: Acessar Interface Web

1. **Abra seu navegador**

2. **Digite na barra de endereços:**
   ```
   http://localhost:5000
   ```

3. **Pressione Enter**

**VOCÊ VERÁ:**

- ✅ Status: **Conectado** (LED verde)
- ✅ Adapter Status: **Rodando**
- ✅ Dados PLC→PC **atualizando em tempo real!**
  - WORDs incrementando
  - INTs variando
  - REALs mudando (temperatura simulada)

**✅ SUCESSO TOTAL! 🎉🎉🎉**

---

# 🎊 PARABÉNS!

Você compilou o C++ Adapter e está vendo a comunicação EtherNet/IP funcionando!

## O que está acontecendo:

1. **C++ Adapter** simula o PLC enviando dados
2. **Python** recebe via socket (127.0.0.1:9000)
3. **Web Interface** mostra os dados em tempo real
4. Você pode **enviar comandos** pela interface para o "PLC"

## Próximos Passos:

- ✅ Teste os controles (enviar valores)
- ✅ Veja os dados atualizando
- ✅ Quando estiver pronto, replique no PC industrial
- ✅ No PC industrial, compile com OpENer para PLC real

---

# 🐛 Troubleshooting

## Erro: "cmake não reconhecido"

**Causa:** Não está no Developer Command Prompt

**Solução:**
1. Feche o terminal atual
2. Abra **"Developer Command Prompt for VS 2022"** (não PowerShell!)
3. Tente novamente

## Erro: "LINK : fatal error LNK1104"

**Causa:** Antivírus bloqueando

**Solução:**
1. Desative temporariamente o antivírus
2. Execute novamente: `cmake --build . --config Release`

## Erro: "Build FAILED"

**Causa:** Falta componentes C++

**Solução:**
1. Abra Visual Studio Installer
2. Clique em "Modify"
3. Certifique-se que "Desktop development with C++" está marcado
4. Clique em "Modify"
5. Tente compilar novamente

## C++ Adapter não conecta

**Solução:**
1. Certifique-se que **DUAS** janelas abriram (C++ + Python)
2. Aguarde 5 segundos para conexão
3. Recarregue o navegador (F5)

---

# ✅ Checklist Final

- [ ] VS 2022 Community baixado
- [ ] VS 2022 instalado com "Desktop development with C++"
- [ ] Developer Command Prompt aberto
- [ ] Navegou até cpp_adapter
- [ ] Executou cmake para gerar projeto
- [ ] Compilou com sucesso (Build succeeded)
- [ ] Executável opener_adapter.exe existe
- [ ] Executou 3_TESTE_RAPIDO.bat
- [ ] Duas janelas abriram (C++ + Python)
- [ ] Navegador acessou http://localhost:5000
- [ ] Interface mostra "Conectado"
- [ ] Dados estão atualizando em tempo real

**TUDO OK? SISTEMA FUNCIONANDO! 🚀**
