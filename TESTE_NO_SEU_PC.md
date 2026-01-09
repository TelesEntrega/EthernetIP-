# 🧪 GUIA DE TESTE - PC de Desenvolvimento

## 📍 Configuração do Seu PC

- **IP do PC:** 192.168.0.247
- **Tipo de Teste:** Standalone (sem PLC real)
- **Objetivo:** Validar instalação e funcionamento

---

## 🚀 Passo a Passo para Testar

### 1️⃣ Copiar arquivo de configuração

```cmd
# Copie o arquivo de teste para .env
copy .env_TESTE_PC_247 .env
```

Ou manualmente:
- Renomeie `.env_TESTE_PC_247` para `.env`

### 2️⃣ Executar instalação completa

```cmd
# Execute o instalador
1_INSTALACAO_COMPLETA.bat
```

**O que vai acontecer:**
1. ✅ Verifica se Python está instalado
2. ✅ Pergunta se quer reconfigurar IPs (aperte "N" - já está configurado)
3. ⚠️ Tenta compilar C++ (pode falhar se não tiver Visual Studio)
4. ✅ Cria ambiente virtual Python
5. ✅ Instala dependências
6. ✅ Valida configuração

**IMPORTANTE sobre C++:**
- Se você **TEM** Visual Studio 2019+: O script tentará compilar
- Se **NÃO TEM**: Pule a compilação (pode testar só Python)

### 3️⃣ Iniciar o sistema

```cmd
# Inicie o sistema
2_INICIAR.bat
```

**Cenário A - Com C++ compilado:**
- Abrirá janela do C++ Adapter
- Abrirá servidor Python
- Dados serão simulados pelo C++

**Cenário B - Sem C++ (só Python):**
- Quando perguntar sobre C++, escolha "S" (continuar)
- Python iniciará sozinho
- Web interface funcionará (sem dados do C++)

### 4️⃣ Acessar interface web

Abra o navegador:
```
http://localhost:5000
```

ou

```
http://192.168.0.247:5000
```

---

## ✅ O Que Esperar (Teste Standalone)

### Com C++ Adapter Compilado:

✅ **C++ Adapter:**
- Janela separada mostrando logs
- Listening on 127.0.0.1:9000
- Simulando dados do PLC a cada 50ms

✅ **Python + Web:**
- Conectado ao C++ Adapter
- Recebendo dados simulados
- Interface mostrando valores mudando

✅ **Interface Web:**
- WORDs incrementando
- INTs com valores fixos
- REALs com valores de temperatura simulados
- Controles funcionando (enviar valores)

### Sem C++ (Só Python):

⚠️ **Status:**
- "Desconectado" ou "Offline"
- Dados não atualizam (normal sem C++)

✅ **Interface:**
- Carrega normalmente
- Controles visíveis
- Pronto para quando compilar C++

---

## 🔧 Se C++ Não Compilar

**Não tem problema!** Você pode:

### Opção 1: Testar só Python
- Use `2_INICIAR.bat` e escolha "S" quando perguntar
- Interface web funciona
- Quando tiver VS, compile depois

### Opção 2: Compilar Manualmente Depois

```cmd
# Quando tiver Visual Studio instalado:

# 1. Abra "Developer Command Prompt for VS 2019"
cd cpp_adapter
mkdir build
cd build
cmake .. -G "Visual Studio 16 2019" -A x64
cmake --build . --config Release

# 2. Depois execute:
cd ..\..
2_INICIAR.bat
```

### Opção 3: Pular C++ por Enquanto
- Teste apenas a interface Python/Web
- No PC industrial você compila o C++
- Ou use versão pré-compilada

---

## 📊 Checklist de Validação

Durante o teste, verifique:

### Python:
- [ ] Ambiente virtual criado (`venv/` existe)
- [ ] Dependências instaladas (sem erros)
- [ ] `python config.py` mostra configurações
- [ ] Servidor web inicia em `localhost:5000`

### C++ (se compilou):
- [ ] Executável criado (`cpp_adapter/build/bin/Release/opener_adapter.exe`)
- [ ] Adapter inicia sem erros
- [ ] Mostra "Listening on 127.0.0.1:9000"
- [ ] Python conecta no adapter

### Interface Web:
- [ ] Página carrega
- [ ] Layout responsivo e bonito
- [ ] Indicadores de status visíveis
- [ ] Se C++ rodando: dados atualizam em tempo real

---

## 🐛 Troubleshooting

### "Python não encontrado"
```cmd
# Instale Python 3.10+
# Marque "Add to PATH"
# Execute novamente
```

### "Erro ao instalar dependências"
```cmd
# Tente manualmente:
venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### "Porta 5000 ocupada"
```cmd
# Edite .env:
WEB_PORT=8080

# Acesse: http://localhost:8080
```

### C++ não compila
```cmd
# Normal! Opções:
# 1. Instale Visual Studio 2019+
# 2. Pule por enquanto
# 3. Peça executável pré-compilado
```

---

## 📝 Próximos Passos Após Teste

Se tudo funcionar no seu PC:

### 1. Replicar para PC Industrial:

```cmd
# 1. Copie pasta EthernetIP para PC industrial

# 2. No PC industrial, edite .env:
ADAPTER_NETWORK_IP=192.168.0.13  # IP do PC industrial
PLC_IP=192.168.0.100             # IP do PLC real

# 3. Execute:
1_INSTALACAO_COMPLETA.bat
2_INICIAR.bat
```

### 2. Compilar no PC Industrial:
- Instale Visual Studio no PC industrial
- Execute `1_INSTALACAO_COMPLETA.bat`
- Deixe compilar o C++

### 3. Integrar OpENer (Produção):
- Quando pronto para PLC real
- Siga: `cpp_adapter/README_BUILD.md`
- Seção "OpENer Integration"

---

## 🎯 Resumo do Teste

```
1. copy .env_TESTE_PC_247 .env
2. 1_INSTALACAO_COMPLETA.bat
3. 2_INICIAR.bat
4. Acesse: http://localhost:5000
5. ✅ Tudo OK? Replique para PC industrial!
```

**Boa sorte no teste! 🚀**

Se algo der errado, me avise!
